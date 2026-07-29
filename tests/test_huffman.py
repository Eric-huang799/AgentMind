import pytest
from src.huffman import (
    HuffmanNode, build_frequency_table, build_huffman_tree,
    build_codebook, encode, decode
)
from collections import Counter


class TestHuffmanNode:
    def test_leaf_node(self):
        node = HuffmanNode(char="a", freq=5)
        assert node.is_leaf()
        assert node.char == "a"
        assert node.freq == 5

    def test_internal_node(self):
        left = HuffmanNode("a", 2)
        right = HuffmanNode("b", 3)
        parent = HuffmanNode(None, 5, left=left, right=right)
        assert not parent.is_leaf()
        assert parent.char is None

    def test_comparison(self):
        a = HuffmanNode("a", 3)
        b = HuffmanNode("b", 7)
        assert a < b
        assert not b < a


class TestFrequencyTable:
    def test_basic(self):
        freq = build_frequency_table("aabbb")
        assert freq == Counter(a=2, b=3)

    def test_single_char(self):
        freq = build_frequency_table("aaaa")
        assert freq == Counter(a=4)

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="不能为空"):
            build_frequency_table("")


class TestHuffmanTree:
    def test_basic_tree(self):
        freq = Counter(a=1, b=1, c=2)
        tree = build_huffman_tree(freq)
        assert tree.freq == 4
        assert tree.char is None

    def test_single_char_tree(self):
        freq = Counter(a=10)
        tree = build_huffman_tree(freq)
        assert tree.freq == 10
        assert tree.left.char == "a"

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            build_huffman_tree(Counter())


class TestCodebook:
    def test_basic_codebook(self):
        freq = Counter(a=2, b=1, c=1)
        tree = build_huffman_tree(freq)
        codebook = build_codebook(tree)
        assert codebook["a"] == "0"
        assert len(codebook["b"]) == len(codebook["c"]) == 2

    def test_single_char_codebook(self):
        freq = Counter(a=5)
        tree = build_huffman_tree(freq)
        codebook = build_codebook(tree)
        assert codebook["a"] == "0"


class TestEncodeDecode:
    def test_roundtrip_simple(self):
        text = "hello world"
        freq = build_frequency_table(text)
        tree = build_huffman_tree(freq)
        codebook = build_codebook(tree)
        encoded = encode(text, codebook)
        decoded = decode(encoded, tree)
        assert decoded == text

    def test_roundtrip_repetitive(self):
        text = "aaaaaaaaaabbbbbccd"
        freq = build_frequency_table(text)
        tree = build_huffman_tree(freq)
        codebook = build_codebook(tree)
        encoded = encode(text, codebook)
        decoded = decode(encoded, tree)
        assert decoded == text

    def test_roundtrip_unicode(self):
        text = "你好世界" * 5
        freq = build_frequency_table(text)
        tree = build_huffman_tree(freq)
        codebook = build_codebook(tree)
        encoded = encode(text, codebook)
        decoded = decode(encoded, tree)
        assert decoded == text

    def test_encode_empty_raises(self):
        with pytest.raises(ValueError, match="不能为空"):
            encode("", {"a": "0"})

    def test_decode_empty_raises(self):
        with pytest.raises(ValueError, match="不能为空"):
            decode("", build_huffman_tree(Counter(a=1)))
