# EvoSkill Darwinian Evolution Framework

> **"SKILLs that evolve, survive. SKILLs that stagnate, die."**

This document defines the evolutionary biology-inspired framework that enables `skill-global-creator-research` to self-improve, self-select, and self-propagate across generations.

---

## Core Concepts (Borrowed from Darwin)

| Biological Concept | Skill-Engine Analog | Implementation |
|-------------------|--------------------|----------------|
| **Genome (基因组)** | The 8-chapter standard structure | Immutable template: Profile→Ecology→Success→DNA→SOP→Starter→Taboos→Invocation |
| **Gene (基因)** | Individual chapter / subsection | Each section can mutate independently |
| **Allele (等位基因)** | Different language versions | `SKILL.md` (zh) / `SKILL_EN.md` (en) / `SKILL_HI.md` (hi) |
| **Phenotype (表现型)** | Actual rendered output | The final handbook quality and user utility |
| **Fitness (适应度)** | Quality + Freshness + Utility score | 0-100 score computed by the Fitness Function |
| **Selection (选择)** | Which SKILLs get updated vs archived | Time/Event/Feedback/Competition triggers |
| **Mutation (变异)** | Data updates, new insights, algorithm changes | Content refresh without structural change |
| **Crossover (交叉)** | Methodology transfer across creators | "What works on TikTok might work on Reels" |
| **Speciation (物种形成)** | New platform/language SKILL divergence | When a new platform emerges |
| **Extinction (灭绝)** | SKILL archival | When creator declines or platform dies |
| **Generation (世代)** | Version cycle | v2.0 → v2.1 → v2.2 → v3.0 |

---

## The Evolution Cycle

```
┌─────────────────────────────────────────────────────────────────────┐
│                    EVOLUTION CYCLE (One Generation)                  │
│                                                                      │
│   ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐     │
│   │  OBSERVE  │───→│  SCORE   │───→│  SELECT  │───→│ MUTATE   │     │
│   │ (Monitor) │    │ (Fitness)│    │ (Filter) │    │ (Update) │     │
│   └──────────┘    └──────────┘    └──────────┘    └──────────┘     │
│         ↑                                           │               │
│         └───────────────────────────────────────────┘               │
│                    (Loop back to observe)                             │
└─────────────────────────────────────────────────────────────────────┘
```

### 1. OBSERVE (观察阶段)

**What to watch:**
- **Creator metrics change**: Follower delta ±20%, new viral hit, new monetization method
- **Platform algorithm update**: New traffic logic, new content format preference
- **Market emergence**: New platform launches, new region opens up
- **User feedback**: Reported inaccuracies, requested new creators
- **Competitive landscape**: New challenger rises in same niche

**Observation Triggers (触发器):**

| Trigger Type | Condition | Auto-Action |
|-------------|-----------|-------------|
| **Temporal (时间)** | Quarterly check | Re-evaluate all SKILL freshness scores |
| **Metric (数据)** | Follower change > ±20% | Flag for priority update |
| **Event (事件)** | Creator launches new product / hits scandal | Immediate mutation |
| **Platform (平台)** | Algorithm update announced | Re-evaluate platform ecology chapter |
| **Feedback (反馈)** | User reports data inaccuracy | Single SKILL priority mutation |
| **Competition (竞争)** | New creator overtakes in same niche | Comparative analysis update |
| **Speciation (分化)** | New platform launches in new region | Create new species (platform folder) |

### 2. SCORE (评分阶段)

**Fitness Function (适应度函数):**

```
Fitness(SKILL) = w₁×DataFreshness + w₂×UserUtility + w₃×PlatformRelevance + w₄×ContentAccuracy + w₅×CrossPlatformValue

Where:
  w₁ = 0.25 (Data Freshness — how recent is the data?)
  w₂ = 0.25 (User Utility — how actionable is the content?)
  w₃ = 0.20 (Platform Relevance — does it match current algorithm?)
  w₄ = 0.20 (Content Accuracy — are facts correct?)
  w₅ = 0.10 (Cross-Platform Value — can methods transfer?)
```

**Score Interpretation:**

| Score Range | Status | Action |
|------------|--------|--------|
| 85-100 | **Thriving (繁荣)** | Minor mutation only (data refresh) |
| 70-84 | **Healthy (健康)** | Standard evolution cycle |
| 55-69 | **Stressed (压力)** | Priority mutation (full chapter review) |
| 40-54 | **Endangered (濒危)** | Major mutation + alert user |
| 0-39 | **Extinct (灭绝)** | Archive to `museum/` + create successor |

See `references/fitness-scorecard.md` for detailed scoring rubric.

### 3. SELECT (选择阶段)

**Selection Rules:**

```python
# Pseudo-code for selection logic
def select_skills_for_evolution(skill_pool, generation_budget=10):
    """
    generation_budget: max number of SKILLs to mutate per cycle
    """
    # Priority 1: Extinction-risk SKILLs (score < 55)
    endangered = [s for s in skill_pool if s.fitness < 55]
    
    # Priority 2: Metric-triggered mutations (follower delta > 20%)
    metric_triggered = [s for s in skill_pool if s.follower_delta > 0.20]
    
    # Priority 3: Event-triggered (new product / scandal / algorithm change)
    event_triggered = [s for s in skill_pool if s.has_event_flag()]
    
    # Priority 4: User feedback flagged
    feedback_flagged = [s for s in skill_pool if s.user_feedback_count > 0]
    
    # Priority 5: Quarterly refresh for healthy SKILLs (round-robin)
    healthy_queue = [s for s in skill_pool if s.fitness >= 70]
    healthy_queue.sort(key=lambda s: s.last_evolved_date)
    
    selected = []
    selected.extend(endangered[:3])          # max 3 endangered
    selected.extend(metric_triggered[:3])      # max 3 metric-triggered
    selected.extend(event_triggered[:2])       # max 2 event-triggered
    selected.extend(feedback_flagged[:2])      # max 2 feedback-flagged
    remaining = generation_budget - len(selected)
    selected.extend(healthy_queue[:remaining]) # fill with oldest healthy
    
    return selected
```

