#!/usr/bin/env python3
"""
evolve.py — EvoSkill Darwinian Evolution Engine

Scans all SKILL.md files, computes fitness scores, identifies candidates
for mutation, and generates an evolution report.

Usage:
    python scripts/evolve.py --scan /path/to/skills_library/
    python scripts/evolve.py --fitness-report /path/to/skills_library/
    python scripts/evolve.py --mutate-list /path/to/skills_library/ --budget 10
"""

import os
import re
import json
import argparse
from datetime import datetime, timedelta
from collections import defaultdict

# === CONFIGURATION ===
WEIGHTS = {
    "data_freshness": 0.25,
    "user_utility": 0.25,
    "platform_relevance": 0.20,
    "content_accuracy": 0.20,
    "cross_platform_value": 0.10,
}

GENOME_CHECKLIST = [
    "Creator Profile", "Platform Ecology", "Success Code",
    "Content DNA", "Production SOP", "Starter Guide",
    "Taboo List", "AI Invocation"
]

UTILITY_CHECKLIST = [
    "/invoke", "/调用", "template", "模板", "budget", "预算", "SOP", "QC", "质检",
    "equipment", "设备", "timeline", "时间线", "禁忌", "taboo", "启动方案", "Starter Guide",
    "成功密码", "Content DNA", "AI Invocation", "AI调用"
]


def extract_frontmatter(filepath):
    """Parse YAML frontmatter from SKILL.md."""
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
    match = re.search(r"^---\s*\n(.*?)\n---", content, re.DOTALL)
    if match:
        fm = match.group(1)
        data = {}
        for line in fm.strip().split("\n"):
            if ":" in line:
                k, v = line.split(":", 1)
                data[k.strip()] = v.strip().strip('"').strip("'")
        return data
    return {}


def extract_last_updated(filepath):
    """Find the 'Last Updated' line in the footer, fallback to file mtime."""
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
    match = re.search(r"Last Updated.*?([0-9]{4}-[0-9]{2}-[0-9]{2})", content)
    if match:
        return datetime.strptime(match.group(1), "%Y-%m-%d")
    # fallback to frontmatter
    fm = extract_frontmatter(filepath)
    if "last_updated" in fm:
        return datetime.strptime(fm["last_updated"], "%Y-%m-%d")
    # fallback to file modification time
    mtime = os.path.getmtime(filepath)
    return datetime.fromtimestamp(mtime)


def score_data_freshness(filepath):
    """Dimension 1: How recent is the data? (0-20)"""
    last = extract_last_updated(filepath)
    if not last:
        return 0
    age_days = (datetime.now() - last).days
    if age_days < 30:
        return 20
    elif age_days < 90:
        return 16
    elif age_days < 180:
        return 12
    elif age_days < 365:
        return 8
    else:
        return 4


def score_user_utility(filepath):
    """Dimension 2: How actionable is the content? (0-20)"""
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
    checks = 0
    for keyword in UTILITY_CHECKLIST:
        if keyword.lower() in content.lower():
            checks += 1
    # 8 checks = full 20 points, linear scale
    return min(20, int(checks / 8 * 20))


def score_platform_relevance(filepath):
    """Dimension 3: Does platform ecology match current state? (0-20)"""
    # Simplified: check if MAU figure looks recent (contains 2025/2026)
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
    ecology = content.split("## 章节2:")[0] if "章节2" in content else content[:3000]
    score = 12  # baseline
    if "2025" in ecology or "2026" in ecology:
        score += 4
    if ("亿" in ecology or "B" in ecology or "M" in ecology) and "**" in ecology:
        score += 2  # has specific numbers
    if "算法" in ecology or "algorithm" in ecology.lower():
        score += 2
    return min(20, score)


def score_content_accuracy(filepath):
    """Dimension 4: Are facts verifiable? (0-20)"""
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
    score = 12  # baseline trust
    # Check for specific follower counts with numbers
    if re.search(r"[0-9]+\s*[万千万M]+", content):
        score += 4
    # Check for "情报来源" or sources
    if "来源" in content or "Sources" in content or "Intel" in content:
        score += 4
    return min(20, score)


