from collections import Counter
from heapq import heappush, heappop, heapify
from typing import Optional


class HuffmanNode:
    __slots__ = ("char", "freq", "left", "right")

    def __init__(self, char: Optional[str], freq: int,
                 left: Optional["HuffmanNode"] = None,
                 right: Optional["HuffmanNode"] = None):
        self.char = char
        self.freq = freq
        self.left = left
        self.right = right

    def __lt__(self, other: "HuffmanNode") -> bool:
        return self.freq < other.freq

    def is_leaf(self) -> bool:
        return self.left is None and self.right is None


def build_frequency_table(text: str) -> Counter:
    if not text:
        raise ValueError("输入文本不能为空，无法构建频率表")
    return Counter(text)


def build_huffman_tree(freq_table: Counter) -> HuffmanNode:
    if len(freq_table) == 0:
        raise ValueError("频率表不能为空")

    heap = [HuffmanNode(char=ch, freq=f) for ch, f in freq_table.items()]
    heapify(heap)

    if len(heap) == 1:
        node = heap[0]
        return HuffmanNode(char=None, freq=node.freq, left=node)

    while len(heap) > 1:
        left = heappop(heap)
        right = heappop(heap)
        merged = HuffmanNode(char=None, freq=left.freq + right.freq,
                            left=left, right=right)
        heappush(heap, merged)

    return heap[0]


def _traverse(node: HuffmanNode, code: str, codebook: dict[str, str]):
    if node is None:
        return
    if node.is_leaf():
        codebook[node.char] = code if code else "0"
    else:
        _traverse(node.left, code + "0", codebook)
        _traverse(node.right, code + "1", codebook)


def build_codebook(root: HuffmanNode) -> dict[str, str]:
    codebook: dict[str, str] = {}
    _traverse(root, code="", codebook=codebook)
    return codebook


def encode(text: str, codebook: dict[str, str]) -> str:
    if not text:
        raise ValueError("输入文本不能为空")
    return "".join(codebook[ch] for ch in text)


def decode(bitstring: str, root: HuffmanNode) -> str:
    if not bitstring:
        raise ValueError("bitstring 不能为空")
    if root.is_leaf():
        return root.char * len(bitstring)

    result = []
    node = root
    for bit in bitstring:
        node = node.left if bit == "0" else node.right
        if node is None:
            raise ValueError(f"无效的 bitstring：在 bit '{bit}' 处遇到空节点")
        if node.is_leaf():
            result.append(node.char)
            node = root
    return "".join(result)
