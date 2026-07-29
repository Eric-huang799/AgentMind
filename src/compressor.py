import json
from src.huffman import (
    build_frequency_table, build_huffman_tree, build_codebook,
    encode, decode, HuffmanNode
)
from src.bitstream import BitWriter, BitReader


def compress(text: str) -> bytes:
    if not text:
        raise ValueError("输入文本不能为空")

    freq_table = build_frequency_table(text)
    tree = build_huffman_tree(freq_table)
    codebook = build_codebook(tree)

    writer = BitWriter()
    encoded = encode(text, codebook)
    writer.write_bits(encoded)
    compressed_body = writer.flush_to_bytes()

    original_bit_length = len(encoded)

    header = json.dumps({
        "freq": dict(freq_table),
        "original_bit_length": original_bit_length
    }, ensure_ascii=False)
    header_bytes = header.encode("utf-8")
    header_len = len(header_bytes).to_bytes(4, "big")

    return header_len + header_bytes + compressed_body


def decompress(data: bytes) -> str:
    if len(data) < 4:
        raise ValueError("数据损坏：长度不足 4 字节，无法读取 header")

    header_len = int.from_bytes(data[:4], "big")
    header_bytes = data[4:4 + header_len]
    compressed_body = data[4 + header_len:]

    header = json.loads(header_bytes.decode("utf-8"))
    freq_table = header["freq"]
    original_bit_length = header["original_bit_length"]

    from collections import Counter
    tree = build_huffman_tree(Counter(freq_table))
    codebook = build_codebook(tree)

    reader = BitReader(compressed_body)
    bitstring = reader.read_bits(original_bit_length)

    return decode(bitstring, tree)
