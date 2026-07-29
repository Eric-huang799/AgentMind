import pytest
from src.compressor import compress, decompress


class TestCompressor:
    def test_roundtrip_ascii(self):
        text = "The quick brown fox jumps over the lazy dog"
        data = compress(text)
        result = decompress(data)
        assert result == text

    def test_roundtrip_unicode(self):
        text = "你好世界" * 10
        data = compress(text)
        result = decompress(data)
        assert result == text

    def test_roundtrip_repetitive(self):
        text = "aaaaaaaaaaaaaaaaaaaabbbbbbbbbbccccccc"
        data = compress(text)
        result = decompress(data)
        assert result == text

    def test_compression_ratio(self):
        text = "aaaa" * 1000
        data = compress(text)
        assert len(data) < len(text.encode("utf-8"))

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="不能为空"):
            compress("")

    def test_corrupted_data_raises(self):
        with pytest.raises(ValueError, match="数据损坏"):
            decompress(b"abc")
