<!-- handoff: hcompress v0.1.0 -->
<!-- agent: deepseek-v4-pro (哈尔) -->
<!-- date: 2026-07-29 -->

## 一句话
Huffman文本压缩工具

## 架构
cli.py → compressor.py → huffman.py + bitstream.py

## 函数契约
| 函数 | 签名 | 说明 |
|------|------|------|
| compress | (text:str)->bytes | 压缩文本为.hcp格式 |
| decompress | (data:bytes)->str | 解压.hcp为文本 |
| cmd_compress | (in:str,out:str) | CLI压缩入口（不改签名） |
| cmd_decompress | (in:str,out:str) | CLI解压入口（不改签名） |
| encode | (text,codebook)->str | Huffman编码(01字符串) |
| decode | (bitstring,root)->str | Huffman解码 |
| BitWriter | .write_bits(s).flush_to_bytes() | 位写入器 |
| BitReader | .read_bits(n) | 位读取器 |

## 关键决策
- CLI只用sys.argv，不引入click/argparse（零依赖）
- CLI不调huffman/bitstream的函数，只调compressor
- 文件I/O用pathlib.Path
- 压缩格式：[4B头长][JSON头UTF-8][压缩体]
- encode返回01字符串非bytes（职责分离）

## 当前状态
32测试全过 | 待办：加--help | 待办：加--verbose | 待办：加--stats
