# LFM3-1.7B：GGUF Q8_0 vs MLX 8bit 速度对比

测试日期：2026-12-07 · 机器：Apple M5 Max, 64GB
模型：`LiquidAI/LFM3-1.7B`（1.73B，256K 上下文，默认开思考）。

| 变体 | LM Studio 模型 key | 引擎 | 大小 |
|---|---|---|---|
| `LFM3-1.7B-GGUF` / `LFM3-1.7B-Q8_0.gguf`（SHA256 与 HF 一致，未过时） | `lfm3-1.7b` | llama.cpp 2.86.0（FA 开，batch 2048/512） | 1.85 GB |
| `LFM3-1.7B-MLX-8bit` | `lfm3-1.7b-mlx` | oMLX 0.8.0 (nax) | 1.86 GB |

两个是不同的 key，下载 MLX 版没有挤掉 GGUF 变体（不同于 hub 模型的同 key 多格式）。

采样：官方 general 参数 `temperature 0.1, top_k 50, repeat_penalty 1.1`；parallel 4。脚本 `bench.py`，原始数据 `results.jsonl`。

## 结果

| 项 | GGUF Q8_0 | MLX 8bit (oMLX) | MLX/GGUF |
|---|---|---|---|
| 短题生成（4 题 × 3 次，800 token，8K ctx） | 201.3 tok/s（199–203） | 233.4 tok/s（233–234） | 1.16× |
| 预填充 9.8K token（16K ctx） | 8670 tok/s，首 token 1.13 s | 7465 tok/s，1.31 s | 0.86× |
| 预填充 38K token（64K ctx） | 7256 tok/s，首 token 5.24 s | 10834 tok/s，3.51 s | 1.49× |
| 38K 上下文后的生成 | 141.2 tok/s | 189.1 tok/s | 1.34× |
| 多轮（11.7K 前缀）第 2、3 轮首 token | 0.026 / 0.024 s | 0.23 / 0.13 s | 两者都复用了缓存 |
| 多轮生成 | ~186 tok/s | ~216 tok/s | 1.16× |
| 加载时间（8K ctx） | 3.7 s | 5.0 s | |

正确性抽查：同一道算术题（14:35→17:10 多少分钟）两边都答 155，思考内容都正确拆到 `reasoning_content`。

## 结论

- **MLX 8bit + oMLX 更快**：生成快 16%，长上下文下预填充快 49%、生成快 34%。只有 ~10K 的中等提示预填充略慢（-14%，差 0.2 s）。
- 多轮缓存两边都有效；GGUF 续轮更快（0.02 s vs 0.1–0.2 s），实际无感。
- MLX 的 `usage.completion_tokens_details.reasoning_tokens` 严重少记（18 vs GGUF 687，内容相近），统计思考量要看文本，不要看这个字段。
- MLX 加载只接受 `context_length` / `parallel`，没有 FA、batch 等参数可调；GGUF 可调的更多。
- 本测只测速度和一道正确性抽查，没有测两种格式的质量差异。
