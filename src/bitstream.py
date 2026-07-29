class BitWriter:
    def __init__(self):
        self._buffer: list[str] = []
        self._byte_count = 0

    def write_bit(self, bit: str):
        if bit not in ("0", "1"):
            raise ValueError(f"bit 必须是 '0' 或 '1'，收到: {bit!r}")
        self._buffer.append(bit)

    def write_bits(self, bits: str):
        for b in bits:
            self.write_bit(b)

    def flush_to_bytes(self) -> bytes:
        result = bytearray()
        bits = "".join(self._buffer)
        padding = (8 - len(bits) % 8) % 8
        bits += "0" * padding
        for i in range(0, len(bits), 8):
            result.append(int(bits[i:i + 8], 2))
        self._byte_count = len(result)
        return bytes(result)

    @property
    def bit_count(self) -> int:
        return len(self._buffer)

    @property
    def byte_count(self) -> int:
        return self._byte_count


class BitReader:
    def __init__(self, data: bytes):
        self._data = data
        self._byte_pos = 0
        self._bit_pos = 0

    def read_bit(self) -> str:
        if self._byte_pos >= len(self._data):
            raise EOFError("bit 流读取已耗尽")
        byte = self._data[self._byte_pos]
        bit = "1" if (byte >> (7 - self._bit_pos)) & 1 else "0"
        self._bit_pos += 1
        if self._bit_pos >= 8:
            self._bit_pos = 0
            self._byte_pos += 1
        return bit

    def read_bits(self, n: int) -> str:
        return "".join(self.read_bit() for _ in range(n))

    @property
    def remaining_bits(self) -> int:
        return (len(self._data) - self._byte_pos) * 8 - self._bit_pos
