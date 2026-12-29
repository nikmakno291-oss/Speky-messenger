import os

import zstandard
from sqlalchemy.types import LargeBinary, TypeDecorator

RAW_MAGIC = b"SPKR1"
ZSTD_MAGIC = b"SPKZ1"
MAX_DECOMPRESSED_BYTES = 16 * 1024
MIN_COMPRESS_BYTES = 72

try:
    _configured_level = int(os.getenv("SPEKY_COMPRESSION_LEVEL", "15"))
except ValueError:
    _configured_level = 15
COMPRESSION_LEVEL = max(1, min(_configured_level, 22))


def pack_text(value: str) -> bytes:
    """Store UTF-8 text in a versioned envelope, compressing only when it saves space."""
    if not isinstance(value, str):
        raise TypeError("SPEKY message body must be text")

    raw = value.encode("utf-8")
    if len(raw) < MIN_COMPRESS_BYTES:
        return RAW_MAGIC + raw

    compressed = zstandard.ZstdCompressor(
        level=COMPRESSION_LEVEL,
        write_checksum=False,
        write_content_size=True,
    ).compress(raw)

    if len(compressed) >= len(raw):
        return RAW_MAGIC + raw
    return ZSTD_MAGIC + compressed


def unpack_text(value: bytes | bytearray | memoryview | str | None) -> str | None:
    """Read current compressed rows and legacy uncompressed TEXT/BLOB rows."""
    if value is None:
        return None
    if isinstance(value, str):
        return value

    raw = bytes(value)
    if raw.startswith(RAW_MAGIC):
        return raw[len(RAW_MAGIC):].decode("utf-8")
    if raw.startswith(ZSTD_MAGIC):
        expanded = zstandard.ZstdDecompressor().decompress(
            raw[len(ZSTD_MAGIC):],
            max_output_size=MAX_DECOMPRESSED_BYTES,
        )
        return expanded.decode("utf-8")

    return raw.decode("utf-8")


class CompressedText(TypeDecorator):
    """SQLAlchemy string type transparently stored as compact binary data."""

    impl = LargeBinary
    cache_ok = True

    def process_bind_param(self, value, dialect):
        if value is None:
            return None
        return pack_text(value)

    def process_result_value(self, value, dialect):
        return unpack_text(value)
