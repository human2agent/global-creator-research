---
name: skill-global-creator-research
description: >
  批量调研全球内容分发平台头部大V，输出可复用的创作SKILL手册。
  覆盖15个平台（YouTube/TikTok/抖音/Bilibili/小红书/快手/Instagram Reels/微信公众号
  /印度Moj/Josh/Roposo/东南亚LINE/非洲LekeeLekee/音频平台/微信视频号），
  每个大V输出标准化8章节SKILL.md（档案卡/平台生态/成功密码/内容DNA/生产SOP/
  启动方案/禁忌清单/AI调用指令）。
  **多语言输出**：按创作者国家生成对应语言SKILL —— 印度大V生成印地语(Hindi)+英文
  SKILL；其他海外大V生成英文SKILL；中文大V保持中文SKILL。
  当用户需要进行以下任务时触发：
  (1) 批量调研全球内容平台头部创作者，(2) 分析大V创作方法论和内容DNA，
  (3) 拆解爆款视频结构和运营策略，(4) 生成可复用的创作SKILL手册，
  (5) 跨平台创作者对比分析，(6) 短视频/本地生活/知识付费赛道研究。
---

# 全球创作者调研引擎（多语言进化版 v2.3）

批量调研全球内容分发平台头部大V，按创作者国家输出对应语言的标准化创作SKILL手册。

## 执行流程

```
Phase 1: 初始化 → Phase 2: 大V深度调研 → Phase 3: 多语言生成 → Phase 4: 质量自检 → Phase 5: 汇总索引
```

## Phase 1: 初始化

1. 读取预设平台清单（见下方）
2. 创建输出目录：`{output_dir}/global_creator_skills/`
3. 按优先级建立任务队列
4. **确定语言版本**：根据创作者国籍/平台定位，决定生成哪些语言版本

### 语言版本规则

| 创作者类型 | 语言版本 | 说明 |
|-----------|---------|------|
| **印度创作者** | `SKILL.md` (中文分析) + `SKILL_EN.md` (英文) + `SKILL_HI.md` (印地语) | 印度本土创作者需覆盖印地语本土市场 |
| **欧美/英语创作者** | `SKILL.md` (中文分析) + `SKILL_EN.md` (英文) | YouTube/TikTok/Instagram/非洲/东南亚英语区 |
| **中文创作者** | `SKILL.md` (中文) | 抖音/B站/小红书/快手/公众号/视频号 |

### 预设平台与大V清单

#### 高优先级平台（必须完整输出）

| 序号 | 平台 | 必调研大V/类型 | 搜索关键词模板 | 语言版本 |
|------|------|---------------|--------------|---------|
| 1 | YouTube | Ali Abdaal(知识), Emma Chamberlain(Vlog), MKBHD(教程) | "Ali Abdaal success strategy", "Emma Chamberlain vlog analysis", "MKBHD tech review methodology" | EN |
| 2 | TikTok | Zach King(剧情/特效), LaurDIY(生活), Khaby Lame(情绪/吐槽) | "Zach King magic editing", "LaurDIY content strategy", "Khaby Lame silent comedy formula" | EN |
| 3 | 抖音 | 李永乐老师(知识), papi酱(短剧), 特别乌啦啦(本地生活) | "李永乐老师 科普 爆款", "papi酱 内容创作 方法论", "特别乌啦啦 本地生活 运营" | 中文 |
| 4 | Bilibili | 硬核的半佛仙人(深度), 影视飓风(创意), 罗翔说刑法(学习) | "半佛仙人 内容分析", "影视飓风 制作流程", "罗翔说刑法 普法 结构" | 中文 |
| 5 | 小红书 | 程十安(美妆), Alex大叔(生活方式), 一颗KK(家居) | "程十安 美妆 内容公式", "Alex大叔 生活方式", "一颗KK 家居 运营" | 中文 |
| 6 | 快手 | 手工耿(三农/创意), 搬砖小伟(真实记录), 辛巴系(直播带货) | "手工耿 发明 内容特点", "搬砖小伟 真实记录", "辛巴 直播带货 方法论" | 中文 |
| 7 | Instagram Reels | davidsuh(视觉艺术), wisdm(穿搭), 旅拍动力类 | "davidsuh instagram reels", "wisdm fashion reels", "travel reels formula" | EN |
| 8 | 微信公众号 | 新世相(情感), 辉哥奇谭(职场), caoz的梦呓(行业) | "新世相 公众号 爆款", "辉哥奇谭 内容策略", "caoz的梦呓 行业分析" | 中文 |

