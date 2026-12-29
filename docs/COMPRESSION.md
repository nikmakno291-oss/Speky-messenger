# SPEKY Compact — message storage design

## Goal

Reduce the amount of disk space used by message text while keeping the API and clients simple. The application continues to work with normal UTF-8 strings. Compression and decompression happen at the database boundary.

## Current format

Message bodies use Zstandard (Zstd) with a versioned binary envelope:

- `SPKZ1` — compressed UTF-8 payload.
- `SPKR1` — raw UTF-8 payload where compression would not save space or the message is too short.

The default Zstandard level is 15. It can be adjusted with `SPEKY_COMPRESSION_LEVEL` from 1 to 22. Higher levels may reduce some text payloads further, but require more CPU time. The Linux laptop profile keeps one API process and an operating-system CPU limit; level 15 is the initial balance, not a measured optimum for every device.

Small messages are not forced through compression. The storage layer keeps the raw envelope when compression would make a message larger. This avoids turning a short "ок" into a larger compressed record.

## Compatibility and migration

The SQLAlchemy `CompressedText` type packs text before it is written and unpacks it after it is read. API responses, search results, WebSocket events, and the website continue to receive ordinary strings.

Alembic migration `0002_compact_messages` changes the database column to binary storage and converts existing plain-text messages. The decoder also accepts legacy uncompressed TEXT/BLOB rows to support older local SQLite databases during transition.

## What this does and does not compress

Current compression applies to message bodies. It does not compress user IDs, indexes, timestamps, or authentication fields. Attachments are not implemented yet.

JPEG, PNG, MP4, WebM, ZIP, and other already-compressed or encrypted files usually do not shrink much when compressed again. For future attachments, SPEKY should detect file types and avoid wasting CPU on data that is already compressed. For large message histories, a future archive/compaction layer can compress blocks of messages together to exploit repeated words and context across messages; it should be added only with indexed retrieval and recovery tests.

## Important limits

Compression is not encryption. A compressed message is still readable after decompression by anyone who can access the database and application keys. End-to-end encryption is a separate feature and must be designed independently.

There is no honest universal compression percentage. Results depend on message length and repetition. The project includes round-trip and size tests; real-world savings must be measured using representative SPEKY conversations before making any percentage claim.
