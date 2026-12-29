from app.compression import RAW_MAGIC, ZSTD_MAGIC, pack_text, unpack_text


def test_short_text_is_stored_without_compression():
    value = "Привет!"
    packed = pack_text(value)
    assert packed.startswith(RAW_MAGIC)
    assert unpack_text(packed) == value


def test_long_repetitive_text_is_compressed_and_round_trips():
    value = ("Привет, это тестовое сообщение SPEKY. " * 80).strip()
    packed = pack_text(value)
    assert packed.startswith(ZSTD_MAGIC)
    assert len(packed) < len(value.encode("utf-8"))
    assert unpack_text(packed) == value


def test_arbitrary_text_round_trips():
    import random
    import string

    rng = random.Random(42)
    value = "".join(rng.choices(string.ascii_letters + string.digits, k=512))
    assert unpack_text(pack_text(value)) == value


def test_legacy_text_rows_remain_readable():
    value = "Старое сообщение из прежней версии"
    assert unpack_text(value) == value
    assert unpack_text(value.encode("utf-8")) == value
