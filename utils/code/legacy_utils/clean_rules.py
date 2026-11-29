#!/usr/bin/env python3
"""
PJM Multi-Manual Section Filter
Processes each PJM Manual independently and saves to separate output files.
"""

# Locate the repository from this file or the notebook working directory.
import sys as _workspace_sys
from pathlib import Path as _WorkspaceNativePath
_workspace_start = _WorkspaceNativePath(globals().get("__file__", ".")).resolve()
_workspace_candidates = (_workspace_start, *_workspace_start.parents,
                         _WorkspaceNativePath.cwd(), *_WorkspaceNativePath.cwd().parents)
_workspace_code = next(p for base in _workspace_candidates for p in (base, base / "code")
                       if (p / "rule_parsing").is_dir() and (p / "attribution").is_dir()
                       and (p / "utils" / "code" / "workspace_paths.py").is_file())
for _workspace_import_dir in (_workspace_start.parent, _workspace_code):
    if str(_workspace_import_dir) not in _workspace_sys.path:
        _workspace_sys.path.insert(0, str(_workspace_import_dir))
from utils.code import workspace_paths as _workspace


import re
import json
import time
import os
from openai import OpenAI
import httpx
# ============================================================
# Configuration - Modify according to your setup
# ============================================================
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY", "")
MODEL_NAME = "gpt-5.4"

# Input files: list of (input_file_path, manual_name, output_file_path)
INPUT_FILES = [
    (
        _workspace.resolve_path('code/data/rules/PJM/rule_pjm_raw/pjm_m10_sections.md'),
        "PJM Manual 10: Pre-Scheduling Operations",
        "rules/rule_pjm_clean/pjm_m10_clean.md",
    ),
    (
        _workspace.resolve_path('code/data/rules/PJM/rule_pjm_raw/pjm_m11_sections.md'),
        "PJM Manual 11: Energy & Ancillary Services Market Operations",
        "rules/rule_pjm_clean/pjm_m11_clean.md",
    ),
    (
        _workspace.resolve_path('code/data/rules/PJM/rule_pjm_raw/pjm_m12_sections.md'),
        "PJM Manual 12: Balancing Operations",
        "rules/rule_pjm_clean/pjm_m12_clean.md",
    ),
    (
        _workspace.resolve_path('code/data/rules/PJM/rule_pjm_raw/pjm_m15_sections.md'),
        "PJM Manual 15: Cost Development Guidelines",
        "rules/rule_pjm_clean/pjm_m15_clean.md",
    ),
]

BATCH_SIZE = 8
# ============================================================

