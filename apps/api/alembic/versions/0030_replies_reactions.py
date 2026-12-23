"""Discussions like a social feed (owner request 2026-12-23): replies to comments, stickers / GIFs, emoji reactions.

- discuss_comments / lesson_comments: parent_id (one level: a reply to a reply hangs under the same first comment).
- attachment ("sticker/thanks", "gif/party") on posts and comments; a comment may be a sticker without text.
- reactions: one per person and target (post, comment or lesson comment).

Revision ID: 0030
Revises: 0029
Create Date: 2026-12-23
"""

from __future__ import annotations

from alembic import op

revision = "0030"
down_revision = "0029"
branch_labels = None
depends_on = None

UPGRADE_SQL = """
ALTER TABLE discuss_posts ADD COLUMN attachment text;
ALTER TABLE discuss_comments
    ADD COLUMN attachment text,
    ADD COLUMN parent_id bigint,
    ADD CONSTRAINT fk_discuss_comments_parent FOREIGN KEY (parent_id) REFERENCES discuss_comments (id) ON DELETE CASCADE,
    DROP CONSTRAINT ck_discuss_comments_body,
    ADD CONSTRAINT ck_discuss_comments_body
        CHECK (char_length(body) <= 5000 AND (char_length(body) >= 1 OR attachment IS NOT NULL));
CREATE INDEX ix_discuss_comments_parent ON discuss_comments (parent_id);
ALTER TABLE lesson_comments
    ADD COLUMN attachment text,
    ADD COLUMN parent_id bigint,
    ADD CONSTRAINT fk_lesson_comments_parent FOREIGN KEY (parent_id) REFERENCES lesson_comments (id) ON DELETE CASCADE,
    DROP CONSTRAINT lesson_comments_body_check,
    ADD CONSTRAINT lesson_comments_body_check
        CHECK (char_length(body) <= 5000 AND (char_length(body) >= 1 OR attachment IS NOT NULL));
CREATE INDEX ix_lesson_comments_parent ON lesson_comments (parent_id);
CREATE TABLE reactions (
    id                 bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_id            uuid NOT NULL,
    kind               text NOT NULL,
    post_id            bigint,
    comment_id         bigint,
    lesson_comment_id  bigint,
    created_at         timestamptz NOT NULL DEFAULT now(),
    CONSTRAINT fk_reactions_user FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE,
    CONSTRAINT fk_reactions_post FOREIGN KEY (post_id) REFERENCES discuss_posts (id) ON DELETE CASCADE,
    CONSTRAINT fk_reactions_comment FOREIGN KEY (comment_id) REFERENCES discuss_comments (id) ON DELETE CASCADE,
    CONSTRAINT fk_reactions_lesson_comment FOREIGN KEY (lesson_comment_id) REFERENCES lesson_comments (id) ON DELETE CASCADE,
    CONSTRAINT ck_reactions_kind CHECK (kind IN ('like', 'love', 'care', 'haha', 'wow', 'sad', 'angry')),
    CONSTRAINT ck_reactions_target CHECK (num_nonnulls(post_id, comment_id, lesson_comment_id) = 1),
    CONSTRAINT uq_reactions_post UNIQUE (post_id, user_id),
    CONSTRAINT uq_reactions_comment UNIQUE (comment_id, user_id),
    CONSTRAINT uq_reactions_lesson_comment UNIQUE (lesson_comment_id, user_id)
);
CREATE INDEX ix_reactions_user ON reactions (user_id)
"""

# Sticker-only comments have no text: they cannot exist under the old rule.
DOWNGRADE_SQL = """
DROP TABLE reactions;
DELETE FROM discuss_comments WHERE body = '';
DELETE FROM lesson_comments WHERE body = '';
ALTER TABLE lesson_comments
    DROP CONSTRAINT lesson_comments_body_check, DROP COLUMN attachment, DROP COLUMN parent_id,
    ADD CONSTRAINT lesson_comments_body_check CHECK (char_length(body) BETWEEN 1 AND 5000);
ALTER TABLE discuss_comments
    DROP CONSTRAINT ck_discuss_comments_body, DROP COLUMN attachment, DROP COLUMN parent_id,
    ADD CONSTRAINT ck_discuss_comments_body CHECK (char_length(body) BETWEEN 1 AND 5000);
ALTER TABLE discuss_posts DROP COLUMN attachment
"""


def _statements(script: str) -> list[str]:
    return [chunk.strip() for chunk in script.split(";") if chunk.strip()]


def upgrade() -> None:
    for statement in _statements(UPGRADE_SQL):
        op.execute(statement)


def downgrade() -> None:
    for statement in _statements(DOWNGRADE_SQL):
        op.execute(statement)