def score_cross_platform_value(filepath):
    """Dimension 5: Can methods transfer? (0-20)"""
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
    score = 8  # baseline
    # Look for formula/structure that looks abstract
    if "公式" in content or "formula" in content.lower():
        score += 4
    if "可迁移" in content or "transferable" in content.lower():
        score += 4
    if "方法论" in content or "methodology" in content.lower():
        score += 4
    return min(20, score)


def compute_fitness(filepath):
    """Compute overall fitness score (0-100)."""
    d1 = score_data_freshness(filepath)
    d2 = score_user_utility(filepath)
    d3 = score_platform_relevance(filepath)
    d4 = score_content_accuracy(filepath)
    d5 = score_cross_platform_value(filepath)

    fitness = (
        d1 * WEIGHTS["data_freshness"] +
        d2 * WEIGHTS["user_utility"] +
        d3 * WEIGHTS["platform_relevance"] +
        d4 * WEIGHTS["content_accuracy"] +
        d5 * WEIGHTS["cross_platform_value"]
    ) * 5  # scale to 0-100
    return round(fitness), {
        "data_freshness": d1,
        "user_utility": d2,
        "platform_relevance": d3,
        "content_accuracy": d4,
        "cross_platform_value": d5,
    }


def get_status(fitness):
    """Return status label and emoji."""
    if fitness >= 85:
        return "Thriving", "🌳"
    elif fitness >= 70:
        return "Healthy", "🌿"
    elif fitness >= 55:
        return "Stressed", "🍂"
    elif fitness >= 40:
        return "Endangered", "🥀"
    else:
        return "Extinct", "💀"


def scan_skills(base_dir):
    """Recursively find all SKILL*.md files."""
    skills = []
    for root, dirs, files in os.walk(base_dir):
        for f in files:
            if f.startswith("SKILL") and f.endswith(".md"):
                path = os.path.join(root, f)
                rel = os.path.relpath(path, base_dir)
                skills.append({"path": path, "rel": rel, "lang": f.replace("SKILL", "").replace(".md", "").strip("_") or "zh"})
    return skills


def generate_fitness_report(skills, output_path):
    """Generate a markdown fitness report."""
    results = []
    for s in skills:
        score, breakdown = compute_fitness(s["path"])
        status, emoji = get_status(score)
        last_updated = extract_last_updated(s["path"])
        results.append({
            "rel": s["rel"],
            "lang": s["lang"],
            "fitness": score,
            "status": status,
            "emoji": emoji,
            "breakdown": breakdown,
            "last_updated": last_updated.strftime("%Y-%m-%d") if last_updated else "N/A",
        })

    results.sort(key=lambda x: x["fitness"], reverse=True)

    lines = [
        "# EvoSkill Fitness Report",
        f"",
        f"**Generation**: 2.1  ",
        f"**Date**: {datetime.now().strftime('%Y-%m-%d')}  ",
        f"**Total SKILLs Evaluated**: {len(results)}  ",
        f"",
        "## Summary",
        "",
    ]

    status_counts = defaultdict(int)
    for r in results:
        status_counts[r["status"]] += 1

    avg = sum(r["fitness"] for r in results) / len(results) if results else 0
    lines.append(f"| Metric | Value |")
    lines.append(f"|--------|-------|")
    lines.append(f"| Average Fitness | {avg:.1f} |")
    for status in ["Thriving", "Healthy", "Stressed", "Endangered", "Extinct"]:
        count = status_counts.get(status, 0)
        pct = count / len(results) * 100 if results else 0
        emoji = {"Thriving": "🌳", "Healthy": "🌿", "Stressed": "🍂", "Endangered": "🥀", "Extinct": "💀"}.get(status, "")
        lines.append(f"| {emoji} {status} | {count} ({pct:.0f}%) |")
    lines.append("")

    lines.append("## Priority Mutations")
    lines.append("")
    lines.append("| # | SKILL | Lang | Score | Status | Action |")
    lines.append("|---|-------|------|-------|--------|--------|")
    idx = 1
    for r in results:
        if r["status"] in ("Stressed", "Endangered", "Extinct"):
            action = {
                "Stressed": "Priority mutation (full refresh)",
                "Endangered": "Major mutation + archive assessment",
                "Extinct": "Archive to museum/",
            }[r["status"]]
            lines.append(f"| {idx} | {r['rel']} | {r['lang']} | {r['fitness']} | {r['emoji']} {r['status']} | {action} |")
            idx += 1
    if idx == 1:
        lines.append("| — | None | — | — | — | All healthy! |")
    lines.append("")

    lines.append("## Top 5 Thriving")
    lines.append("")
    lines.append("| # | SKILL | Lang | Score | Status |")
    lines.append("|---|-------|------|-------|--------|")
    for i, r in enumerate(results[:5], 1):
        lines.append(f"| {i} | {r['rel']} | {r['lang']} | {r['fitness']} | {r['emoji']} {r['status']} |")
    lines.append("")

    lines.append("## Full Breakdown")
    lines.append("")
    lines.append("| SKILL | Lang | Score | D1-Fresh | D2-Utility | D3-Platform | D4-Accuracy | D5-Cross | Status |")
    lines.append("|-------|------|-------|----------|------------|-------------|-------------|----------|--------|")
    for r in results:
        b = r["breakdown"]
        lines.append(
            f"| {r['rel']} | {r['lang']} | {r['fitness']} | {b['data_freshness']} | {b['user_utility']} | "
            f"{b['platform_relevance']} | {b['content_accuracy']} | {b['cross_platform_value']} | "
            f"{r['emoji']} {r['status']} |"
        )
    lines.append("")

    report = "\n".join(lines)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(report)
    print(f"✅ Fitness report written to {output_path}")
    return results