RELEVANCE_CRITERIA = """
You are an expert in PJM electricity markets. Your task is to identify sections of PJM
operational manuals that are DIRECTLY relevant to helping a **generator (Market Seller)**
develop trading strategies in the **Day-Ahead Energy Market**, **Real-Time Energy Market**,
**Reserve Market (Synchronized, Non-Synchronized, Secondary)**, and
**Regulation Market**.

=== INCLUDE a section if it covers ANY of the following topics ===

[Energy Market – Offer & Bidding]
- Generator energy offer structure: incremental offer curves, start-up cost, no-load cost,
  offer price caps ($1,000/MWh, $2,000/MWh), composite energy offers for Fast-Start resources
- Day-Ahead Market participation rules: offer submission deadlines, must-offer requirements
  for capacity resources (RPM/FRR), self-scheduling vs. PJM-scheduled
- Real-Time Market rebidding rules: Generation Rebidding Period, intraday offer updates,
  parameters that can/cannot be changed for committed vs. uncommitted hours
- Hourly schedule adjustments: timing, eligible parameters, opt-in/out of intraday offers
- Offer verification and screening process (offers > $1,000/MWh)

[Pricing & Settlement]
- Locational Marginal Price (LMP) calculation: System Energy Price, Congestion Price,
  Loss Price; how generators set LMP
- Day-Ahead and Real-Time LMP formation; Fast-Start Integer Relaxation; Composite Energy Offer
- Shortage pricing, reserve penalty factors, Performance Assessment Intervals (PAI)
- Balancing Operating Reserve (BOR) credits and charges; Operating Reserve accounting
- Market suspension pricing rules

[Reserve Market]
- Reserve market eligibility, must-offer requirements, offer structure (SR, NSR, SecR)
- Reserve capability calculation for online/offline resources; offer MW and offer price rules
- Reserve market clearing, product substitution (SR->PR->30min), locational aspects
- Reserve demand curves, penalty factors, shortage pricing
- Event performance obligations, non-performance penalties (Synchronized Reserve shortfall
  charges, retroactive penalty MW)
- Reserve settlements; bilateral reserve transactions

[Regulation Market]
- Regulation market eligibility, qualification/disqualification/requalification rules
- Regulation offer structure: cost-based offer (capability + mileage), price-based offer,
  Final Offer determination; offer submission timing
- Regulation market clearing (ASO), Three Pivotal Supplier (TPS) test and offer capping
- Regulation Lost Opportunity Cost (LOC) calculation; shoulder intervals
- Regulation performance scoring (precision score, historic performance score, 40% threshold)
- Regulation settlements; mileage credits; bilateral regulation transactions

[Cost Development – for Cost-Based Offers]
- Heat rate, performance factor, fuel cost calculation methodology (Fuel Cost Policy)
- Start-up cost, no-load cost, incremental energy cost calculation for all unit types
  (steam, CC, CT, hydro, battery, wind, solar)
- Variable O&M (maintenance adder, operating costs), 10% adder rules
- Synchronized Reserve condensing costs; Regulation cost-based offer components
- Opportunity cost calculation (environmental/operational constraints)

[Outage Management – Impact on Market Participation]
- Outage reporting requirements (planned, maintenance, forced) and their impact on
  offer obligations and market participation
- Unit startup notification procedures
- eDART reportable MW definitions; how outage status affects must-offer compliance
- Relationship between outage status and Markets Gateway availability flags

[Dispatch Compliance & Real-Time Operations]
- Generator dispatch signal compliance obligations (follow RT SCED basepoints)
- Regulation signal compliance; reduced energy ramp rate when providing Regulation
- Reserve event response obligations; loading Synchronized/Non-Synchronized Reserves
- Primary frequency response evaluation and performance
- Deselection from reserve commitment; exception request process

=== EXCLUDE a section if it ONLY covers the following ===
- Pure administrative content: approval pages, revision history, table of contents
- PJM internal system descriptions with no actionable rules for generators
  (e.g., pure EMS/SCADA architecture, state estimator math, ACE calculation internals)
- Transmission facility control procedures (voltage control, thermal overloads) that
  do not directly affect generator offers or dispatch obligations
- Load-side-only rules (demand response registration, CBL calculation, PRD curves)
  UNLESS they also apply to generators or affect generator market clearing
- Black Start Service operational procedures (testing, non-performance) — EXCLUDE
  UNLESS the section covers Black Start cost recovery that affects cost-based offers
- Retired sections ("Section Retired")
- NERC BAL standard reporting procedures (purely compliance reporting, no market rules)
- Dynamic Transfer / Pseudo-Tie technical modeling details (EMS model builds, NAESB tagging)
  UNLESS they describe market participation rules for dynamically transferred generators
- Reserve sharing with NPCC — operational procedure, not market rules
"""

def parse_sections(content: str) -> list[dict]:
    """Parse Markdown and extract all sections/subsections."""
    sections = []
    pattern = re.compile(r'^(#{2,4})\s+(.+)$', re.MULTILINE)
    matches = list(pattern.finditer(content))

    for i, match in enumerate(matches):
        level = len(match.group(1))
        title = match.group(2).strip()
        start = match.start()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(content)
        section_content = content[start:end].strip()

        sections.append({
            "title": title,
            "level": level,
            "content": section_content,
        })

    return sections

def get_section_summary(section: dict, max_chars: int = 600) -> str:
    """Extract a plain-text summary for LLM evaluation."""
    content = section["content"]
    content = re.sub(r'```[\s\S]*?```', '', content)
    content = re.sub(r'`[^`]+`', '', content)
    content = re.sub(r'\n{3,}', '\n\n', content).strip()
    return content[:max_chars]