#### 新兴市场及区域特色平台（适度搜索）

| 序号 | 平台 | 搜索方向 | 搜索关键词 | 语言版本 |
|------|------|---------|-----------|---------|
| 9 | 印度-Moj | Faisal Shaikh等 | "Moj app popular creators India" | HI + EN |
| 10 | 印度-Josh | Triggered Insaan等 | "Josh app content creators India" | HI + EN |
| 11 | 印度-Roposo | 直播电商时尚类 | "Roposo live commerce fashion" | HI + EN |
| 12 | 东南亚-LINE | Think Talk等 | "LINE official channels Thailand" | EN |
| 13 | 非洲-LekeeLekee | 本地音乐/搞笑 | "LekeeLekee Africa short comedy" | EN |
| 14 | 音频-荔枝/喜马拉雅 | 叶文/采采等 | "荔枝FM 喜马拉雅 头部主播" | 中文 |
| 15 | 微信视频号 | 夜听等 | "微信视频号 头部账号 夜听" | 中文 |

## Phase 2: 单个大V深度调研

### Step 2.1: 情报收集（强制3轮搜索）

- **轮1**: 通用信息 → `{creator_name} 粉丝量 内容特点 成功原因 变现模式`
- **轮2**: 深度内容 → `{creator_name} 爆款视频 叙事结构 人设分析 制作方法`
- **轮3**: 平台特性 → `{platform} 算法机制 流量逻辑 {creator_name} 运营策略`

**多语言搜索策略**：
- 印度创作者：英文搜索 + 印地语搜索（如 `{creator_name} Moj India Hindi content strategy`）
- 欧美创作者：英文搜索
- 中文创作者：中文搜索

### Step 2.2: 内容DNA解析

提取并结构化以下信息：
- **基础档案**: 真实名/团队/MCN、粉丝量、总内容数、入局时间、关键转折点
- **平台生态**: 算法特点、用户画像、内容红利期
- **成功密码**（至少6条）: 时机红利、人设壁垒、内容壁垒、团队壁垒、运营壁垒、变现壁垒
- **内容DNA公式**: 叙事结构公式（数学化）、视听风格卡、人设角色卡、情绪曲线图、金句/梗库
- **竞品对比**: 同赛道TOP3对比

## Phase 3: 多语言SKILL文件生成

### 文件命名规范

```
{platform}/skill_{creator_english_name}/
├── SKILL.md          # 中文分析版（默认）
├── SKILL_EN.md       # 英文版（海外创作者必生成）
├── SKILL_HI.md       # 印地语版（印度创作者必生成）
└── references/       # 参考资料（可选）
```

### 语言版本内容规范

| 版本 | 分析语言 | 关键词/标签 | 调用指令 | 适用场景 |
|------|---------|------------|---------|---------|
| `SKILL.md` | 中文 | 中文关键词 + 英文原名保留 | `/invoke skill_{name} topic="..."` | 中文用户调研分析 |
| `SKILL_EN.md` | 英文 | 英文关键词 | `/invoke skill_{name}_en topic="..."` | 英文用户/创作者直接调用 |
| `SKILL_HI.md` | 印地语 | 印地语关键词 | `/invoke skill_{name}_hi topic="..."` | 印度本土创作者调用 |

### 英文版生成规则

