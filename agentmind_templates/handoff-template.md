# 移交摘要模板 v0.1

当 agent 完成任务后，应在 `.agentmind/mind/handoff.md` 写入以下内容，供下一任 agent 快速接手。**控制在 500 tokens 以内**。

## 模板

```markdown
<!-- handoff: <project-name> v<version> -->
<!-- agent: <上一任 agent 标识> -->
<!-- date: <YYYY-MM-DD> -->

## 一句话
<这个项目是干什么的，10字以内>

## 架构
<模块调用链，箭头表示，一行>

## 函数契约
| 函数 | 签名 | 说明 |
|------|------|------|
| <name> | <(args) -> return> | <一句话> |

## 关键决策
- <不可违反的决策1>
- <不可违反的决策2>

## 当前状态
<测试通过情况> | <待办事项>
```

## 编写规则

1. **函数契约只列"下一任 agent 可能需要调用的"函数**，内部辅助函数不列
2. **关键决策用否定句或禁令形式**（"不用 X"、"不调 Y"），因为 agent 倾向于引入新东西
3. **当前状态用 `|` 分隔多个要点**，压缩 token
4. **一句话不超过 10 个字**，避免啰嗦
5. 如果模块数 > 5，架构行改用列表

## 示例

```markdown
<!-- handoff: hcompress v0.1.0 -->
<!-- agent: deepseek-v4-pro -->
<!-- date: 2026-07-29 -->

## 一句话
Huffman文本压缩工具

## 架构
cli.py → compressor.py → huffman.py + bitstream.py

## 函数契约
| 函数 | 签名 | 说明 |
|------|------|------|
| compress | (text:str)->bytes | 压缩文本 |
| decompress | (data:bytes)->str | 解压为文本 |
| cmd_compress | (in:str,out:str) | CLI压缩入口（不改签名） |
| cmd_decompress | (in:str,out:str) | CLI解压入口（不改签名） |

## 关键决策
- CLI 不用 click/argparse，用 sys.argv（零外部依赖）
- CLI 不调 huffman.py 或 bitstream.py 的函数，只调 compressor
- 文件 I/O 用 pathlib.Path

## 当前状态
32测试全过 | 待办：加--help详细输出 | 待办：加--verbose
```