def check_relevance_batch(
    client: OpenAI,
    sections: list[dict],
    manual_name: str,
    batch_size: int = 8,
) -> list[dict]:
    """Evaluate relevance of sections in batches via LLM."""
    results = []

    for i in range(0, len(sections), batch_size):
        batch = sections[i: i + batch_size]
        print(f"  Evaluating sections {i+1}–{min(i+batch_size, len(sections))} "
              f"of {len(sections)}...")

        sections_text = ""
        for j, sec in enumerate(batch):
            summary = get_section_summary(sec)
            sections_text += (
                f"\n[{j}] Title: {sec['title']}\n"
                f"Content excerpt:\n{summary}\n"
                f"---"
            )

        prompt = f"""{RELEVANCE_CRITERIA}

=== CURRENT MANUAL ===
Manual: {manual_name}

=== SECTIONS TO EVALUATE ===
{sections_text}

=== INSTRUCTIONS ===
For each section above (indexed 0 to {len(batch)-1}), determine whether it is
RELEVANT to a generator's trading strategy based on the criteria above.

Return a JSON object with a single key "results" containing an array. Each element must have:
  - "index": integer (0-based index matching the section above)
  - "relevant": boolean
  - "reason": string (concise English reason, max 15 words)

Return ONLY valid JSON. No markdown, no explanation outside the JSON.

Example:
{{"results": [{{"index": 0, "relevant": true, "reason": "Covers energy offer structure and price caps"}}, ...]}}
"""

        try:
            response = client.chat.completions.create(
                model=MODEL_NAME,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.0,
                response_format={"type": "json_object"},
            )
            raw = response.choices[0].message.content
            parsed = json.loads(raw)

            if "results" in parsed and isinstance(parsed["results"], list):
                batch_results = parsed["results"]
            elif isinstance(parsed, list):
                batch_results = parsed
            else:
                batch_results = next(
                    (v for v in parsed.values() if isinstance(v, list)), []
                )

            for item in batch_results:
                idx = item.get("index", -1)
                if 0 <= idx < len(batch):
                    batch[idx]["relevant"] = bool(item.get("relevant", False))
                    batch[idx]["reason"] = item.get("reason", "")

            for sec in batch:
                if "relevant" not in sec:
                    sec["relevant"] = True
                    sec["reason"] = "Not evaluated – kept by default"

        except Exception as e:
            print(f"  ⚠️  Batch error: {e}")
            for sec in batch:
                sec.setdefault("relevant", True)
                sec.setdefault("reason", "Error – kept by default")

        results.extend(batch)
        time.sleep(0.3)

    return results

def print_report(sections: list[dict], manual_name: str):
    """Print relevance summary to console."""
    relevant = [s for s in sections if s.get("relevant")]
    excluded = [s for s in sections if not s.get("relevant")]

    print(f"\n{'='*65}")
    print(f"  {manual_name}")
    print(f"  Relevant: {len(relevant)} / {len(sections)} sections")
    print(f"{'='*65}")

    print(f"\n✅ INCLUDED ({len(relevant)}):")
    for s in relevant:
        indent = "  " * (s["level"] - 2)
        print(f"  {indent}[L{s['level']}] {s['title'][:55]:<55} | {s.get('reason', '')}")

    print(f"\n❌ EXCLUDED ({len(excluded)}):")
    for s in excluded:
        indent = "  " * (s["level"] - 2)
        print(f"  {indent}[L{s['level']}] {s['title'][:55]:<55} | {s.get('reason', '')}")

def build_single_output(manual_name: str, sections: list[dict]) -> str:
    """Build Markdown output for a single manual."""
    import datetime

    relevant = [s for s in sections if s.get("relevant")]
    excluded = [s for s in sections if not s.get("relevant")]

    lines = [
        f"# {manual_name}",
        f"## Generator Trading Strategy – Relevant Sections",
        "",
        f"> **Source manual**: {manual_name}",
        f"> **Purpose**: Sections directly relevant to a generator (Market Seller) developing",
        f"> trading strategies in the Day-Ahead Energy Market, Real-Time Energy Market,",
        f"> Reserve Market, and Regulation Market.",
        f"> **Extraction date**: {datetime.date.today().isoformat()}",
        f"> **Sections retained**: {len(relevant)} of {len(sections)} total",
        "",
        "---",
        "",
    ]

    # Table of contents
    lines.append("## Table of Contents\n")
    for s in relevant:
        indent = "  " * (s["level"] - 2)
        lines.append(f"{indent}- {s['title']}")
    lines.append("")

    # Excluded sections list (compact)
    lines.append("## Excluded Sections\n")
    lines.append("<details>")
    lines.append("<summary>Click to expand excluded sections</summary>\n")
    for s in excluded:
        indent = "  " * (s["level"] - 2)
        reason = s.get("reason", "")
        lines.append(f"{indent}- ~~{s['title']}~~ — *{reason}*")
    lines.append("")
    lines.append("</details>")
    lines.append("")
    lines.append("---")
    lines.append("")

    # Main content
    lines.append("## Content\n")
    for s in relevant:
        lines.append(s["content"])
        lines.append("")
        lines.append("---")
        lines.append("")

    return "\n".join(lines)