1. **档案卡**: 英文输出，保留原始粉丝量数据
2. **平台生态**: 英文分析，算法关键词用英文行业术语
3. **成功密码**: 英文分析，方法论英文表述
4. **内容DNA**: 英文公式 + 英文风格卡 + 英文角色卡 + 英文金句
5. **SOP**: 英文流程 + 英文模板 + 英文QC检查点
6. **启动方案**: 英文三阶段 + 英文预算清单
7. **禁忌清单**: 英文分级禁忌
8. **AI调用指令**: `/invoke skill_{name}_en ...` 格式

### 印地语版生成规则（印度创作者专属）

1. **档案卡**: 印地语输出，保留英文原名和粉丝量数据
2. **平台生态**: 印地语分析，算法关键词保留英文 + 印地语解释
3. **成功密码**: 印地语分析，方法论印地语表述
4. **内容DNA**: 印地语公式 + 印地语风格卡 + 印地语角色卡
5. **SOP**: 印地语流程 + 印地语模板
6. **启动方案**: 印地语三阶段
7. **禁忌清单**: 印地语分级，保留印度特有规则
8. **AI调用指令**: `/invoke skill_{name}_hi ...` 格式（印地语参数）

## Phase 4: 质量自检

每个SKILL文件（含多语言版本）生成后强制执行以下检查：

- [ ] **数据具体性**: 包含粉丝量、时长、频率等具体数字
- [ ] **案例佐证**: 每个方法论有大V的具体视频/内容作为案例
- [ ] **公式可执行**: 叙事结构表达为可套用的公式
- [ ] **模板完整性**: 提供脚本格式、人设卡、分镜表等可复用模板
- [ ] **平台特异性**: 体现平台独特算法/用户习惯
- [ ] **禁忌平台化**: 禁忌清单包含平台特有规则
- [ ] **调用指令**: 提供可直接使用的 `/invoke` 指令
- [ ] **语言一致性**: 每个语言版本内部语言统一，不混杂
- [ ] **多语言对照**: 各语言版本内容结构一致，关键数据统一

不通过则重写。

## Phase 5: 汇总索引

全部完成后生成 `README.md`，包含：
- 全球创作者SKILL库总览
- **多语言版本索引表**（标注每个大V支持的语言版本）
- 每个SKILL的触发关键词（按语言分列）
- 使用指南

## 异常处理

**情报不足**：降级为平台内容形态分析+通用创作SKILL，标注 `[情报有限]`。

**算法信息缺失**：使用2024-2026年通用算法逻辑推导，标注 `[基于行业通用逻辑推导]`。

**输出目录冲突**：默认版本迭代生成 v2.0。

**敏感/争议内容**：客观记录但禁忌清单增加风险提示，只分析创作方法论。

## 输出目录结构

```
global_creator_skills/
├── README.md
├── youtube/
│   ├── skill_ali_abdaal/
│   │   ├── SKILL.md          # 中文分析版
│   │   └── SKILL_EN.md       # 英文版
│   └── ...
├── india_moj/
│   ├── skill_faisal_shaikh/
│   │   ├── SKILL.md          # 中文分析版
│   │   ├── SKILL_EN.md       # 英文版
│   │   └── SKILL_HI.md       # 印地语版
│   └── ...
└── ...
```

## 关键资源

- **平台清单**: 完整15平台矩阵见 `references/platforms.md`（算法详情、MAU、流量逻辑）
- **创作者索引**: 完整31创作者索引见 `references/creators.md`（粉丝量、人设、代表作、文件路径）
- **更新日志**: 版本历史见 `CHANGELOG.md`（v2.0→v2.1 变更记录、路线图）
- **项目说明**: GitHub风格项目介绍见 `README.md`（多语言项目概览）
- **进化系统**: 达尔文进化框架见 `references/evolution.md`（Genome/Gene/Fitness/Selection/Mutation/Speciation/Extinction）
- **适应度评分卡**: 5维度评分标准见 `references/fitness-scorecard.md`
- 搜索工具：使用 `web_search` 和 `browser_visit` 收集情报
- 多语言搜索：印度创作者需同时使用英文+印地语搜索
- 数据平台：MCNDATA、蝉妈妈、新榜、飞瓜数据
- 文件输出：使用 `write_file` 写入SKILL.md / SKILL_EN.md / SKILL_HI.md

