# Fitness Scorecard (适应度评分卡)

> **Quantitative evaluation: How "fit" is each SKILL for survival?**

Each SKILL is scored on 5 dimensions (0-20 points each), totaling 0-100.

---

## Dimension 1: Data Freshness (数据新鲜度) — Weight: 25%

**Question**: How recently was the creator data verified?

| Score | Criteria | Example |
|-------|----------|---------|
| 20 | Data < 30 days old, real-time verified | "Updated 2026-04-27 with live Social Blade check" |
| 16 | Data 30-90 days old | "Followers as of March 2026" |
| 12 | Data 90-180 days old | "Followers as of Jan 2026" |
| 8 | Data 180-365 days old | "Followers as of 2025" |
| 4 | Data > 1 year old | "Followers as of 2024" |
| 0 | No timestamp, unverifiable | "Many followers" (no number) |

**Auto-Detection**: Check `last_updated` field in SKILL.md frontmatter.

---

## Dimension 2: User Utility (用户实用度) — Weight: 25%

**Question**: Can a user immediately act on this SKILL?

| Score | Criteria | Example |
|-------|----------|---------|
| 20 | Has /invoke command + templates + budget + SOP + QC | Complete actionable system |
| 16 | Has /invoke + most templates, missing budget | Minor gaps |
| 12 | Has /invoke but no templates | Semi-actionable |
| 8 | No /invoke, only descriptive | Reference only |
| 4 | Vague advice, no structure | Not actionable |
| 0 | Pure information dump | No methodology |

**Checklist**:
- [ ] `/invoke skill_{name} ...` command present?
- [ ] Script template provided?
- [ ] Budget list with actual numbers?
- [ ] SOP with time budgets?
- [ ] QC checkpoints defined?
- [ ] Equipment recommendations with prices?

---

## Dimension 3: Platform Relevance (平台相关度) — Weight: 20%

**Question**: Does the platform ecology chapter match CURRENT algorithm?

| Score | Criteria | Example |
|-------|----------|---------|
| 20 | Algorithm description matches 2026 platform state | Accurate metrics, current trends |
| 16 | Minor outdated details (e.g., old MAU figure) | Core logic still correct |
| 12 | One major algorithm change missed | Still mostly usable |
| 8 | Multiple outdated elements | Users may get limited reach |
| 4 | Platform fundamentally changed | Advice potentially harmful |
| 0 | Platform no longer exists | Completely irrelevant |

**Key checks**:
- MAU figure within ±20% of current?
- Core algorithm keywords still used by platform?
- Content sweet spot duration still accurate?
- Current trends reflect 2026 reality?

---

## Dimension 4: Content Accuracy (内容准确度) — Weight: 20%

**Question**: Are the facts (followers, income, team size) correct?

| Score | Criteria | Example |
|-------|----------|---------|
| 20 | All verifiable facts checked against 2+ sources | Cross-referenced |
| 16 | Most facts correct, minor discrepancies | 1-2 numbers slightly off |
| 12 | Some facts questionable | Unclear sources |
| 8 | Multiple inaccuracies | User reported issues |
| 4 | Major factual errors | Wrong follower counts |
| 0 | Fabricated or hallucinated data | No source basis |

**Verification sources**:
- Social Blade (YouTube/TikTok/Instagram)
- Platform public data pages
- Forbes/CNN/verified media
- Creator's own announcements

---

## Dimension 5: Cross-Platform Value (跨平台价值) — Weight: 10%

**Question**: Can methods from this SKILL transfer to other platforms/creators?

| Score | Criteria | Example |
|-------|----------|---------|
| 20 | High abstraction — "narrative formula" works anywhere | "Hook → Problem → Solution → CTA" |
| 16 | Mostly transferable with minor tweaks | "This works on TikTok and Reels with adaptation" |
| 12 | Platform-specific but genre-transferable | "YouTube tutorial structure → Bilibili tutorial" |
| 8 | Creator-specific only | "Only works if you're exactly like papi酱" |
| 4 | One-platform, one-creator locked | No transferable insights |
| 0 | Pure biography, no methodology | "She was born in 1990..." |

---

## Scoring Workflow

```
For each SKILL in the pool:
    1. Extract last_updated date → compute Data Freshness (0-20)
    2. Check actionability checklist → compute User Utility (0-20)
    3. Cross-check platform docs → compute Platform Relevance (0-20)
    4. Verify 3 random facts → compute Content Accuracy (0-20)
    5. Assess abstraction level → compute Cross-Platform Value (0-20)
    
    Fitness = (D1×0.25 + D2×0.25 + D3×0.20 + D4×0.20 + D5×0.10)
    
    Round to integer. Store in SKILL metadata:
    ```yaml
    ---
    fitness_score: 78
    fitness_date: 2026-04-27
    fitness_generation: 2.1
    ---
    ```
```

---

## Fitness Status Colors

| Score | Status | Emoji | Action Required |
|-------|--------|-------|----------------|
| 85-100 | Thriving | 🌳 | None — minor refresh |
| 70-84 | Healthy | 🌿 | Standard evolution |
| 55-69 | Stressed | 🍂 | Priority mutation |
| 40-54 | Endangered | 🥀 | Major mutation + user alert |
| 0-39 | Extinct | 💀 | Archive to museum/ |

---

## Batch Scoring Report Template

```markdown
# Generation 2.1 Fitness Report (2026-Q2)

## Overview
- Total SKILLs evaluated: 49
- Average fitness: 72.3
- Thriving: 18 (37%)
- Healthy: 22 (45%)
- Stressed: 7 (14%)
- Endangered: 2 (4%)
- Extinct: 0 (0%)

## Top 5 Thriving
| # | SKILL | Score | Why High |
|---|-------|-------|----------|
| 1 | skill_papi_jiang | 94 | Recently verified, highly actionable |
| 2 | skill_ali_abdaal_en | 91 | Cross-platform, strong methodology |
| ... | ... | ... | ... |

## Priority Mutations (Stressed + Endangered)
| # | SKILL | Score | Issue | Action |
|---|-------|-------|-------|--------|
| 1 | skill_faisal_shaikh | 52 | India data 6mo old | Full refresh |
| 2 | skill_caoz_mengyi | 48 | Creator inactive | Archive assessment |
```

---

## Evolution Decision Matrix

```
                    Fitness Score
                    Low ←————————→ High
              ┌─────────────────────────────┐
    High      │ PRIORITY MUTATE  │ MINOR REFRESH│
    Trigger   │ (e.g. algo       │ (update      │
    Count     │  change)         │  follower #)  │
              ├─────────────────────────────┤
    Low       │ ARCHIVE CHECK    │ STANDARD     │
    Trigger   │ (is creator      │ EVOLUTION    │
    Count     │  still active?)  │ (quarterly)  │
              └─────────────────────────────┘
```
