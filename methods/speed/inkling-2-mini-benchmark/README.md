# Inkling 2 Mini（`inkling2_loop`）：LM Studio 调优

测试日期：2026-12-06 · 机器：Apple M5 Max, 64GB
模型：26.4B 参数，128 个专家、每 token 激活 8 个；中间第 6–18 层用同一套权重跑 3 遍，按算力相当于 5.4B 激活。

## 最终推荐（已写入本机）：oMLX 运行时 + `mlx-community/Inkling-2-Mini-oQ4e-mtp` + DSpark

| 项 | GGUF + llama.cpp（FA 关） | **oMLX 0.8.0 + DSpark** |
|---|---|---|
| 写代码 / 重构 / 写测试 / 聊天 | 52 / 52 / 52 / 52 tok/s | **115 / 97 / 96 / 83** |
| 冷读入 2.4 万 / 4.9 万 / 10 万 token | 51 / 136 / 405 秒 | **8 / 17 / 38 秒**（2600–3000 tok/s） |
| 长上下文生成（同上） | 38–41 / 31–34 / 24–25 | **81–86 / 86–89 / 80–102** |
| 多轮追问（2.4 万 token 上下文） | 1–3 秒 | **0.3–1.3 秒** |
| 难题组 medium | 24/24，14.4 分钟 | **24/24，7.3 分钟**（平均 111 tok/s） |

- 模型 ID：`inkling-2-mini-oq4e-mtp`（不是 `thinkingmachines/inkling-2-mini`）。`lms load inkling-2-mini-oq4e-mtp -y` 会自动带上全部设置。
- 运行时：`omlx-mac-arm64-apple-metal-nax-advsimd@0.8.0`，这是 MLX 格式的选中运行时，**会影响本机所有 MLX 模型**。0.7.0 也能跑，但开不了 DSpark。
- 每个模型的默认配置：`~/.lmstudio/.internal/user-concrete-model-default-config/mlx-community/Inkling-2-Mini-oQ4e-mtp.json`，副本是 `lmstudio-default-config.omlx.json`。内容：ctx 65536、DSpark 开、temp 1 / top_p 1 / min_p 0 / repeat 1、最大输出 32768。
- **DSpark 开关**：官方原始权重自带 `mtp.safetensors`（0.32B 的 DSpark 草稿模块）；lmstudio-community 的版本都把它丢掉了，mlx-community 的 oQ4e-mtp 保留了它。LM Studio 的 CLI 和 REST 都不暴露这个开关，传 `speculative_draft_mtp` 会报 "requires ... bundled MTP weights"。只能在每个模型的默认配置里写 `llm.load.speculativeDecoding.draftDspark: true`，脚本是 `set_dspark.py on|off`。日志里出现 "bundled DSpark ... active" 即生效。草稿接受率：聊天约 50%，写代码 65–95%。
- **effort 只能改模板文件**：这个模型不在 LM Studio 的 hub 里，请求里传的 `reasoning_effort` 会被忽略，日志警告 "cannot be converted to any custom KVs"。LM Studio 的模板覆盖对 oMLX 也无效，oMLX 直接读模型目录里的 `chat_template.jinja`。所以已把那里的默认值从 0.9 改成 0.7（medium），原文件备份为 `omlx-chat_template.orig.jinja`。**重新下载或更新模型会覆盖这个修改**；目前也无法按请求切换档位。
- **oMLX 的 SSD 前缀缓存**：位置 `~/.lmstudio/.internal/prompt-cache/omlx`，上限默认 291 GB。测试一个多小时就涨到 54 GB，已清空。如果磁盘吃紧，删掉这个目录即可（先卸载模型）。
- oMLX 加载比较慢：冷启动约 48 秒，再次加载约 6 秒。
- 测 oMLX 的冷读入时，每次请求开头都加了随机串（`bench_longctx.py`），避免命中 SSD 缓存导致数据虚高。

---

以下是 GGUF / llama.cpp 和 mlx-llm 的调优过程，留作记录。2026-12-06 已按用户要求删除这两个旧版本（lmstudio-community 的 GGUF 和 MLX-4bit）及其 hub 条目和默认配置，配置副本见 `lmstudio-default-config.json`（GGUF）和 `lmstudio-default-config.before.json`（最初的原文件）。

## GGUF 结论（`thinkingmachines/inkling-2-mini@q4_k_m`，llama.cpp 2.86.0，已删除）

