"""Store message bodies in compressed, versioned binary envelopes."""

from alembic import op
import sqlalchemy as sa

from app.compression import pack_text, unpack_text

revision = "0002_compact_messages"
down_revision = "0001_initial"
branch_labels = None
depends_on = None


def _text_value(value):
    if isinstance(value, str):
        return value
    return bytes(value).decode("utf-8")


def upgrade():
    connection = op.get_bind()
    dialect = connection.dialect.name

    if dialect == "postgresql":
        op.alter_column(
            "messages",
            "body",
            existing_type=sa.Text(),
            type_=sa.LargeBinary(),
            postgresql_using="convert_to(body, 'UTF8')",
        )
    elif dialect == "sqlite":
        with op.batch_alter_table("messages") as batch:
            batch.alter_column("body", existing_type=sa.Text(), type_=sa.LargeBinary())
    else:
        op.alter_column("messages", "body", existing_type=sa.Text(), type_=sa.LargeBinary())

    rows = connection.execute(sa.text("SELECT id, body FROM messages")).fetchall()
    for message_id, body in rows:
        # Migration is safe to rerun against already-enveloped rows.
        text_value = unpack_text(body)
        packed = pack_text(text_value)
        connection.execute(
            sa.text("UPDATE messages SET body = :body WHERE id = :message_id"),
            {"body": packed, "message_id": message_id},
        )


def downgrade():
    connection = op.get_bind()
    dialect = connection.dialect.name
    rows = connection.execute(sa.text("SELECT id, body FROM messages")).fetchall()

    for message_id, body in rows:
        unpacked = unpack_text(body)
        connection.execute(
            sa.text("UPDATE messages SET body = :body WHERE id = :message_id"),
            {"body": unpacked, "message_id": message_id},
        )

    if dialect == "postgresql":
        op.alter_column(
            "messages",
            "body",
            existing_type=sa.LargeBinary(),
            type_=sa.Text(),
            postgresql_using="convert_from(body, 'UTF8')",
        )
    elif dialect == "sqlite":
        with op.batch_alter_table("messages") as batch:
            batch.alter_column("body", existing_type=sa.LargeBinary(), type_=sa.Text())
    else:
        op.alter_column("messages", "body", existing_type=sa.LargeBinary(), type_=sa.Text())
