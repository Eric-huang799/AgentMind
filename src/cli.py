import sys
import time
from pathlib import Path
from src.compressor import compress, decompress


def cmd_compress(input_path: str, output_path: str):
    text = Path(input_path).read_text(encoding="utf-8")
    original_size = len(text.encode("utf-8"))

    t0 = time.perf_counter()
    data = compress(text)
    elapsed = time.perf_counter() - t0

    Path(output_path).write_bytes(data)
    compressed_size = len(data)
    ratio = (1 - compressed_size / original_size) * 100 if original_size > 0 else 0

    print(f"  原始: {original_size}B → 压缩: {compressed_size}B ({ratio:.1f}%)")
    print(f"  耗时: {elapsed:.3f}s")


def cmd_decompress(input_path: str, output_path: str):
    data = Path(input_path).read_bytes()

    t0 = time.perf_counter()
    text = decompress(data)
    elapsed = time.perf_counter() - t0

    Path(output_path).write_text(text, encoding="utf-8")
    print(f"  解压完成: {len(data)}B → {len(text)} chars")
    print(f"  耗时: {elapsed:.3f}s")


def main():
    if len(sys.argv) < 2:
        print("hcompress v0.1.0 — Huffman 文本压缩工具")
        print("用法: python -m src.cli compress <input> <output>")
        print("      python -m src.cli decompress <input> <output>")
        sys.exit(1)

    cmd = sys.argv[1]
    if cmd == "compress" and len(sys.argv) == 4:
        cmd_compress(sys.argv[2], sys.argv[3])
    elif cmd == "decompress" and len(sys.argv) == 4:
        cmd_decompress(sys.argv[2], sys.argv[3])
    else:
        print(f"未知命令或参数不足: {cmd}")
        sys.exit(1)


if __name__ == "__main__":
    main()