| 项 | 值 | 依据 |
|---|---|---|
| **Flash Attention** | **关** | 开启时生成 27.5 tok/s，关闭 52.0 tok/s（1.9 倍）；24K 上下文时开启只有 6 tok/s。答题质量相同 |
| MTP / 草稿模型 | 不可用 | GGUF 里没有 MTP 头，加载报错 "requires a GGUF model with a bundled supported MTP head"；也没有同词表的小模型可当草稿 |
| 上下文 | 65536 | 128K 时 10 万 token 冷读入要 6.7 分钟；64K 的内存约 21 GB；和日常的 qwen 8K（~37 GB）同时加载合计约 58 GB，接近 64 GB 上限，没有实测同时加载 |
| batch | 默认（2048 / ubatch 512） | 512、4096 以及 ubatch 1024、2048 都不更快，ubatch 越大读入越慢 |
| 专家数、parallel | 默认（8 / 4） | 专家数降到 6 或 4、parallel=1 都没提速 |
| **reasoning effort** | **medium（0.7）** | 难题组 24/24，和 high 一样，耗时只有一半；xhigh 有 2 题想满 16K 被截断 |
| 采样 | temp 1.0, top_p 1.0, min_p 0, repeat penalty 1.0 | Unsloth 给 Inkling 家族的推荐值（Mini 没有单独的官方值）；用 LM Studio 默认值（rp 1.1, min_p 0.05）思考会变长 |
| 最大输出 | 32768 | 模型卡提醒偶尔会陷入长推理循环，建议限制输出 token |

配置文件：`~/.lmstudio/.internal/user-concrete-model-default-config/thinkingmachines/inkling-2-mini.json`（副本：`lmstudio-default-config.json`；改动前的原文件：`lmstudio-default-config.before.json`，原来只设了 ctx 131072）。

```bash
lms load thinkingmachines/inkling-2-mini -y     # 自动带上 FA 关闭和 ctx 65536
lms load thinkingmachines/inkling-2-mini -c 131072 -y   # 需要长上下文时（约 25 GB）
```

- 用 `lms load` 或 REST `/api/v1/models/load` 时，**显式参数会覆盖默认配置**。脚本里如果写了 `flash_attention: true`，速度会掉一半。
- Effort 默认值存在模型自定义字段 `ext.virtualModel.customField.thinkingmachines.inkling2Mini.reasoningEffort` 里，字段定义来自 hub 的 `model.yaml`，自带默认值是 high。请求里传 `reasoning_effort` 仍然优先，已用 `lms log stream` 验证：不传时渲染出 "Thinking effort level: 0.7"，传 low 时是 0.2。
- 改聊天模板里的默认值（0.9）没用：LM Studio 总会把上面那个字段的值传进模板。

## mlx-llm 运行时对比（2026-12-06 下午，`lmstudio-community/Inkling-2-Mini-MLX-4bit`，NVFP4，MLX 运行时 1.15.2）

MLX 只是换了运行引擎，模型本身不变。这个 MLX 版的 config 里有 `mtp_config`，但权重里没有 MTP 张量，加 `speculative_draft_mtp` 会被静默忽略。MLX 的加载参数只有 context_length 和 parallel。

| 项 | GGUF Q4_K_M（FA 关） | MLX NVFP4 |
|---|---|---|
| 短任务生成（8K） | **52.0 tok/s** | 44.0（parallel 1：45.5） |
| 读入 2.4 万 / 4.9 万 / 10 万 token | 472 / 364 / 247 tok/s | **738 / 655 / 530 tok/s** |
| 首次读入等待（同上） | 51 / 136 / 405 秒 | **33 / 76 / 189 秒** |
| 长上下文生成（同上） | 38–41 / 31–34 / 24–25 | **42 / 38 / 32** |
| 同一对话追问（2.4 万 token 上下文） | **1.2–3 秒**（复用缓存） | **每轮 32 秒**（不复用，`bench_multiturn.py` 已确认在末尾追加时也是如此） |
| 难题组 medium | 24/24，14.4 分钟 | 23/24，17.2 分钟（1 道代码题，在误差范围内） |

**结论（与 GGUF 相比）：GGUF 更好。** 后来换成 oMLX 运行时后，读入、生成、缓存复用全面超过 GGUF，见文首。 聊天、agent、写代码都是多轮，MLX 每轮都要重新读入全部上下文，上下文越长越吃亏。MLX 只在"一次性读一篇长文档、只问一次"时更快，约 2 倍。

**变体选择的坑：** MLX 版下载后，LM Studio 会自动把它设为 `thinkingmachines/inkling-2-mini` 的默认变体（`lms ls --variants` 里带 `*` 的那个）。之后 GGUF 版用 `@q4_k_m`、文件路径或内部标识符都加载不了（报 model_not_found），只能在 LM Studio 界面里切换变体。每个模型的默认配置文件对两个变体都生效：effort 和 ctx 通用，FA 只对 GGUF 有效。

## 第一轮：短的写代码任务（`bench_speed.py` → `speed_results.jsonl`）

