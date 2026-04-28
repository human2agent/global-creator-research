# Global Creator Research Skill

> **Batch research engine for top creators across 15 global content platforms.**
> Outputs standardized, multi-language creator SKILL handbooks with 8-chapter deep analysis.

[中文](#项目简介) | [English](#project-overview) | [हिंदी](#परियोजना-का-अवलोकन)

---

## Project Overview

`skill-global-creator-research` is an AI-powered batch research engine that investigates top creators on global content distribution platforms and generates reusable creator SKILL handbooks. Each handbook contains 8 standardized chapters covering the creator's profile, platform ecology, success factors, content DNA, production SOP, beginner guide, taboo list, and AI invocation commands.

### What This Skill Does

1. **Batch Research**: Searches and collects intelligence on top creators across 15 platforms
2. **Deep Analysis**: Extracts content DNA, narrative formulas, visual styles, and emotional curves
3. **Multi-Language Output**: Generates SKILL handbooks in the creator's native language + English
4. **Standardized Format**: Every handbook follows the same 8-chapter structure for consistency
5. **AI-Ready**: Each handbook includes an `/invoke` command for direct AI content generation

### Supported Platforms (15)

| Region | Platforms | Languages |
|--------|-----------|-----------|
| China | Douyin, Bilibili, Xiaohongshu, Kuaishou, WeChat MP, WeChat Video, Audio | Chinese (zh) |
| Global | YouTube, TikTok, Instagram Reels | English (en) |
| India | Moj, Josh, Roposo | Hindi (hi) + English (en) |
| SE Asia | LINE | English (en) |
| Africa | LekeeLekee | English (en) |

**Total**: 31 creator targets, 49 SKILL files, 3 languages

![EvoSkill](https://img.shields.io/badge/EvoSkill-Darwinian%20Evolution%20v2.2-green)
![Fitness](https://img.shields.io/badge/Avg%20Fitness-91.1%2F100-brightgreen)
![Thriving](https://img.shields.io/badge/🌳%20Thriving-46%2F49-success)

### EvoSkill Evolution System

This skill now includes a **Darwinian evolution framework** that enables continuous iteration:

| Component | File | Purpose |
|-----------|------|---------|
| Evolution Framework | `references/evolution.md` | Genome/Gene/Allele/Fitness/Selection/Mutation/Speciation/Extinction concepts |
| Fitness Scorecard | `references/fitness-scorecard.md` | 5-dimension scoring rubric (0-100) |
| Evolution Engine | `scripts/evolve.py` | CLI tool for scanning, scoring, and mutation queue generation |

**Run evolution scan**:
```bash
python3 scripts/evolve.py --scan skills_library/ --fitness-report reports/fitness_report.md --mutate-list reports/mutation_queue.json --budget 10
```

**Status Legend**: 🌳 Thriving (85-100) → 🌿 Healthy (70-84) → 🍂 Stressed (55-69) → 🥀 Endangered (40-54) → 💀 Extinct (0-39)

---

## 项目简介

`skill-global-creator-research` 是一个 AI 驱动的批量调研引擎，用于调研全球内容分发平台的头部创作者，并输出可复用的创作者 SKILL 手册。每份手册包含 8 个标准化章节，涵盖创作者档案、平台生态、成功密码、内容 DNA、生产 SOP、启动方案、禁忌清单和 AI 调用指令。

### 这个技能做什么

1. **批量调研**：在 15 个平台上搜索和收集头部创作者情报
2. **深度分析**：提取内容 DNA、叙事公式、视听风格、情绪曲线
3. **多语言输出**：按创作者国籍生成对应语言 + 英文的 SKILL 手册
4. **标准化格式**：每份手册遵循相同的 8 章节结构
5. **AI 就绪**：每份手册包含 `/invoke` 命令，可直接用于 AI 内容生成

### 支持平台（15个）

| 地区 | 平台 | 语言 |
|------|------|------|
| 中国 | 抖音、B站、小红书、快手、公众号、视频号、音频平台 | 中文 |
| 全球 | YouTube、TikTok、Instagram Reels | 英文 |
| 印度 | Moj、Josh、Roposo | 印地语 + 英文 |
| 东南亚 | LINE | 英文 |
| 非洲 | LekeeLekee | 英文 |

**总计**：31 个创作者目标，49 个 SKILL 文件，3 种语言

---

## परियोजना का अवलोकन

`skill-global-creator-research` एक AI-संचालित बैच अनुसंधान इंजन है जो वैश्विक सामग्री वितरण प्लेटफार्मों पर शीर्ष रचनाकारों की जांच करता है और पुन: प्रयोज्य रचनाकार SKILL हैंडबुक उत्पन्न करता है। प्रत्येक हैंडबुक में 8 मानकीकृत अध्याय शामिल हैं जो रचनाकार प्रोफाइल, प्लेटफॉर्म पारिस्थितिकी, सफलता कारकों, सामग्री DNA, उत्पादन SOP, शुरुआती मार्गदर्शिका, वर्जित सूची और AI आह्वान कमांड को कवर करते हैं।

### समर्थित प्लेटफार्म (15)

| क्षेत्र | प्लेटफार्म | भाषाएं |
|---------|------------|--------|
| भारत | Moj, Josh, Roposo | हिंदी (hi) + अंग्रेजी (en) |
| ग्लोबल | YouTube, TikTok, Instagram Reels | अंग्रेजी (en) |
| चीन | Douyin, Bilibili, Xiaohongshu, Kuaishou, WeChat MP, WeChat Video, Audio | चीनी (zh) |
| एसई एशिया | LINE | अंग्रेजी (en) |
| अफ्रीका | LekeeLekee | अंग्रेजी (en) |

**कुल**: 31 रचनाकार लक्ष्य, 49 SKILL फाइलें, 3 भाषाएं

---

## Directory Structure

```
skill-global-creator-research/
├── SKILL.md                      # Engine rules & workflow (this skill's core)
├── README.md                     # This file — project overview
├── CHANGELOG.md                  # Version history & roadmap
├── references/
│   ├── platforms.md              # 15-platform matrix with algorithm details
│   └── creators.md               # 31-creator index with follower data
└── [output goes to:]
    skills_library/global_creator_skills/
    ├── README.md                 # Main index with quick navigation
    ├── youtube/
    │   ├── skill_ali_abdaal/
    │   │   ├── SKILL.md          # Chinese analysis version
    │   │   └── SKILL_EN.md       # English version
    │   ├── skill_emma_chamberlain/
    │   │   ├── SKILL.md + SKILL_EN.md
    │   └── skill_mkbhd/
    │       ├── SKILL.md + SKILL_EN.md
    ├── tiktok/
    │   ├── skill_zach_king/      (SKILL.md + SKILL_EN.md)
    │   ├── skill_laurdiy/          (SKILL.md + SKILL_EN.md)
    │   └── skill_khaby_lame/       (SKILL.md + SKILL_EN.md)
    ├── douyin/                     (3 creators, zh only)
    ├── bilibili/                   (3 creators, zh only)
    ├── xiaohongshu/                (3 creators, zh only)
    ├── kuaishou/                   (3 creators, zh only)
    ├── instagram_reels/            (3 creators, zh + en)
    ├── wechat_gzh/                 (3 creators, zh only)
    ├── india_moj/
    │   └── skill_faisal_shaikh/
    │       ├── SKILL.md            # Chinese analysis
    │       ├── SKILL_EN.md         # English
    │       └── SKILL_HI.md         # Hindi (Devanagari)
    ├── india_josh/
    │   └── skill_triggered_insaan/ (SKILL.md + SKILL_EN.md + SKILL_HI.md)
    ├── india_roposo/
    │   └── skill_live_commerce/    (SKILL.md + SKILL_EN.md + SKILL_HI.md)
    ├── sea_line/                   (1 category, zh + en)
    ├── africa_lekeelekee/          (1 category, zh + en)
    ├── audio_platform/             (1 category, zh + en)
    └── wechat_channels/            (1 category, zh only)
```

---

## Language Support

| Language | File Suffix | # of Creators | Use Case |
|----------|-------------|---------------|----------|
| **Chinese** | `SKILL.md` | 31 | Chinese users researching/analyzing creators |
| **English** | `SKILL_EN.md` | 15 | English-speaking creators & researchers |
| **Hindi** | `SKILL_HI.md` | 3 | Indian local creators (Moj/Josh/Roposo) |

**Language Rules**:
- **Indian creators**: Generate all 3 languages (zh + en + hi)
- **Other overseas creators**: Generate zh + en
- **Chinese creators**: Generate zh only

---

## Quick Start

### For Researchers (Chinese)

```bash
# 查看平台清单
cat references/platforms.md

# 查看创作者索引
cat references/creators.md

# 调用 Ali Abdaal SKILL 生成内容
/invoke skill_ali_abdaal topic="被动收入策略" duration="20分钟"

# 调用 papi酱 SKILL 生成内容
/invoke skill_papi_jiang topic="职场吐槽" duration="3分钟"
```

### For Creators (English)

```bash
# Generate Ali Abdaal-style knowledge vlog script
/invoke skill_ali_abdaal_en topic="passive income strategies" duration="20 minutes"

# Generate Khaby Lame-style silent comedy script
/invoke skill_khaby_lame_en original_video="complicated hack" simple_solution="simple way" duration="20s"
```

### For Indian Creators (Hindi)

```bash
# Moj शॉर्ट ड्रामा स्क्रिप्ट जनरेट करें
/invoke skill_faisal_shaikh_hi theme="दोस्ती कॉमेडी" language="hindi" duration="30s"

# Josh रिएक्शन वीडियो स्क्रिप्ट जनरेट करें
/invoke skill_triggered_insaan_hi target_video="भारतीय वीडियो" style="roast" duration="15min"

# Roposo लाइव कॉमर्स स्क्रिप्ट जनरेट करें
/invoke skill_roposo_live_commerce_hi category="साड़ी" language="hindi" duration="2h"
```

---

## 8-Chapter Standard Format

Every creator handbook contains these 8 chapters:

| # | Chapter | Description |
|---|---------|-------------|
| 1 | **Creator Profile** | Name, platform, followers, persona, masterpieces, monetization |
| 2 | **Platform Ecology** | MAU, algorithm, traffic logic, core metrics, content trends |
| 3 | **Success Code** | 6 key reasons with evidence and transferable methodology |
| 4 | **Content DNA** | Narrative formula, visual style card, persona card, emotion curve, catchphrases |
| 5 | **Production SOP** | 6-stage workflow, time budgets, QC checkpoints, team config, equipment |
| 6 | **Starter Guide** | 90-day 3-phase plan for beginners with minimum budget |
| 7 | **Taboo List** | 🔴 Fatal / 🟡 Severe / 🟢 Caution level rules |
| 8 | **AI Invocation** | `/invoke skill_{name}_{lang} ...` command template |

---

## Stats

| Metric | Value |
|--------|-------|
| Platforms | 15 |
| Named Creators | 26 |
| Categories | 5 |
| Total Research Targets | 31 |
| SKILL Files | 49 (31 zh + 15 en + 3 hi) |
| Languages | 3 (Chinese, English, Hindi) |
| Regions | 6 (China, USA/UK, India, SE Asia, Africa, Global) |
| Total Lines | 14,090+ |
| Total Characters | 452KB+ |

---

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for version history.

**Latest: v2.1** (2026-04-27)
- Added 15 English SKILL files for overseas creators
- Added 3 Hindi SKILL files for Indian creators
- Added `references/platforms.md` and `references/creators.md`
- Added this README.md with multi-language support

---

## License

This skill is generated for research and educational purposes. All creator data is sourced from publicly available platform statistics. Follower counts and revenue estimates are approximate and subject to change.

---

## Contributors

- **Engine Design**: AI Agent with skill-creator framework
- **Data Sources**: Social Blade, YouTube/TikTok/Instagram public data, platform analytics, industry reports
- **Last Updated**: 2026-04-27

---

<p align="center">
  <b>Global Creator Research Skill — Know the best, create better.</b><br>
  <sub>15 Platforms · 31 Creators · 49 SKILL Files · 3 Languages</sub>
</p>
