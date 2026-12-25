"""Make the account in out/local-login.txt work on localhost (local Docker database only).

Edit "Email" / "Mat khau" in that file, then run scripts\\start_local.cmd (it calls this script).
Account missing: created as a Premium student. Password different: replaced (role and data stay). Nothing is printed but the result.
"""

import json
import re
import subprocess
import sys
from pathlib import Path

FILE = Path(__file__).resolve().parent.parent / "out" / "local-login.txt"

# Runs inside the local API container; the credentials come through stdin, never on the command line.
INNER = r"""
import json, sys
from app.cli import _connect
from app.core.security import hash_password, verify_password
d = json.load(sys.stdin)
with _connect() as c:
    row = c.execute("SELECT password_hash FROM users WHERE email = %s", (d["email"],)).fetchone()
    if row and row[0] and verify_password(d["password"], row[0]):
        print("login already up to date")
    elif row:
        c.execute("UPDATE users SET password_hash = %s, password_changed_at = now() WHERE email = %s", (hash_password(d["password"]), d["email"]))
        print("password updated")
    else:
        c.execute("INSERT INTO users (email, full_name, role, plan, password_hash) VALUES (%s, %s, 'student', 'premium', %s)",
                  (d["email"], "Học viên Local", hash_password(d["password"])))
        print("account created")
"""


def field(text: str, label: str) -> str:
    m = re.search(rf"^\s*{label}\s*:(.*)$", text, re.IGNORECASE | re.MULTILINE)
    return m.group(1).strip() if m else ""


def main() -> int:
    if not FILE.exists():
        print(f"missing {FILE}")
        return 1
    text = FILE.read_text(encoding="utf-8-sig")
    email, password = field(text, "Email").lower(), field(text, "M[aậ]t kh[aẩ]u")
    if "@" not in email or len(password) < 8:
        print("local-login.txt needs an email and a password of at least 8 characters")
        return 1
    done = subprocess.run(
        ["docker", "exec", "-i", "practice-api-1", "python", "-c", INNER],
        input=json.dumps({"email": email, "password": password}).encode(), capture_output=True, check=False,
    )
    print((done.stdout or done.stderr[-400:]).decode("utf-8", "replace").strip())
    return done.returncode


if __name__ == "__main__":
    sys.exit(main())