### 4. MUTATE (变异阶段)

**Mutation Operators (变异算子):**

| Operator | Target | Scope | Example |
|----------|--------|-------|---------|
| **Point Mutation** | Single data point | 1 line | Update follower count from "5M" to "5.2M" |
| **Chapter Refresh** | One full chapter | 30-50 lines | Rewrite "Success Code" with new evidence |
| **Gene Swap** | Cross-platform method transfer | 1 section | Import TikTok "hook formula" into Reels SKILL |
| **Algorithm Adapt** | Platform ecology chapter | 20-30 lines | Update Douyin algorithm after platform announcement |
| **Speciation** | New platform/language folder | Full file | Create `brazil_kwai/` when Kwai expands to Brazil |
| **Hybridization** | Merge two creator methods | 1 section | Combine "papi酱 吐槽结构" + "Khaby 沉默结构" = new format |

**Mutation Constraints:**
- Genome (8-chapter structure) is **IMMUTABLE** — never change chapter order or names
- Gene (subsection) can mutate but must stay within chapter boundaries
- Allele (language) can add but never remove existing language versions
- Phenotype (output) must pass all 8 quality checks after mutation

---

## Speciation Engine (物种分化引擎)

When a new platform or region emerges, the engine creates a new "species":

```
New Platform Detected
       ↓
┌──────────────┐
│  Platform    │──→ Create `new_platform/` folder
│  Viability   │      Copy template from closest relative
│  Assessment  │      (e.g., TikTok → Lemon8, YouTube → Nebula)
└──────────────┘
       ↓
┌──────────────┐
│  Pioneer     │──→ Research top 3 creators on new platform
│  Research    │      Generate placeholder SKILLs
└──────────────┘
       ↓
┌──────────────┐
│  Graduation  │──→ After 3 generations of evolution
│  to Full     │      Move from `incubator/` to main tree
│  Species     │
└──────────────┘
```

**Speciation Rules:**
1. New platform must have >10M MAU or clear growth trajectory
2. Must identify at least 1 named creator with >100K followers
3. Initial SKILL is marked `[INCUBATING — 1st generation]`
4. After 3 data updates without major structural changes, graduate to full species

---

## Extinction Protocol (灭绝协议)

When a creator or platform declines below viability:

```
Fitness < 40 for 2 consecutive generations
              ↓
    ┌─────────────────┐
    │  EXTINCTION RISK  │
    │    ASSESSMENT     │
    └─────────────────┘
              ↓
    Is creator still active?    Is platform still active?
         ↓                           ↓
       YES → Keep, major mutation   YES → Keep, platform refresh
         ↓                           ↓
        NO → Archive                NO → Full species extinction
              ↓                           ↓
    Move to `museum/`              Move platform to `fossils/`
    Preserve for reference         Log in CHANGELOG as extinct
```

**Archive Format:**
```
museum/
└── 2026Q2_papi酱_declined/
    ├── SKILL.md          (final version)
    ├── extinction_log.md (why archived)
    └── successor.md      (who replaced this niche)
```

---

## Evolution Triggers Reference (进化触发器速查)

| Trigger | Detection Method | Auto-Flag | Priority |
|---------|-----------------|-----------|----------|
| Quarterly time | Calendar date | All SKILLs | P5 (batch) |
| Follower ±20% | Social Blade API delta | Single SKILL | P2 (high) |
| New viral video | Trending detection | Single SKILL | P2 (high) |
| Platform algo update | Official blog / news | Platform group | P1 (critical) |
| New platform launch | Tech news / app store | New species | P1 (critical) |
| User feedback | Manual report | Single SKILL | P2 (high) |
| Creator scandal | News detection | Single SKILL | P3 (medium) |
| Monetization change | Creator announcement | Single SKILL | P3 (medium) |

---

## Evolutionary Success Metrics

Track these across generations:

| Metric | Gen 2.0 | Gen 2.1 | Gen 2.2 | Target Gen 3.0 |
|--------|---------|---------|---------|---------------|
| Average Fitness Score | — | — | TBD | >80 |
| % Thriving SKILLs | — | — | TBD | >60% |
| % Extinct/Archived | — | — | TBD | <10% |
| New Species Added | 0 | 0 | TBD | 1-2/gen |
| User Reported Issues | — | — | TBD | <5/quarter |
| Avg Data Age (days) | — | — | TBD | <90 |

---

## Glossary

| Term | Definition |
|------|-----------|
| **Genome** | The immutable 8-chapter template that all SKILLs inherit |
| **Gene** | A mutable subsection within a chapter (e.g., "Content DNA Formula") |
| **Allele** | A language variant of the same SKILL (zh/en/hi) |
| **Fitness** | 0-100 score measuring how well a SKILL serves its purpose |
| **Generation** | One complete evolution cycle (observation→scoring→selection→mutation) |
| **Speciation** | Creation of a new platform/language branch in the SKILL tree |
| **Extinction** | Archival of a SKILL when its creator/platform becomes irrelevant |
| **Mutation** | Content update without structural change |
| **Crossover** | Methodology transfer between two different creator SKILLs |
| **Phenotype** | The actual user-facing quality of a rendered SKILL |

---

> **"The engine that researches creators must itself evolve like the creators it studies."**
