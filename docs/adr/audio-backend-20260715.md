# ADR: 音频处理后端选型

- **状态**: adopted
- **日期**: 2026-07-15
- **决策者**: Eric + AgentMind 实验 v0.1

## 背景

项目需要一套音频处理后端，用于语音识别系统的预处理阶段。核心需求：读取 WAV 文件 → 提取频谱特征 → 传给转录模型。

## 决策

选择 **librosa** 作为音频处理后端。

## 理由

1. 纯 Python 实现，跨平台零配置，不依赖系统级音频库
2. API 稳定，文档完整，社区活跃
3. 与 numpy 无缝集成，方便后续的特征工程
4. 实验验证：在 16kHz/mono 场景下，提取 mel-spectrogram 的延迟 <5ms，满足实时性要求

## 后果

- 优点：开发效率高，团队成员无需学习新工具
- 缺点：librosa 的 FFT 实现在某些 CPU 上不如 torchaudio 快，但差异在 10% 以内，可接受
- 风险：librosa 大版本升级可能引入 API 变更，需锁定版本

## 否决的备选方案

### torchaudio
- 功能更强，支持 GPU 加速
- 否决理由：引入 PyTorch 依赖（~800MB），对纯预处理场景过于沉重，且 GPU 加速在此场景收益极小

### scipy.signal
- 底层可控，无额外依赖
- 否决理由：需要手动实现 mel 滤波器组，代码量和出错概率显著增加，ROI 低

### 自研 FFT 管线
- 完全可控，零外部依赖
- 否决理由：重复造轮子，开发周期至少 2 周，且性能大概率不如成熟库

## 参考资料

- librosa 官方文档: https://librosa.org/doc/latest/
- 实验数据记录于 `experiments/v0.1-audio-backend-benchmark.md`
