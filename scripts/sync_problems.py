# scripts/sync_problems.py
"""Build (and optionally upload) problem artifacts from problems/ (architecture §4.1).

Usage:
    python scripts/sync_problems.py problems/ --out build/ [--only SLUG ...] [--force]
                                    [--upload] [--db [--database-url URL]] [--skip-validate]

Steps per problem:
  1. validate (same checks as scripts/validate_problems.py; any failure aborts the whole sync)
  2. version = first 12 hex chars of sha256(sorted relative path + content) (grader.problem_version)
  3. skip if the old build/manifest.json already has this (slug, version) and its files exist
  4. run the reference solution in-process on every test -> expected
  5. write the local artifact tree, one dir per bucket, keys exactly as in §4.1:
       build/practice-public/problems/<slug>/<version>/visible/<table>.csv
       build/practice-public/problems/<slug>/<version>/visible/expected.csv
       build/practice-grading/problems/<slug>/<version>/tests/<test_id>/input/<table>.csv
       build/practice-grading/problems/<slug>/<version>/tests/<test_id>/expected.arrow
  6. write build/manifest.json (metadata for the DB upsert; never uploaded to a bucket):
       "topics":   {topic_slug: {slug, title, order, description, course, title_vi, description_vi}} -> `topics`
       "problems": {slug: {..., topic: topic_slug, ...}}              -> tables `problems`, `problem_tests`
     A problem's topic comes from its folder (problems/<topic>/<slug>/). Moving a problem to another
     topic does not change its version (the hash covers the problem folder only), but the manifest
     entry's topic is refreshed on every sync.
--upload  copies the tree to the two buckets with boto3 (env vars §10); existing keys are never
          overwritten (keys are immutable per version).
--db      upserts build/manifest.json into the app database (scripts/sync_db.py): topics, problems,
          problem_tests in one transaction. Needs DATABASE_URL (env or repo .env) or --database-url,
          and the tables (cd apps/api && alembic upgrade head). Run --upload first in real
          environments so the data the DB points to exists in the buckets.
"""

from __future__ import annotations

import argparse
import contextlib
import datetime as dt
import json
import os
import shutil
import sys
from collections.abc import Iterable
from pathlib import Path
from typing import Any

SCRIPTS_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPTS_DIR.parent
try:
    import grader  # noqa: F401
except ImportError:  # running from a checkout without `pip install -e packages/grader`
    sys.path.insert(0, str(REPO_ROOT / "packages" / "grader"))
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from grader.io import EXPECTED_FILE, write_expected_csv, write_result_arrow  # noqa: E402
from grader.loader import (  # noqa: E402
    ProblemDir,
    ProblemLoadError,
    discover_problem_dirs,
    discover_topics,
    layout_errors,
    load_problem_dir,
    problem_version,
)
from grader.local import (  # noqa: E402
    SolutionError,
    compute_expected,
    compute_mistake_outputs,
    compute_test_checks,
)
from grader.spec import VISIBLE_TEST_ID  # noqa: E402

MANIFEST_FILE = "manifest.json"
MANIFEST_SCHEMA_VERSION = 2  # 2: topics + problems[].topic (replaces lesson)
PUBLIC_DIR = "practice-public"
GRADING_DIR = "practice-grading"

# Env vars (architecture §10). `S3_PUBLIC_KEY_ID/SECRET` is read as S3_PUBLIC_KEY_ID + S3_PUBLIC_KEY_SECRET.
ENV_ENDPOINT = "S3_ENDPOINT"
ENV_REGION = "S3_REGION"
BUCKET_ENV = {
    PUBLIC_DIR: ("S3_PUBLIC_BUCKET", "S3_PUBLIC_KEY_ID", "S3_PUBLIC_KEY_SECRET"),
    GRADING_DIR: ("S3_GRADING_BUCKET", "S3_GRADING_KEY_ID", "S3_GRADING_KEY_SECRET"),
}
CONTENT_TYPES = {".csv": "text/csv; charset=utf-8", ".arrow": "application/vnd.apache.arrow.file"}


class SyncError(Exception):
    """Fatal sync error; the message is printed and the script exits 1."""


# ---------------------------------------------------------------------------
# Keys (relative to the bucket root)
# ---------------------------------------------------------------------------


TESTS_INFO_FILE = "tests_info.json"


def version_prefix(slug: str, version: str) -> str:
    return f"problems/{slug}/{version}"


def visible_prefix(slug: str, version: str) -> str:
    return f"{version_prefix(slug, version)}/visible/"


