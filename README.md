# local-model-lab-data

本地模型实验室（lab.cjantwhy.com）的公开数据：测试方法、脚本、作品、分数、截图和测速结果。网站代码在另一个仓库。

> 说明文字待重写。

## 目录

| 路径 | 内容 |
|---|---|
| `methods/creativity/` | 创造力测试的题目（`prompts.md`）、评分标准（`rubric.md`）和生成、截图、评分脚本（`harness/`） |
| `methods/speed/<测试>/` | 各次测速的脚本和说明 |
| `data/creativity/runs.json` | 各轮测试的索引：模型、日期、均分、能运行几份、是否计入对比 |
| `data/creativity/<轮次>/scores.json` | 该轮 18 题的分数和评分理由 |
| `data/creativity/<轮次>/<题号>/` | `index.html` 作品原文；`shots/` 截图；`meta.json` 生成耗时和 token；`capture.json` 报错和帧率；`design.md` 设计稿（组合测试）；修复记录（`check.json`、`runtime*.json`、`index.orig.html`） |
| `data/speed/<环境>/<测试>/` | 测速原始结果（`*.jsonl`）和 LM Studio 加载配置 |
| `MANIFEST.json` | 每个文件的 sha256 和它在私有工作区里的来源 |

- 模型思考过程（`reasoning.md`、`design-reasoning.md`）只附在 0 分题里，用来看失败原因。
- `counted: false` 的轮次（如 `rt-test`）是流程试验，不计入分数对比。
- 作品是模型生成的代码，请在沙箱里打开。

## 更新

本仓库由 `export/export.py` 从私有工作区单向生成，不要手工改 `data/` 和 `methods/`。

```bash
python3 -I export/export.py --check   # 只检查
python3 -I export/export.py           # 导出
```

加一轮测试或一个测速目录：改 `export/sources.json`，再跑导出。

## 许可

- 代码（`export/` 和 `methods/` 下的脚本）：MIT，见 `LICENSE`。
- 数据（`data/` 下的作品、截图、分数、测速结果）和 `methods/` 下的文档：CC BY 4.0，见 `LICENSE-DATA`。
