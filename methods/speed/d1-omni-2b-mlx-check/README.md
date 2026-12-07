# d1-omni-2b-mlx 能否在 oMLX 上运行（2026-12-06）

模型：`LiquidAI/d1-Omni-2B-MLX-8bit`（LM Studio 里的 ID 是 `d1-omni-2b-mlx`，arch `lfm3_omni`，支持视觉、音频和工具调用）。

## 结论：跑不起来，但和换成 oMLX 无关

| MLX 运行时 | 结果 | 报错 |
|---|---|---|
| oMLX nax 0.8.0（当前选中） | 加载失败 | `... is not a supported decision model in LM Studio (Clef, OpenJev or Decision 3.0). D1 is not supported` |
| mlx-llm 1.15.2（普通版和 nax 版） | 加载失败 | `Model type d1_lfm3_omni not supported. No module named 'mlx_vlm.speculative.drafters.d1_lfm3_omni'` |
| mlx-llm 1.14.0（普通版和 nax 版）、1.13.1 | 加载失败 | `Model type lfm3_omni not supported` |

- 2026-11-17 的 LM Studio 日志里已经是同样的报错，所以这个 MLX 版在本机从来没跑通过。
- **image-clean 不受影响。** 它用的是另一个模型 `d1-omni-2b`（`LiquidAI/d1-Omni-2B-GGUF`，decision 类型，走 llama.cpp 的 `/v1/systemone` 接口），和 MLX 运行时无关。
- 测完已把 MLX 运行时恢复为 oMLX nax 0.8.0。
- 2026-12-06 已按用户要求删除这个 MLX 版（约 2.7 GB）。需要复测时要先重新下载。

## 复测

`check.py` 会测文字（速度）、图片（红色方块）、音频（`say` 生成的语音）和工具调用四项，结果追加写入 `results.jsonl`：

```bash
python3 -I check.py <标签> <image.png> <speech.wav>
```

等 LM Studio 或 oMLX 更新后，可以用它复测。