def sample_prefix(slug: str, version: str, test_id: str) -> str:
    """Public tests other than 'visible' (decision 2026-11-18): tables + expected.csv, PUBLIC bucket."""
    return f"{version_prefix(slug, version)}/samples/{test_id}/"


def test_input_prefix(slug: str, version: str, test_id: str) -> str:
    return f"{version_prefix(slug, version)}/tests/{test_id}/input/"


def expected_key(slug: str, version: str, test_id: str) -> str:
    return f"{version_prefix(slug, version)}/tests/{test_id}/{EXPECTED_FILE}"


def mistake_key(slug: str, version: str, name: str) -> str:
    """Output of one wrong solution on the VISIBLE test (wrong-answer diagnosis, read by the worker)."""
    return f"{version_prefix(slug, version)}/mistakes/{name}.arrow"


def _mistake_names(problem: ProblemDir) -> list[str]:
    from grader.diagnose import bug_note_from_file

    return [p.stem for p in problem.wrong_solution_paths if bug_note_from_file(p)]


def artifact_files(problem: ProblemDir, version: str) -> dict[str, list[str]]:
    """Every key this problem version must have, per bucket dir."""
    slug, tables = problem.slug, list(problem.spec.tables)
    public = [visible_prefix(slug, version) + f"{t}.csv" for t in tables]
    public.append(visible_prefix(slug, version) + "expected.csv")
    for test in problem.spec.public_tests[1:]:
        public += [sample_prefix(slug, version, test.id) + f"{t}.csv" for t in tables]
        public.append(sample_prefix(slug, version, test.id) + "expected.csv")
    grading: list[str] = []
    for test in problem.spec.tests:
        grading += [test_input_prefix(slug, version, test.id) + f"{t}.csv" for t in tables]
        grading.append(expected_key(slug, version, test.id))
    # Mistake outputs are optional (a wrong solution may error on the visible test): not required here.
    return {PUBLIC_DIR: public, GRADING_DIR: grading}


# ---------------------------------------------------------------------------
# Build
# ---------------------------------------------------------------------------


def topic_learning(topic_dir: Path) -> dict[str, Any]:
    """Theory lesson + quizzes of a topic for the DB (quiz answer keys go to the DB, never to the API)."""
    from grader.lessons import load_topic_learning

    learning = load_topic_learning(topic_dir)
    return {
        "lesson_md": learning.lesson_md,
        "lesson_md_vi": learning.lesson_md_vi,
        "quizzes": [q.model_dump(mode="json") for q in learning.quizzes],
    }


def manifest_entry(problem: ProblemDir, version: str) -> dict[str, Any]:
    """Metadata for the DB upsert (§5 `problems` + `problem_tests`). No grading solution, no data."""
    spec, slug = problem.spec, problem.slug
    return {
        "slug": slug,
        "version": version,
        "type": spec.type.value,
        "title": spec.title,
        "title_vi": spec.title_vi or "",
        "difficulty": spec.difficulty.value,
        "topic": problem.topic.slug if problem.topic else None,
        "tags": list(spec.tags),
        "statement_md": problem.read_statement(),
        "editorial_md": problem.read_editorial(),  # learner-facing explanation; solution.sql is never copied
        "insight_question": problem.read_insight(),
        # Vietnamese versions (optional, "" = show English)
        "statement_md_vi": problem.read_statement_vi(),
        "editorial_md_vi": problem.read_editorial_vi(),
        "insight_question_vi": problem.read_insight_vi(),
        "starter": problem.read_starter(),
        "checker_config": spec.checker.model_dump(mode="json"),
        "tables_schema": spec.tables,
        "timeout_s": spec.timeout_s,
        "visible_data_key": visible_prefix(slug, version),
        "is_published": True,
        "built_at": dt.datetime.now(dt.UTC).isoformat(timespec="seconds"),
        "tests": [
            {
                "test_id": t.id,
                "hidden": t.hidden,
                "weight": t.weight,
                "ord": i,
                "data_key": test_input_prefix(slug, version, t.id),
                "expected_key": expected_key(slug, version, t.id),
            }
            for i, t in enumerate(spec.tests)
        ],
        # Known mistakes for wrong-answer diagnosis: the author's bug note + where the worker finds
        # that wrong solution's output on the visible test. Filled in by build_problem.
        "mistakes": [],
        # What each test case checks (learner-facing, grader.testcases): a rule of the statement + the
        # traps (bug notes, EN + VI) it catches. No data, no keys. Filled in by build_problem.
        "tests_info": [],
    }