def process_single_file(
    client: OpenAI,
    input_path: str,
    manual_name: str,
    output_path: str,
) -> dict:
    """
    Full pipeline for one manual file:
    read -> parse -> evaluate -> save -> return stats
    """
    print(f"\n{'─'*65}")
    print(f"📖 Input  : {input_path}")
    print(f"   Manual : {manual_name}")
    print(f"   Output : {output_path}")

    with _workspace.open_file(input_path, encoding="utf-8") as f:
        content = f.read()

    input_size = len(content)
    print(f"   Size   : {input_size:,} characters")

    sections = parse_sections(content)
    print(f"   Parsed : {len(sections)} sections/subsections")

    print(f"   Evaluating with {MODEL_NAME}...")
    sections = check_relevance_batch(client, sections, manual_name, BATCH_SIZE)

    print_report(sections, manual_name)

    output_content = build_single_output(manual_name, sections)
    with _workspace.open_file(output_path, "w", encoding="utf-8") as f:
        f.write(output_content)

    relevant_count = sum(1 for s in sections if s.get("relevant"))
    output_size = len(output_content)
    reduction = (1 - output_size / input_size) * 100 if input_size else 0

    print(f"\n💾 Saved  : {output_path}")
    print(f"   Retained : {relevant_count}/{len(sections)} sections")
    print(f"   Output size : {output_size:,} chars  (reduced {reduction:.1f}%)")

    return {
        "manual_name": manual_name,
        "input_path": input_path,
        "output_path": output_path,
        "total_sections": len(sections),
        "relevant_sections": relevant_count,
        "input_size": input_size,
        "output_size": output_size,
        "reduction_pct": reduction,
    }

def print_final_summary(stats_list: list[dict]):
    """Print a final summary table across all processed files."""
    print(f"\n{'='*65}")
    print("  FINAL SUMMARY")
    print(f"{'='*65}")
    print(f"{'Manual':<45} {'Kept':>6} {'Total':>6} {'Reduction':>10}")
    print(f"{'─'*45} {'─'*6} {'─'*6} {'─'*10}")

    total_input = 0
    total_output = 0

    for s in stats_list:
        short_name = s["manual_name"].split(":")[0]   # e.g. "PJM Manual 10"
        print(
            f"{short_name:<45} "
            f"{s['relevant_sections']:>6} "
            f"{s['total_sections']:>6} "
            f"{s['reduction_pct']:>9.1f}%"
        )
        total_input += s["input_size"]
        total_output += s["output_size"]

    overall_reduction = (1 - total_output / total_input) * 100 if total_input else 0
    print(f"{'─'*45} {'─'*6} {'─'*6} {'─'*10}")
    print(f"{'TOTAL':<45} {'':>6} {'':>6} {overall_reduction:>9.1f}%")

    print(f"\n📁 Output files:")
    for s in stats_list:
        print(f"   {s['output_path']}")

def main():
    print("=" * 65)
    print("  PJM Generator Trading Strategy – Per-Manual Extractor")
    print("=" * 65)

    # Check all input files exist
    missing = [fp for fp, _, _ in INPUT_FILES if not _workspace.mapped_call(os.path.exists, [0], fp)]
    if missing:
        print(f"\n❌ Missing input files:")
        for f in missing:
            print(f"   {f}")
        return

    print(f"\n🤖 Model : {MODEL_NAME}")
    client = OpenAI(
        api_key=OPENAI_API_KEY, 
        http_client=httpx.Client(
            transport=httpx.HTTPTransport(proxy=os.environ.get("LLM_PROXY") or None),
            timeout=180.0,
        ),
        timeout=httpx.Timeout(180.0),
    )

    stats_list = []
    for input_path, manual_name, output_path in INPUT_FILES:
        stats = process_single_file(client, input_path, manual_name, output_path)
        stats_list.append(stats)

    print_final_summary(stats_list)
    print("\n✅ All done!")

if __name__ == "__main__":
    main()