def generate_mutation_list(results, budget=10, output_path="mutation_queue.json"):
    """Generate the list of SKILLs to mutate this generation."""
    endangered = [r for r in results if r["status"] == "Endangered"]
    stressed = [r for r in results if r["status"] == "Stressed"]
    healthy = [r for r in results if r["status"] in ("Thriving", "Healthy")]
    # Also pick best Extinct files (newborn candidates)
    extinct_best = [r for r in results if r["status"] == "Extinct"]
    extinct_best.sort(key=lambda x: x["fitness"], reverse=True)

    selected = []
    selected.extend(healthy)
    selected.extend(stressed)
    selected.extend(endangered)
    remaining = budget - len(selected)
    if remaining > 0:
        # Dedupe by rel path
        seen = {s["rel"] for s in selected}
        for r in extinct_best:
            if r["rel"] not in seen and remaining > 0:
                selected.append(r)
                remaining -= 1

    selected = selected[:budget]

    queue = [{"rel": r["rel"], "lang": r["lang"], "fitness": r["fitness"], "status": r["status"], "reason": "auto-selected"} for r in selected]
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(queue, f, indent=2, ensure_ascii=False)
    print(f"✅ Mutation queue ({len(queue)} items) written to {output_path}")
    for item in queue:
        print(f"   → {item['rel']} ({item['lang']}) — {item['status']} — fitness {item['fitness']}")
    return queue


def main():
    parser = argparse.ArgumentParser(description="EvoSkill Darwinian Evolution Engine")
    parser.add_argument("--scan", help="Base directory of skills_library/")
    parser.add_argument("--fitness-report", help="Generate fitness report to this path")
    parser.add_argument("--mutate-list", help="Generate mutation queue JSON")
    parser.add_argument("--budget", type=int, default=10, help="Max mutations per generation")
    args = parser.parse_args()

    base = args.scan or "/mnt/agents/output/skills_library/global_creator_skills"
    print(f"🔬 EvoSkill Engine v2.1")
    print(f"📁 Scanning: {base}")

    skills = scan_skills(base)
    print(f"🔍 Found {len(skills)} SKILL files")

    if args.fitness_report:
        results = generate_fitness_report(skills, args.fitness_report)
        if args.mutate_list:
            generate_mutation_list(results, args.budget, args.mutate_list)


if __name__ == "__main__":
    main()