def build_problem(problem: ProblemDir, version: str, out_dir: Path) -> None:
    """Run the solution and write this version's artifact tree under out_dir."""
    expected = compute_expected(problem)
    slug, tables = problem.slug, list(problem.spec.tables)

    # Write into a staging dir first so an interrupted build never leaves a half-written version.
    staging = out_dir / ".staging" / slug
    shutil.rmtree(staging, ignore_errors=True)
    public_root, grading_root = staging / PUBLIC_DIR, staging / GRADING_DIR

    vis = public_root / visible_prefix(slug, version)
    vis.mkdir(parents=True)
    for table in tables:
        shutil.copyfile(problem.table_csv(VISIBLE_TEST_ID, table), vis / f"{table}.csv")
    write_expected_csv(expected[VISIBLE_TEST_ID], vis / "expected.csv")
    for test in problem.spec.public_tests[1:]:
        smp = public_root / sample_prefix(slug, version, test.id)
        smp.mkdir(parents=True)
        for table in tables:
            shutil.copyfile(problem.table_csv(test.id, table), smp / f"{table}.csv")
        write_expected_csv(expected[test.id], smp / "expected.csv")

    for test in problem.spec.tests:
        inp = grading_root / test_input_prefix(slug, version, test.id)
        inp.mkdir(parents=True)
        for table in tables:
            shutil.copyfile(problem.table_csv(test.id, table), inp / f"{table}.csv")
        write_result_arrow(expected[test.id], grading_root / expected_key(slug, version, test.id))

    from grader.diagnose import bug_note_vi_from_file

    wrong_by_name = {p.stem: p for p in problem.wrong_solution_paths}
    mistakes = []
    for name, (note, frame) in compute_mistake_outputs(problem).items():
        write_result_arrow(frame, grading_root / mistake_key(slug, version, name))
        mistakes.append(
            {
                "name": name,
                "bug": note,
                "bug_vi": bug_note_vi_from_file(wrong_by_name[name]) or "",
                "output_key": mistake_key(slug, version, name),
            }
        )
    (staging / "mistakes.json").write_text(json.dumps(mistakes, ensure_ascii=False), encoding="utf-8")

    from grader.diagnose import bug_note_from_file
    from grader.testcases import plan_test_cases, statement_rules

    notes = {}
    for path in problem.wrong_solution_paths:
        note = bug_note_from_file(path)
        if note:
            notes[path.stem] = (note, bug_note_vi_from_file(path) or "")
    tests_info = plan_test_cases(
        compute_test_checks(problem, expected),
        notes,
        statement_rules(problem.read_statement(), "en"),
        statement_rules(problem.read_statement_vi(), "vi"),
        [(t.focus, t.traps) for t in problem.spec.tests],
    )
    (staging / TESTS_INFO_FILE).write_text(json.dumps(tests_info, ensure_ascii=False), encoding="utf-8")

    for bucket_dir in (PUBLIC_DIR, GRADING_DIR):
        src = staging / bucket_dir / version_prefix(slug, version)
        dst = out_dir / bucket_dir / version_prefix(slug, version)
        shutil.rmtree(dst, ignore_errors=True)
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(src), str(dst))
    mistakes_file = out_dir / GRADING_DIR / version_prefix(slug, version) / "mistakes.json"
    shutil.move(str(staging / "mistakes.json"), str(mistakes_file))
    shutil.move(str(staging / TESTS_INFO_FILE), str(mistakes_file.parent / TESTS_INFO_FILE))
    shutil.rmtree(staging, ignore_errors=True)
    with contextlib.suppress(OSError):
        staging.parent.rmdir()  # only succeeds when empty


def read_mistakes(problem: ProblemDir, version: str, out_dir: Path) -> list[dict[str, str]]:
    """Mistakes written by build_problem for this version ([] for builds made before diagnosis existed)."""
    path = out_dir / GRADING_DIR / version_prefix(problem.slug, version) / "mistakes.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else []


def read_tests_info(problem: ProblemDir, version: str, out_dir: Path) -> list[dict[str, Any]]:
    """What each test checks, written by build_problem ([] for builds made before this existed)."""
    path = out_dir / GRADING_DIR / version_prefix(problem.slug, version) / TESTS_INFO_FILE
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else []


def artifacts_exist(problem: ProblemDir, version: str, out_dir: Path) -> bool:
    mistakes = out_dir / GRADING_DIR / version_prefix(problem.slug, version) / "mistakes.json"
    tests_info = mistakes.parent / TESTS_INFO_FILE
    return mistakes.is_file() and tests_info.is_file() and all(
        (out_dir / bucket_dir / key).is_file()
        for bucket_dir, keys in artifact_files(problem, version).items()
        for key in keys
    )


