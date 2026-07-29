---
task_id: "feat-normalize-20260729"
parent_task: null
agent: "claude-opencode"
commit_before: "a3f8c1d"
commit_after: "b7e2f9a"
status: completed
tokens_distilled: 450
---

## 任务目标
为 audio_preprocessor 模块的 to_melspec 函数新增 normalize 参数，支持对 mel-spectrogram 进行零均值单位方差归一化。

## 关键决策
- normalize 默认值设为 False，确保向后兼容，避免破坏下游 transcription_engine 的数值假设
- 归一化策略采用 per-utterance 独立归一化而非 batch-level，因为不同音频的能量分布差异很大
- 不引入额外的归一化库（如 torchaudio.transforms），保持依赖最小化

## 修改位置
- `src/preprocessor.py:34` — 新增 normalize 参数到 to_melspec 函数签名
- `src/preprocessor.py:56-62` — 新增归一化逻辑：减去均值，除以标准差（加 epsilon 1e-8 防除零）
- `tests/test_preprocessor.py:89-105` — 新增 4 个测试用例：正常归一化、全零输入、单值输入、NaN 传播

## 遇到的约束
- frozen_element `n_mels: int = 80` 不允许修改默认值，因此新增参数放在其后
- frozen_element `normalize: bool = False` 在本次修改中被创建，标记为"不可将默认值改为 True"

## 验证结果
- 4 个新增测试全部通过
- 回归测试 12/12 通过
- 测试覆盖率从 68% 提升至 72%

## 遗留问题 / 下一步建议
- 极端值输入（inf, -inf）未覆盖，建议补充
- 多通道输入场景未测试（当前仅支持 mono）
- mel_basis 缓存重构作为独立技术债务任务处理，不与本次变更混合