上下文 8192，每条提示词跑 2 次，每次生成 600 token。单位 tok/s。

| 配置 | 写代码 | 重构 | 写测试 | 聊天 | 写代码类平均 |
|---|---|---|---|---|---|
| 默认（FA 开） | 29.5 | 26.4 | 26.5 | 27.4 | 27.5 |
| **FA 关** | **52.1** | **51.8** | **52.0** | **52.1** | **52.0** |
| parallel 1 | 28.4 | 26.5 | 27.8 | 30.1 | 27.6 |
| 专家 6 | 28.7 | 26.3 | 29.3 | 27.5 | 28.1 |
| 专家 4 | 27.7 | 20.7 | 24.1 | 28.6 | 24.2 |

## 第二轮：长上下文（`bench_longctx.py` → `longctx_results.jsonl`）

用 Python 标准库源码填充上下文，再让模型基于这些代码写方法。

| 上下文 | 实际输入 | 配置 | 读入速度 | 首次读入等待 | 生成速度 | 同一对话追问的等待 |
|---|---|---|---|---|---|---|
| 32K | 2.4 万 | FA 开 | 254 tok/s | 96 秒 | 6.1–6.7 | 3.0 秒 |
| 32K | 2.4 万 | **FA 关** | 472 tok/s | 51 秒 | 38–41 | 1.2 秒 |
| 64K | 4.9 万 | FA 关 | 364 tok/s | 136 秒 | 31–34 | 1.8 秒 |
| 128K | 10 万 | FA 关 | 247 tok/s | 405 秒 | 24–25 | 3.1 秒 |

- 32K 下的 batch 变体（FA 关）：b512 471、b4096 472、ub1024 459、ub2048 418 tok/s 读入，默认值已最优。
- 128K、FA 关时 llama-server 常驻内存约 25 GB，和 LM Studio 估算的 24.4 GiB 一致。各上下文的估算：8K 17.8 GiB，32K 19.2，64K 20.9，128K 24.4，256K 31.5，512K 45.6。
- 读入速度只有 Qwen4-35B-A3B（~1.8K tok/s）的 1/4 到 1/7，长文档首轮等待明显更久。

## 第三轮：质量 vs reasoning effort（`bench_quality.py`, `hard_tasks.py` → `quality_results.jsonl`）

自动判分：数学题看 `Final answer:` 行，代码题实际执行断言（参考答案已用参考实现验证）。FA 关，上下文 32K，单次上限 16384 token。

| 配置 | 简单组（6 数学 + 4 代码，×2） | 难题组（8 数学 + 4 代码，×2） | 难题平均 token | 难题最长 | 难题耗时 |
|---|---|---|---|---|---|
| low | 20/20 | 23/24 | 1304 | 6968 | 10.5 分钟 |
| **medium** | 19/20 | **24/24** | 1781 | 8145 | **14.4 分钟** |
| high（模型默认） | 19/20 | 24/24 | 3481 | 14769 | 29.9 分钟 |
| xhigh | 20/20 | 22/24 | 5424 | 16384（截断 2 次） | 47.8 分钟 |
| high + LM Studio 默认采样 | 19/20 | — | 1448（简单组） | 10158 | — |
| high + FA 开（1 次） | 10/10 | — | 1060（简单组） | 5927 | 生成 26.8 tok/s |

- 简单组唯一的错是表达式求值 c3，medium、high 和 LM Studio 默认采样三组各错 1 次，不是档位差异。
- 思考越长生成越慢：8K 以上的回答生成速度降到 44–47 tok/s。

**局限：** 每个配置每题只跑 2 次（FA 开只跑 1 次），题目偏竞赛和算法，没测 agent 工具调用和长代码生成。没测 FA 开时 64K/128K 的表现（32K 已经慢 6 倍，所以中途停了）。没测 KV cache 量化（它要求 FA 开）。

## 重新运行

需要先开启 LM Studio 本地服务器。脚本通过 REST 反复卸载、加载模型，跑完后执行 `lms unload --all`，下次 `lms load` 会回到默认配置。

```bash
python3 -I bench_speed.py                    # 全部配置；或者指定配置名，如 fa-off default
python3 -I bench_longctx.py 32768 fa-on,fa-off
python3 -I bench_quality.py medium high      # 运行名见脚本里的 RUNS；hard-* 是难题组
python3 -I bench_multiturn.py <标签>          # 多轮追问是否复用缓存
INKLING_MODEL=inkling-2-mini-oq4e-mtp python3 -I set_dspark.py on && INKLING_MODEL=inkling-2-mini-oq4e-mtp python3 -I bench_speed.py "omlx 0.8 dspark-on"
```

结果会追加写入 `.jsonl` 文件。`bench_longctx.py` 里写死了 Python 3.15 标准库的路径。