def changed_problem_dirs(dirs: list[Path], manifest: dict[str, Any], out_dir: Path) -> list[Path]:
    """Problem folders whose current version is not built yet (new, edited, or artifacts missing)."""
    changed: list[Path] = []
    for d in dirs:
        version = problem_version(d)
        old = manifest.get("problems", {}).get(d.name)
        if old is None or old.get("version") != version:
            changed.append(d)
            continue
        try:
            if not artifacts_exist(load_problem_dir(d), version, out_dir):
                changed.append(d)
        except ProblemLoadError:
            changed.append(d)  # invalid folder: let validation report it
    return changed


def load_manifest(out_dir: Path) -> dict[str, Any]:
    path = out_dir / MANIFEST_FILE
    if not path.is_file():
        return {"schema_version": MANIFEST_SCHEMA_VERSION, "topics": {}, "problems": {}}
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("schema_version") != MANIFEST_SCHEMA_VERSION:
        raise SyncError(
            f"{path}: unsupported manifest schema_version {data.get('schema_version')!r} "
            f"(expected {MANIFEST_SCHEMA_VERSION}); delete {path.parent} and rebuild with --force"
        )
    return data


def write_manifest(out_dir: Path, manifest: dict[str, Any]) -> None:
    manifest["generated_at"] = dt.datetime.now(dt.UTC).isoformat(timespec="seconds")
    manifest["problems"] = dict(sorted(manifest["problems"].items()))
    manifest["topics"] = dict(sorted(manifest.get("topics", {}).items(), key=lambda kv: kv[1]["order"]))
    tmp = out_dir / (MANIFEST_FILE + ".tmp")
    tmp.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(out_dir / MANIFEST_FILE)


# ---------------------------------------------------------------------------
# Upload / DB
# ---------------------------------------------------------------------------


def _require_env(names: Iterable[str]) -> dict[str, str]:
    values = {n: os.environ.get(n, "") for n in names}
    missing = [n for n, v in values.items() if not v]
    if missing:
        raise SyncError(f"missing environment variable(s) for --upload: {', '.join(missing)}")
    return values


