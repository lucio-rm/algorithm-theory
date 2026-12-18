#!/usr/bin/env python3
"""
Clean and standardize math formatting across all slides and documentation.
Replaces raw unrendered $...$ with proper <span class="math"> and clean HTML/Unicode entities.
"""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent

def clean_slides():
    slide_files = list((ROOT / "slides").glob("**/*.html"))
    
    latex_to_unicode = [
        (r'\implies', '⇒'),
        (r'\iff', '⇔'),
        (r'\le_P', '≤<sub>P</sub>'),
        (r'\le_p', '≤<sub>p</sub>'),
        (r'\ge_P', '≥<sub>P</sub>'),
        (r'\equiv_P', '≡<sub>P</sub>'),
        (r'\equiv_p', '≡<sub>p</sub>'),
        (r'\le', '≤'),
        (r'\ge', '≥'),
        (r'\ne', '≠'),
        (r'\neq', '≠'),
        (r'\in', '∈'),
        (r'\notin', '∉'),
        (r'\subseteq', '⊆'),
        (r'\subset', '⊂'),
        (r'\cup', '∪'),
        (r'\cap', '∩'),
        (r'\forall', '∀'),
        (r'\exists', '∃'),
        (r'\times', '×'),
        (r'\cdot', '·'),
        (r'\pm', '±'),
        (r'\approx', '≈'),
        (r'\sim', '∼'),
        (r'\neg', '¬'),
        (r'\land', '∧'),
        (r'\lor', '∨'),
        (r'\sum', '∑'),
        (r'\prod', '∏'),
        (r'\infty', '∞'),
        (r'\Phi', 'Φ'),
        (r'\phi', 'φ'),
        (r'\lambda', 'λ'),
        (r'\alpha', 'α'),
        (r'\beta', 'β'),
        (r'\gamma', 'γ'),
        (r'\delta', 'δ'),
        (r'\epsilon', 'ε'),
        (r'\theta', 'θ'),
        (r'\Theta', 'Θ'),
        (r'\Omega', 'Ω'),
        (r'\omega', 'ω'),
        (r'\sigma', 'σ'),
        (r'\mu', 'μ'),
        (r'\nu', 'ν'),
        (r'\rho', 'ρ'),
        (r'\tau', 'τ'),
        (r'\pi', 'π'),
        (r'\Delta', 'Δ'),
        (r'\mathbf{NPI}', '<b>NPI</b>'),
        (r'\mathbf{P}', '<b>P</b>'),
        (r'\mathbf{NP}', '<b>NP</b>'),
        (r'\mathbf{co-NP}', '<b>co-NP</b>'),
        (r'\mathbf{L}', '<b>L</b>'),
        (r'\mathbf{NL}', '<b>NL</b>'),
        (r'\mathbf{PSPACE}', '<b>PSPACE</b>'),
        (r'\mathbf{NPSPACE}', '<b>NPSPACE</b>'),
        (r'\mathbf{EXPTIME}', '<b>EXPTIME</b>'),
        (r'\text{poly}', 'poly'),
        (r'\text{True}', 'True'),
        (r'\text{False}', 'False'),
    ]

    for fpath in slide_files:
        content = fpath.read_text(encoding="utf-8")
        orig = content

        # Replace currency signs in specific examples with &dollar; to avoid parsing as math
        content = re.sub(r'(\(|\[|\s)\$(\d+)', r'\1&dollar;\2', content)

        # Regex replace $...$ with <span class="math">...</span>
        def repl_math(match):
            inner = match.group(1).strip()
            # If it's pure currency, keep &dollar;
            if re.match(r'^\d+(\.\d+)?$', inner):
                return f"&dollar;{inner}"
            
            # Apply replacements
            res = inner
            for pat, rep in latex_to_unicode:
                res = res.replace(pat, rep)
            
            # Subscripts and superscripts
            res = re.sub(r'_([A-Za-z0-9]+|\{[^}]+\})', lambda m: f"<sub>{m.group(1).strip('{}')}</sub>", res)
            res = re.sub(r'\^([A-Za-z0-9]+|\{[^}]+\})', lambda m: f"<sup>{m.group(1).strip('{}')}</sup>", res)
            return f'<span class="math">{res}</span>'

        content = re.sub(r'\$([^$\n]+)\$', repl_math, content)

        # Also replace remaining raw latex commands inside existing <span class="math"> tags
        def clean_span_math(match):
            inner = match.group(1)
            for pat, rep in latex_to_unicode:
                inner = inner.replace(pat, rep)
            inner = re.sub(r'_([A-Za-z0-9]+|\{[^}]+\})', lambda m: f"<sub>{m.group(1).strip('{}')}</sub>", inner)
            inner = re.sub(r'\^([A-Za-z0-9]+|\{[^}]+\})', lambda m: f"<sup>{m.group(1).strip('{}')}</sup>", inner)
            return f'<span class="math">{inner}</span>'

        content = re.sub(r'<span class="math">(.*?)</span>', clean_span_math, content, flags=re.DOTALL)

        if content != orig:
            fpath.write_text(content, encoding="utf-8")
            print(f"Cleaned math in: {fpath.relative_to(ROOT)}")

if __name__ == "__main__":
    clean_slides()
