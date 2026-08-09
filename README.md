# video-knowledge-card（视频知识卡片）

把视频（抖音/B站等）转成文字稿，再按选定的艺术风格生成竖版知识卡片图片。

## 特性

- 视频链接 → 下载 → Whisper 转写 → 文字稿（含时间轴）
- 混合方案：AI 生图做背景 + HTML/CSS 精确叠字（文字 100% 准确）
- 内置风格库：深色科技 / 波普 / 赛博酷炫 / 蒸汽波 / 玻璃拟态 / 包豪斯
- 输出 1080x1920 手机竖版

## 安装

```bash
codex skills install video-knowledge-card <your-github-url>
```

或手动放到 `$CODEX_HOME/skills/` 目录下。

## 依赖

- 火山方舟 Agent Plan（Seedream 生图），环境变量 `ARK_API_KEY`
- Groq API（Whisper 转写），key 放 `~/.agent-reach/config.yaml` 的 `groq_api_key`
- ffmpeg、Python（openai 库）、Node（playwright-core）、本机 Chrome

## 风格列表

见 `references/styles.md`（含配色、HTML 特征、适用场景）。

## 目录

```
SKILL.md              # 主技能
references/styles.md  # 风格库
scripts/gen_ark.py    # Seedream 生图脚本
```