def upload(out_dir: Path, manifest: dict[str, Any], problems: dict[str, ProblemDir]) -> tuple[int, int]:
    """Upload every artifact of the current versions. Returns (uploaded, already_present)."""
    try:
        import boto3
        from botocore.exceptions import ClientError
    except ImportError as exc:
        raise SyncError("--upload needs boto3: pip install 'grader[sync]' (or boto3)") from exc

    common = _require_env([ENV_ENDPOINT])
    region = os.environ.get(ENV_REGION) or "auto"
    uploaded = present = 0
    for bucket_dir, (bucket_var, key_var, secret_var) in BUCKET_ENV.items():
        env = _require_env([bucket_var, key_var, secret_var])
        client = boto3.client(
            "s3",
            endpoint_url=common[ENV_ENDPOINT],
            region_name=region,
            aws_access_key_id=env[key_var],
            aws_secret_access_key=env[secret_var],
        )
        bucket = env[bucket_var]
        for slug, entry in manifest["problems"].items():
            if not entry.get("is_published") or slug not in problems:
                continue
            keys = list(artifact_files(problems[slug], entry["version"])[bucket_dir])
            if bucket_dir == GRADING_DIR:  # diagnosis outputs live next to the tests (worker-only bucket)
                keys += [m["output_key"] for m in entry.get("mistakes", [])]
            for key in keys:
                try:
                    client.head_object(Bucket=bucket, Key=key)
                    present += 1
                    continue  # immutable key: never overwrite
                except ClientError as exc:
                    code = str(exc.response.get("Error", {}).get("Code", ""))
                    if code not in ("404", "NoSuchKey", "NotFound"):
                        raise
                path = out_dir / bucket_dir / key
                client.upload_file(
                    str(path),
                    bucket,
                    key,
                    ExtraArgs={"ContentType": CONTENT_TYPES.get(path.suffix, "application/octet-stream")},
                )
                uploaded += 1
    return uploaded, present


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build problem artifacts (+ optional upload).")
    parser.add_argument("problems_dir", nargs="?", default=str(REPO_ROOT / "problems"), type=Path)
    parser.add_argument("--out", default=str(REPO_ROOT / "build"), type=Path, help="local build dir")
    parser.add_argument("--only", nargs="+", metavar="SLUG", help="sync only these problem folders")
    parser.add_argument("--force", action="store_true", help="rebuild even if the version is already built")
    parser.add_argument("--skip-validate", action="store_true", help="skip the validation step (not for CI)")
    parser.add_argument(
        "--validate-all",
        action="store_true",
        help="validate every problem, not only the ones to (re)build (use after changing packages/grader)",
    )
    parser.add_argument("--upload", action="store_true", help="upload artifacts to the two buckets (boto3)")
    parser.add_argument("--db", action="store_true", help="upsert topics/problems/problem_tests into the app DB")
    parser.add_argument("--database-url", help="app DB URL (default: DATABASE_URL from env or repo .env)")
    args = parser.parse_args(argv)

    from grader.lessons import learning_errors

    layout = layout_errors(args.problems_dir) + learning_errors(args.problems_dir)
    if layout:
        for message in layout:
            print(f"ERROR layout: {message}", file=sys.stderr)
        return 1
    dirs = discover_problem_dirs(args.problems_dir)
    if args.only:
        unknown = set(args.only) - {d.name for d in dirs}
        if unknown:
            print(f"unknown problem(s): {sorted(unknown)}", file=sys.stderr)
            return 2
        dirs = [d for d in dirs if d.name in set(args.only)]
    if not dirs:
        print(f"no problems found in {args.problems_dir}", file=sys.stderr)
        return 2

    try:
        out_dir: Path = args.out
        out_dir.mkdir(parents=True, exist_ok=True)
        manifest = load_manifest(out_dir)
        if not args.skip_validate:
            from validate_problems import print_table, validate_problem

            # A problem's version hashes every file of its folder, so an already built version was
            # validated when it was built: only new / changed problems need the (slow) solution runs.
            # --validate-all re-checks everything (after a grader change, verdicts may differ).
            to_check = dirs if args.validate_all or args.force else changed_problem_dirs(dirs, manifest, out_dir)
            print(f"validate {len(to_check)} of {len(dirs)} problem(s)")
            reports = [validate_problem(d) for d in to_check]
            if not all(r.passed for r in reports):
                print_table(reports)
                raise SyncError("validation failed; nothing was built")

        manifest["topics"] = {
            t.slug: {
                "slug": t.slug,
                "title": t.spec.title,
                "order": t.spec.order,
                "description": t.spec.description,
                "course": t.spec.course,
                "title_vi": t.spec.title_vi or "",
                "description_vi": t.spec.description_vi or "",
                **topic_learning(t.root),
            }
            for t in discover_topics(args.problems_dir)
        }
        problems: dict[str, ProblemDir] = {}
        built: list[str] = []
        skipped: list[str] = []
        for d in dirs:
            problem = load_problem_dir(d)
            problems[problem.slug] = problem
            version = problem_version(d)
            old = manifest["problems"].get(problem.slug)
            if (
                not args.force
                and old is not None
                and old.get("version") == version
                and artifacts_exist(problem, version, out_dir)
            ):
                old["is_published"] = True
                old["topic"] = problem.topic.slug if problem.topic else None
                # checker_config follows the current spec model (e.g. function.arg_order added 2026-12-03)
                old["checker_config"] = problem.spec.checker.model_dump(mode="json")
                skipped.append(f"{problem.slug}@{version}")
                continue
            build_problem(problem, version, out_dir)
            entry = manifest_entry(problem, version)
            entry["mistakes"] = read_mistakes(problem, version, out_dir)
            entry["tests_info"] = read_tests_info(problem, version, out_dir)
            manifest["problems"][problem.slug] = entry
            built.append(f"{problem.slug}@{version}")

        if not args.only:  # problems deleted from the repo -> unpublished, history kept (§4.1.7)
            current = {d.name for d in dirs}
            for slug, entry in manifest["problems"].items():
                if slug not in current and entry.get("is_published"):
                    entry["is_published"] = False
                    print(f"unpublished (removed from repo): {slug}")

        write_manifest(out_dir, manifest)
        print(f"built {len(built)}: {', '.join(built) or '-'}")
        print(f"skipped (version already built) {len(skipped)}: {', '.join(skipped) or '-'}")
        print(f"manifest: {out_dir / MANIFEST_FILE}")

        if args.upload:
            uploaded, present = upload(out_dir, manifest, problems)
            print(f"upload: {uploaded} new object(s), {present} already present")
        if args.db:
            from sync_db import SyncDbError, database_url_from_env, sync_database

            url = args.database_url or database_url_from_env(REPO_ROOT)
            if not url:
                raise SyncError("--db needs DATABASE_URL (env or repo .env) or --database-url")
            try:
                print(sync_database(manifest, url, only=args.only).summary())
            except SyncDbError as exc:
                raise SyncError(str(exc)) from exc
    except (SyncError, SolutionError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
