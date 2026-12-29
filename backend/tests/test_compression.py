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


def test_data_that_does_not_compress_keeps_a_raw_envelope():
    value = "".join(chr(0x4E00 + ((i * 73 + 17) % 2000)) for i in range(75))
    packed = pack_text(value)
    assert packed.startswith(RAW_MAGIC)
    assert unpack_text(packed) == value


def test_legacy_text_rows_remain_readable():
    value = "Старое сообщение из прежней версии"
    assert unpack_text(value) == value
    assert unpack_text(value.encode("utf-8")) == value
