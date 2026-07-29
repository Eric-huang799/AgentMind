import pytest
from src.bitstream import BitWriter, BitReader


class TestBitWriter:
    def test_write_single_bit(self):
        w = BitWriter()
        w.write_bit("1")
        assert w.bit_count == 1

    def test_write_bits(self):
        w = BitWriter()
        w.write_bits("1010")
        assert w.bit_count == 4

    def test_flush_to_bytes_aligned(self):
        w = BitWriter()
        w.write_bits("10101010")
        data = w.flush_to_bytes()
        assert data == b"\xaa"

    def test_flush_to_bytes_unaligned(self):
        w = BitWriter()
        w.write_bits("101")
        data = w.flush_to_bytes()
        assert data == b"\xa0"

    def test_invalid_bit_raises(self):
        w = BitWriter()
        with pytest.raises(ValueError, match="必须是 '0' 或 '1'"):
            w.write_bit("x")


class TestBitReader:
    def test_read_bit(self):
        r = BitReader(b"\xaa")
        bits = "".join(r.read_bit() for _ in range(8))
        assert bits == "10101010"

    def test_read_bits(self):
        r = BitReader(b"\xf0")
        assert r.read_bits(4) == "1111"
        assert r.read_bits(4) == "0000"

    def test_eof_raises(self):
        r = BitReader(b"\xff")
        for _ in range(8):
            r.read_bit()
        with pytest.raises(EOFError, match="已耗尽"):
            r.read_bit()

    def test_remaining_bits(self):
        r = BitReader(b"\x00\x00")
        assert r.remaining_bits == 16
        r.read_bits(5)
        assert r.remaining_bits == 11


class TestBitRoundtrip:
    def test_writer_to_reader(self):
        w = BitWriter()
        w.write_bits("11001010" + "0011" + "11111111")
        data = w.flush_to_bytes()

        r = BitReader(data)
        assert r.read_bits(8) == "11001010"
        assert r.read_bits(4) == "0011"
        assert r.read_bits(8) == "11111111"
