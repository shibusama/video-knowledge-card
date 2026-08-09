---
name: video-knowledge-card
description: "把视频（抖音/B站/微信视频号等）转成文字稿，再按用户选定的艺术风格生成竖版知识卡片图片。When to use: 用户提供视频链接或视频文件，要求转文字稿、做知识卡片、做总结图、生成海报式知识点图；或用户提到之前用过的风格（波普/赛博/蒸汽波/玻璃拟态/包豪斯/深色科技）做卡片时。触发词：知识卡片、总结图、视频转文字、做张XX风格的图。"
---

# 视频知识卡片 (Video Knowledge Card)

把视频内容转成「文字稿 + 知识卡片图」的完整工作流。核心方法论：**内容用 AI 提炼，文字用 HTML 渲染保证 100% 准确，视觉背景用 AI 生图**。

## 工作流总览

```
视频链接 → ①解析下载 → ②转写文字稿 → ③提炼总结 → ④生成知识卡片 → 交付
```

## 步骤

### 1. 解析并下载视频
- 抖音短链接：`curl -L` 跟随重定向拿真实 `douyin.com/video/{id}` 地址。
- 用 Playwright + 本机 Chrome 打开视频页，监听 `response` 事件抓取 `douyinvod.com` 的媒体 URL（视频流 `media-video-avc1` + 音频流 `media-audio-und-mp4a` 可能分离，需分别下载后用 ffmpeg 合并）。
- 微信视频号预览页拿不到视频本体，直接告知用户无法转写。

### 2. 语音转文字
- ffmpeg 提取音频：`-vn -ac 1 -ar 16000 -c:a pcm_s16le out.wav`
- Groq Whisper API（`whisper-large-v3-turbo`，`response_format=verbose_json`，`language=zh`），key 在 `~/.agent-reach/config.yaml` 的 `groq_api_key`。
- 保存原始 JSON + 修正错别字后的 Markdown 文字稿（含时间轴分段）到 outputs。

### 3. 提炼总结
- 从文字稿提取：核心主题、要点列表、金句/信号、来源信息（作者、日期、互动数据）。
- 知识卡片文案要**短而准**：标题大字 + 4-7 个要点 + 一句总结。

### 4. 生成知识卡片
- **首选混合方案**：Seedream 生成无文字风格背景（竖版 1440x2560，提示词末尾加"无任何文字、无字母、无水印，纯背景图"）→ PIL 缩放到 1080x1920 → 写 HTML/CSS 叠字 → Playwright 截图 1080x1920。
- 风格选择见 `references/styles.md`（用户已用过的风格库，含配色/元素/已有背景图）。
- 若用户只要纯文字版或信息密集，可跳过 AI 背景直接用 HTML 渲染。

### 5. 交付
- 文字稿 `.md` 和卡片 `.png` 都放 `./outputs`。
- 回复中展示卡片图片（Markdown 绝对路径）+ 文字稿链接。

## 工具与配置

| 工具 | 说明 |
|---|---|
| Seedream 生图 | 火山方舟 Agent Plan，`scripts/gen_ark.py`，需 `ARK_API_KEY` 环境变量（用户已配置） |
| Groq 转写 | key 在 `~/.agent-reach/config.yaml` |
| ffmpeg | WinGet 安装，`系统 PATH 中的 ffmpeg` |
| Playwright | `./work\node_modules\playwright-core` |

## 关键约束

- 卡片尺寸默认 **1080x1920**（9:16 手机竖版）。
- Seedream 5.0 lite 要求图片最小 3,686,400 像素（1152x2048 不够，用 1440x2560 或 2048x2048）。
- 文字必须 100% 准确：AI 生图只用于背景/装饰，正文用 HTML 叠层。
- 中文文件名在 PowerShell 管道传 Python 会乱码：脚本输出用 ASCII 名，再用 PowerShell `Copy-Item` 改中文名。
