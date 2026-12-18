#!/usr/bin/env python3
"""
Fix structural link discrepancies in ledger.md and branch monographs.
"""

from pathlib import Path

ROOT = Path("/home/lucio_romero_m/Documents/materias_fiuba/3_año3_Cuatri1/tda_premium/Teoria-Algoritmica")

def main():
    # 1. Fix ledger.md
    ledger = ROOT / "research-ledger" / "ledger.md"
    content = ledger.read_text(encoding="utf-8")
    content = content.replace(
        "[`04-research-frontier/barriers/README.md`](../04-research-frontier/barriers/README.md)",
        "[`04-research-frontier/research-areas/complexity-barriers-and-circuit-lower-bounds.md`](../04-research-frontier/research-areas/complexity-barriers-and-circuit-lower-bounds.md)"
    )
    ledger.write_text(content, encoding="utf-8")
    print("Fixed ledger.md")

    # 2. Fix branch 15 README
    b15_readme = ROOT / "03-beyond-tda" / "branches" / "15-randomized-numerical-linear-algebra" / "README.md"
    if b15_readme.exists():
        t = b15_readme.read_text(encoding="utf-8")
        t = t.replace("[`randomized_nla.py`](randomized_nla.py)", "[`randomized_linear_algebra.py`](randomized_linear_algebra.py)")
        b15_readme.write_text(t, encoding="utf-8")
        print("Fixed b15 README.md")

    # 3. Fix branch 18 README
    b18_readme = ROOT / "03-beyond-tda" / "branches" / "18-computational-biology-and-genomics" / "README.md"
    if b18_readme.exists():
        t = b18_readme.read_text(encoding="utf-8")
        t = t.replace("[`computational_genomics.py`](computational_genomics.py)", "[`computational_biology.py`](computational_biology.py)")
        b18_readme.write_text(t, encoding="utf-8")
        print("Fixed b18 README.md")

    # 4. Fix branch monographs in 03-beyond-tda/branches/*.md
    branches_info = [
        ("15-randomized-numerical-linear-algebra.md", "15-randomized-numerical-linear-algebra", "03.15-randomized-numerical-linear-algebra.md"),
        ("16-database-theory-and-worst-case-optimal-joins.md", "16-database-theory-and-worst-case-optimal-joins", "03.16-database-theory-and-worst-case-optimal-joins.md"),
        ("17-algorithmic-robotics-and-motion-planning.md", "17-algorithmic-robotics-and-motion-planning", "03.17-algorithmic-robotics-and-motion-planning.md"),
        ("18-computational-biology-and-genomics.md", "18-computational-biology-and-genomics", "03.18-computational-biology-and-genomics.md"),
        ("19-operations-research-and-combinatorial-optimization.md", "19-operations-research-and-combinatorial-optimization", "03.19-operations-research-and-combinatorial-optimization.md")
    ]

    for md_name, folder_name, sol_name in branches_info:
        md_path = ROOT / "03-beyond-tda" / "branches" / md_name
        if not md_path.exists():
            continue
        t = md_path.read_text(encoding="utf-8")
        # Replace exercises links
        t = t.replace("exercises/problems.md", f"{folder_name}/exercises/problems.md")
        t = t.replace("exercises/hints.md", f"{folder_name}/exercises/hints.md")
        t = t.replace("exercises/solutions.md", f"{folder_name}/exercises/solutions.md")
        # Replace workspace link: from branches/ to workspace/ is ../../workspace/
        t = t.replace(
            f"../../../workspace/my-solutions/03-beyond-tda/{sol_name}",
            f"../../workspace/my-solutions/03-beyond-tda/{sol_name}"
        )
        md_path.write_text(t, encoding="utf-8")
        print(f"Fixed {md_name}")

if __name__ == "__main__":
    main()
