#!/usr/bin/env python3
"""
Comprehensive Math Sanitizer for theory-of-algorithms slides and documents.
Recursively converts LaTeX commands and corrupted tokens into standard, elegant Unicode/HTML typography.
Uses lookaheads (?![a-zA-Z]) to match commands followed by subscripts like \\max_ or \\sum_i.
"""

import re
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

CORRUPTED_REPLACEMENTS = [
    (r'≤ftarrow', '←'),
    (r'≤adsto', '⇝'),
    (r'∈fty', '∞'),
    (r'≤ft\(', '('),
    (r'≤ft\[', '['),
    (r'≤ft\\\{', '{'),
    (r'≤ft\|', '|'),
    (r'≤ft', ''),
]

def clean_latex(text: str) -> str:
    # 1. Repair corrupted tokens
    for pat, rep in CORRUPTED_REPLACEMENTS:
        text = re.sub(pat, rep, text)

    # 2. Section symbol
    text = re.sub(r'\\S\s*', '§ ', text)

    # 3. Environment blocks: \begin{cases} ... \end{cases}
    text = re.sub(r'\\begin\{cases\}', '<span class="cases">', text)
    text = re.sub(r'\\end\{cases\}', '</span>', text)
    text = re.sub(r'\\begin\{aligned\}|\\end\{aligned\}', '', text)
    text = re.sub(r'\\begin\{array\}\{[^{}]*\}|\\end\{array\}', '', text)
    text = re.sub(r'\\begin\{matrix\}|\\end\{matrix\}', '', text)
    text = re.sub(r'\\begin\{pmatrix\}|\\end\{pmatrix\}', '', text)
    text = re.sub(r'\\begin\{bmatrix\}|\\end\{bmatrix\}', '', text)

    # 4. Remove \left and \right
    text = re.sub(r'\\left\s*([(\[{|.])', r'\1', text)
    text = re.sub(r'\\right\s*([)\]}|.])', r'\1', text)
    text = re.sub(r'\\left(?![a-zA-Z])', '', text)
    text = re.sub(r'\\right(?![a-zA-Z])', '', text)

    # 5. Repeatedly unwrap text wrappers
    for _ in range(6):
        text = re.sub(r'\\(?:text|textbf|mathrm|operatorname|mathbf)\{([^{}]+)\}', r'\1', text)

    # 6. Fractions: repeatedly unwrap \frac{A}{B}
    for _ in range(6):
        text = re.sub(r'\\frac\{([^{}]+)\}\{([^{}]+)\}', r'(\1 / \2)', text)

    # Handle interleaved tags in exponents
    text = re.sub(r'<sup>\\binom\{([^}<]+)</sup>\{([^}<]+)\}', r'<sup>C(\1, \2)', text)
    text = re.sub(r'<sup>-\\frac\{([^}<]+)</sup>\{([^}<]+)\}', r'<sup>-(\1 / \2)', text)
    text = re.sub(r'<sup>-\\frac\{([^}<]+)</sup>\{([^}<]+)<sup>([^}<]+)</sup>\}', r'<sup>-(\1 / \2<sup>\3</sup>)', text)

    # Fractions with possible 1-level nested braces
    frac_arg = r'(?:[^{}]*\{[^{}]*\}[^{}]*|[^{}]+)'
    for _ in range(6):
        text = re.sub(r'\\frac\{(' + frac_arg + r')\}\{(' + frac_arg + r')\}', r'(\1 / \2)', text)
        text = re.sub(r'\\frac\s*\{(' + frac_arg + r')\}\s*\{(' + frac_arg + r')\}', r'(\1 / \2)', text)
    for _ in range(4):
        text = re.sub(r'\\sqrt\{([^{}]+)\}', r'√(\1)', text)
        text = re.sub(r'\\sqrt\s*([a-zA-Z0-9])', r'√\1', text)

    # 9. Stackrel, underbrace, vector, and interleaved tags
    for _ in range(5):
        text = re.sub(r'\\stackrel\{([^}]+)\}\{([^}]+)\}', r'\2 (\1)', text)
        text = re.sub(r'\\underbrace\{([^}]+)\}(?:_\{[^}]+\}|<sub>[^<]+</sub>)?', r'\1', text)
        text = re.sub(r'\\(?:tilde|hat|bar|vec|overline)\{([^}<]+)(?:</sub>)?\}?', r'\1', text)
        text = re.sub(r'\\mathcal\{([^}<]+)(?:</sub>)?\}?', r'\1', text)
        text = re.sub(r'\\mathbb\{([^}<]+)(?:</sub>)?\}?', r'\1', text)
        text = re.sub(r'\\binom\{([^}<]+)(?:</sup>)?\}\{([^}<]+)\}', r'C(\1, \2)', text)
        text = re.sub(r'\\frac\{([^}<]+)(?:</sup>)?\}\{([^}<]+)\}', r'(\1 / \2)', text)

    # Clean double backslashes in math blocks
    text = re.sub(r'\\\\\s*', ' ; ', text)

    # 10. Blackboard bold / Mathcal
    bb_map = [
        (r'\\mathbb\{R\}', 'ℝ'),
        (r'\\mathbb\{Z\}', 'ℤ'),
        (r'\\mathbb\{N\}', 'ℕ'),
        (r'\\mathbb\{Q\}', 'ℚ'),
        (r'\\mathbb\{C\}', 'ℂ'),
        (r'\\mathbb\{E\}', 'E'),
        (r'\\mathbb\{P\}', 'ℙ'),
        (r'\\mathcal\{O\}', 'O'),
        (r'\\mathcal\{P\}', 'P'),
        (r'\\mathcal\{NP\}', 'NP'),
        (r'\\mathcal\{S\}', 'S'),
        (r'\\mathcal\{F\}', 'F'),
        (r'\\mathcal\{L\}', 'L'),
        (r'\\mathcal\{T\}', 'T'),
        (r'\\mathcal\{M\}', 'M'),
        (r'\\mathcal\{B\}', 'B'),
        (r'\\mathcal\{A\}', 'A'),
        (r'\\mathcal\{C\}', 'C'),
        (r'\\mathcal\{G\}', 'G'),
        (r'\\mathcal\{H\}', 'H'),
        (r'\\mathcal\{V\}', 'V'),
        (r'\\mathcal\{E\}', 'E'),
        (r'\\mathcal\{X\}', 'X'),
        (r'\\mathcal\{Y\}', 'Y'),
        (r'\\mathcal\{([A-Za-z0-9]+)\}', r'\1'),
        (r'\\mathbf\{([A-Za-z0-9]+)\}', r'\1'),
    ]
    for pat, rep in bb_map:
        text = re.sub(pat, rep, text)

    # 11. Spacing
    text = re.sub(r'\\[,;:!]|\s*\\quad\s*|\s*\\qquad\s*', ' ', text)

    # 12. Extrema & Limits: use (?![a-zA-Z]) to match even when followed by _
    extrema = [
        (r'\\limsup(?![a-zA-Z])', 'lim sup'),
        (r'\\liminf(?![a-zA-Z])', 'lim inf'),
        (r'\\lim(?![a-zA-Z])', 'lim'),
        (r'\\arg\s*\\min(?![a-zA-Z])|\\argmin(?![a-zA-Z])', 'arg min'),
        (r'\\arg\s*\\max(?![a-zA-Z])|\\argmax(?![a-zA-Z])', 'arg max'),
        (r'\\max(?![a-zA-Z])', 'max'),
        (r'\\min(?![a-zA-Z])', 'min'),
        (r'\\sup(?![a-zA-Z])', 'sup'),
        (r'\\inf(?![a-zA-Z])', 'inf'),
    ]
    for pat, rep in extrema:
        text = re.sub(pat, rep, text)

    # 13. Functions
    funcs = [
        (r'\\log(?![a-zA-Z])', 'log'),
        (r'\\ln(?![a-zA-Z])', 'ln'),
        (r'\\exp(?![a-zA-Z])', 'exp'),
        (r'\\sin(?![a-zA-Z])', 'sin'),
        (r'\\cos(?![a-zA-Z])', 'cos'),
        (r'\\arccos(?![a-zA-Z])', 'arccos'),
        (r'\\det(?![a-zA-Z])', 'det'),
        (r'\\ker(?![a-zA-Z])', 'ker'),
        (r'\\deg(?![a-zA-Z])', 'deg'),
        (r'\\Pr(?![a-zA-Z])', 'Pr'),
    ]
    for pat, rep in funcs:
        text = re.sub(pat, rep, text)

    # 14. Greek Uppercase
    g_upper = [
        (r'\\Theta(?![a-zA-Z])', 'Θ'),
        (r'\\Omega(?![a-zA-Z])', 'Ω'),
        (r'\\Sigma(?![a-zA-Z])', 'Σ'),
        (r'\\Phi(?![a-zA-Z])', 'Φ'),
        (r'\\Delta(?![a-zA-Z])', 'Δ'),
        (r'\\Lambda(?![a-zA-Z])', 'Λ'),
        (r'\\Pi(?![a-zA-Z])', 'Π'),
    ]
    for pat, rep in g_upper:
        text = re.sub(pat, rep, text)

    # 15. Greek Lowercase
    g_lower = [
        (r'\\alpha(?![a-zA-Z])', 'α'),
        (r'\\beta(?![a-zA-Z])', 'β'),
        (r'\\gamma(?![a-zA-Z])', 'γ'),
        (r'\\delta(?![a-zA-Z])', 'δ'),
        (r'\\epsilon(?![a-zA-Z])|\\varepsilon(?![a-zA-Z])', 'ε'),
        (r'\\theta(?![a-zA-Z])|\\vartheta(?![a-zA-Z])', 'θ'),
        (r'\\lambda(?![a-zA-Z])', 'λ'),
        (r'\\mu(?![a-zA-Z])', 'μ'),
        (r'\\pi(?![a-zA-Z])', 'π'),
        (r'\\rho(?![a-zA-Z])', 'ρ'),
        (r'\\sigma(?![a-zA-Z])', 'σ'),
        (r'\\tau(?![a-zA-Z])', 'τ'),
        (r'\\phi(?![a-zA-Z])|\\varphi(?![a-zA-Z])', 'φ'),
        (r'\\omega(?![a-zA-Z])', 'ω'),
        (r'\\psi(?![a-zA-Z])', 'ψ'),
        (r'\\eta(?![a-zA-Z])', 'η'),
        (r'\\ell(?![a-zA-Z])', 'ℓ'),
        (r'\\zeta(?![a-zA-Z])', 'ζ'),
        (r'\\nu(?![a-zA-Z])', 'ν'),
        (r'\\xi(?![a-zA-Z])', 'ξ'),
    ]
    for pat, rep in g_lower:
        text = re.sub(pat, rep, text)

    # 16. Operators and Relations
    ops = [
        (r'\\le_p(?![a-zA-Z])|\\le_P(?![a-zA-Z])|\\le_\{p\}|\\le_\{P\}', '≤_P'),
        (r'\\equiv_p(?![a-zA-Z])|\\equiv_P(?![a-zA-Z])', '≡_P'),
        (r'\\le(?![a-zA-Z])|\\leq(?![a-zA-Z])', '≤'),
        (r'\\ge(?![a-zA-Z])|\\geq(?![a-zA-Z])', '≥'),
        (r'\\ne(?![a-zA-Z])|\\neq(?![a-zA-Z])', '≠'),
        (r'\\approx(?![a-zA-Z])', '≈'),
        (r'\\equiv(?![a-zA-Z])', '≡'),
        (r'\\sim(?![a-zA-Z])', '∼'),
        (r'\\ll(?![a-zA-Z])', '≪'),
        (r'\\gg(?![a-zA-Z])', '≫'),
        (r'\\in(?![a-zA-Z])', '∈'),
        (r'\\notin(?![a-zA-Z])', '∉'),
        (r'\\subseteq(?![a-zA-Z])', '⊆'),
        (r'\\subset(?![a-zA-Z])', '⊂'),
        (r'\\supseteq(?![a-zA-Z])', '⊇'),
        (r'\\cap(?![a-zA-Z])', '∩'),
        (r'\\cup(?![a-zA-Z])', '∪'),
        (r'\\bigcup(?![a-zA-Z])', '⋃'),
        (r'\\bigwedge(?![a-zA-Z])', '⋀'),
        (r'\\setminus(?![a-zA-Z])', ' ∖ '),
        (r'\\emptyset(?![a-zA-Z])', '∅'),
        (r'\\forall(?![a-zA-Z])', '∀'),
        (r'\\exists(?![a-zA-Z])', '∃'),
        (r'\\to(?![a-zA-Z])|\\rightarrow(?![a-zA-Z])|\\longrightarrow(?![a-zA-Z])', '→'),
        (r'\\leftarrow(?![a-zA-Z])|\\gets(?![a-zA-Z])', '←'),
        (r'\\leftrightarrow(?![a-zA-Z])', '↔'),
        (r'\\implies(?![a-zA-Z])|\\Rightarrow(?![a-zA-Z])', '⇒'),
        (r'\\impliedby(?![a-zA-Z])|\\Leftarrow(?![a-zA-Z])', '⇐'),
        (r'\\iff(?![a-zA-Z])|\\Leftrightarrow(?![a-zA-Z])', '⇔'),
        (r'\\leadsto(?![a-zA-Z])', '⇝'),
        (r'\\cdot(?![a-zA-Z])', '·'),
        (r'\\times(?![a-zA-Z])', '×'),
        (r'\\pm(?![a-zA-Z])', '±'),
        (r'\\infty(?![a-zA-Z])', '∞'),
        (r'\\sum(?![a-zA-Z])', '∑'),
        (r'\\prod(?![a-zA-Z])', '∏'),
        (r'\\int(?![a-zA-Z])', '∫'),
        (r'\\partial(?![a-zA-Z])', '∂'),
        (r'\\nabla(?![a-zA-Z])', '∇'),
        (r'\\dagger(?![a-zA-Z])', '†'),
        (r'\\top(?![a-zA-Z])', 'ᵀ'),
        (r'\\parallel(?![a-zA-Z])', '∥'),
        (r'\\mid(?![a-zA-Z])', '|'),
        (r'\\neg(?![a-zA-Z])', '¬'),
        (r'\\star(?![a-zA-Z])', '⋆'),
        (r'\\blacksquare(?![a-zA-Z])', '∎'),
        (r'\\lceil(?![a-zA-Z])', '⌈'),
        (r'\\rceil(?![a-zA-Z])', '⌉'),
        (r'\\lfloor(?![a-zA-Z])', '⌊'),
        (r'\\rfloor(?![a-zA-Z])', '⌋'),
        (r'\\langle(?![a-zA-Z])', '⟨'),
        (r'\\rangle(?![a-zA-Z])', '⟩'),
        (r'\\dots(?![a-zA-Z])|\\cdots(?![a-zA-Z])', '…'),
        (r'\\big(?![a-zA-Z])|\\Big(?![a-zA-Z])', ''),
        (r'\\triangleq(?![a-zA-Z])', '≜'),
    ]
    for pat, rep in ops:
        text = re.sub(pat, rep, text)

    text = re.sub(r'\\\{', '{', text)
    text = re.sub(r'\\\}', '}', text)

    return text

def sanitize_file(file_path: pathlib.Path) -> int:
    orig = file_path.read_text(encoding="utf-8")
    cleaned = clean_latex(orig)
    if cleaned != orig:
        file_path.write_text(cleaned, encoding="utf-8")
        return 1
    return 0

def main():
    slides_dir = ROOT / "slides"
    modified = 0
    total = 0
    for p in slides_dir.rglob("*.html"):
        total += 1
        modified += sanitize_file(p)
    print(f"Sanitized {modified} out of {total} slide files.")

if __name__ == "__main__":
    main()