## EvoSkill 达尔文进化系统（v2.2）

本引擎内置达尔文进化框架，使每个SKILL文件能持续迭代、优胜劣汰、自我进化。

### 核心概念

| 生物概念 | 引擎映射 | 说明 |
|---------|---------|------|
| **Genome（基因组）** | 8章节固定结构 | 档案卡→平台生态→成功密码→内容DNA→生产SOP→启动方案→禁忌清单→AI调用 |
| **Gene（基因）** | 可变章节内容 | 具体方法论、粉丝数据、金句库等随时间变化 |
| **Allele（等位基因）** | 多语言版本 | SKILL.md(中文) / SKILL_EN.md(英文) / SKILL_HI.md(印地语) |
| **Fitness（适应度）** | 0-100分综合评分 | 5维度加权：数据新鲜度25% + 用户实用度25% + 平台相关性20% + 内容准确度20% + 跨平台价值10% |
| **Selection（选择）** | 优先级排序 | 高分文件保留，低分文件进入变异队列 |
| **Mutation（变异）** | 内容刷新 | 当触发器激活时，用最新情报重写Gene层内容 |
| **Speciation（物种分化）** | 新平台SKILL创建 | 新平台出现时分化出全新物种 |
| **Extinction（灭绝）** | 归档协议 | 创作者停更/平台关闭时归档至 museum/ 目录 |

### 进化触发器

```
Temporal（时间）    : 每季度自动扫描
Metric（指标）      : 粉丝量变化 ±20%
Event（事件）       : 新产品/丑闻/算法更新
Platform（平台）    : 平台算法变更
Feedback（反馈）    : 用户反馈标记
Competition（竞争）  : 新挑战者崛起
Speciation（分化）  : 新平台出现
```

### 进化循环

```
OBSERVE（观察）  →  web_search + browser_visit 收集最新情报
  ↓
SCORE（评分）    →  运行 scripts/evolve.py --scan --fitness-report
  ↓
SELECT（选择）   →  按适应度排序，低分文件进入变异队列
  ↓
MUTATE（变异）   →  重写对应SKILL文件（仅Gene层，保留Genome结构）
  ↓
COMMIT（提交）   →  更新 Last Updated 日期，记录CHANGELOG
  ↓
  └→  LOOP（循环）
```

### 运行进化引擎

```bash
# 扫描全部SKILL并生成适应度报告
python3 scripts/evolve.py --scan skills_library/global_creator_skills/ --fitness-report reports/fitness_report.md --mutate-list reports/mutation_queue.json --budget 10
```

**报告解读**:
- 🌳 Thriving (85-100): 高适应度，优先保留
- 🌿 Healthy (70-84): 健康状态，常规监控
- 🍂 Stressed (55-69): 需要关注，列入待变异队列
- 🥀 Endangered (40-54): 濒危状态，尽快刷新
- 💀 Extinct (0-39): 已灭绝，归档处理

### 进化原则

1. **Genome层不可变**: 8章节结构永远固定，确保向后兼容
2. **Gene层自由变异**: 内容数据、方法论、案例可自由更新
3. **多语言同步**: 中文/英文/印地语版本应同步进化，保持结构一致
4. **变异有记录**: 每次进化必须在CHANGELOG.md中记录变更原因和范围
5. **保留历史**: 重大变异前备份旧版本至 `archive/` 目录

## 注意事项

1. SKILL.md 文件较长（通常300-600行），使用 append 模式分批写入
2. 海外大V保留英文原名，但分析内容用中文输出（SKILL.md）
3. **英文版 SKILL_EN.md** 需完全使用英文，面向英语用户
4. **印地语版 SKILL_HI.md** 需使用印地语（Hindi Devanagari script），面向印度本土创作者
5. 每个大V的8个章节必须完整，不得省略
6. 禁忌清单必须包含平台特有规则
7. AI调用指令中的参数需具体可填写，多语言版本需对应语言参数
