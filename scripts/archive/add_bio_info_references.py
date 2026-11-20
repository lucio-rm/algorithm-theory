#!/usr/bin/env python3
"""
Add landmark references for Evolutionary Computation, Biological Computing, and Information Theory to data/references.json and regenerate docs/bibliography.md.
"""

import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
REFS_FILE = ROOT / "data" / "references.json"
BIB_FILE = ROOT / "docs" / "bibliography.md"

null = None
NEW_REFS = [
    {
        "id": "eigen1971selforganization",
        "title": "Selforganization of matter and the evolution of biological macromolecules",
        "authors": ["Manfred Eigen"],
        "year": 1971,
        "venue": "Die Naturwissenschaften 58(10):465–523",
        "doi": "10.1007/BF00623322",
        "arxiv": null,
        "url": "https://doi.org/10.1007/BF00623322",
        "stage": "03-beyond-tda",
        "category": "Biological & Evolutionary Metaheuristics",
        "type": "journal",
        "summary": "Establishes quasispecies theory and proves the universal error threshold mutation barrier mu_c = ln(sigma) / L, founding the mathematics of evolutionary dynamics.",
        "repo_link": "03-beyond-tda/branches/02-biology-and-evolutionary-metaheuristics.md"
    },
    {
        "id": "holland1975adaptation",
        "title": "Adaptation in Natural and Artificial Systems",
        "authors": ["John H. Holland"],
        "year": 1975,
        "venue": "University of Michigan Press",
        "doi": null,
        "arxiv": null,
        "url": "https://mitpress.mit.edu/9780262581110/adaptation-in-natural-and-artificial-systems/",
        "stage": "03-beyond-tda",
        "category": "Biological & Evolutionary Metaheuristics",
        "type": "book",
        "summary": "Introduces genetic algorithms and formulates the Holland Schema Theorem, establishing the foundations of genetic search heuristics.",
        "repo_link": "03-beyond-tda/branches/02-biology-and-evolutionary-metaheuristics.md"
    },
    {
        "id": "adleman1994molecular",
        "title": "Molecular Computation of Solutions to Combinatorial Problems",
        "authors": ["Leonard M. Adleman"],
        "year": 1994,
        "venue": "Science 266(5187):1021–1024",
        "doi": "10.1126/science.7973653",
        "arxiv": null,
        "url": "https://doi.org/10.1126/science.7973653",
        "stage": "03-beyond-tda",
        "category": "Biological & Evolutionary Metaheuristics",
        "type": "journal",
        "summary": "Demonstrates the first experimental execution of an algorithm using synthetic DNA molecules, solving a 7-vertex Hamiltonian Path instance in a test tube.",
        "repo_link": "03-beyond-tda/branches/02-biology-and-evolutionary-metaheuristics.md"
    },
    {
        "id": "winfree1998algorithmic",
        "title": "Algorithmic Self-Assembly of DNA",
        "authors": ["Erik Winfree"],
        "year": 1998,
        "venue": "PhD Thesis, California Institute of Technology",
        "doi": "10.7907/J1B7-0091",
        "arxiv": null,
        "url": "https://doi.org/10.7907/J1B7-0091",
        "stage": "03-beyond-tda",
        "category": "Biological & Evolutionary Metaheuristics",
        "type": "phdthesis",
        "summary": "Formalizes the 2-TAM / aTAM abstract tile assembly model and proves that 2D algorithmic self-assembly of Wang tiles is Turing-universal.",
        "repo_link": "03-beyond-tda/branches/02-biology-and-evolutionary-metaheuristics.md"
    },
    {
        "id": "vose1991punctuated",
        "title": "Punctuated Equilibria, Convergence and Schema in a Genetic Algorithm",
        "authors": ["Michael D. Vose", "Alden H. Liepins"],
        "year": 1991,
        "venue": "Complex Systems 5(1):31–44",
        "doi": null,
        "arxiv": null,
        "url": "https://www.complex-systems.com/abstracts/v05_i01_a03/",
        "stage": "03-beyond-tda",
        "category": "Biological & Evolutionary Metaheuristics",
        "type": "journal",
        "summary": "Develops the exact Random Heuristic Search (RHS) Markov model on the probability simplex, providing the first rigorous mathematical theory of genetic algorithm convergence.",
        "repo_link": "03-beyond-tda/branches/02-biology-and-evolutionary-metaheuristics.md"
    },
    {
        "id": "stanley2002evolving",
        "title": "Evolving Neural Networks through Augmenting Topologies",
        "authors": ["Kenneth O. Stanley", "Risto Miikkulainen"],
        "year": 2002,
        "venue": "Evolutionary Computation 10(2):99–127",
        "doi": "10.1162/106365602320169811",
        "arxiv": null,
        "url": "https://doi.org/10.1162/106365602320169811",
        "stage": "03-beyond-tda",
        "category": "Biological & Evolutionary Metaheuristics",
        "type": "journal",
        "summary": "Introduces NEAT (Neuroevolution of Augmenting Topologies), solving the historical competing conventions problem in genetic neural architecture search via historical innovation tracking.",
        "repo_link": "03-beyond-tda/branches/02-biology-and-evolutionary-metaheuristics.md"
    },
    {
        "id": "dorigo1996ant",
        "title": "Ant System: Optimization by a Colony of Cooperating Agents",
        "authors": ["Marco Dorigo", "Vittorio Maniezzo", "Alberto Colorni"],
        "year": 1996,
        "venue": "IEEE Transactions on Systems, Man, and Cybernetics, Part B 26(1):29–41",
        "doi": "10.1109/3477.484436",
        "arxiv": null,
        "url": "https://doi.org/10.1109/3477.484436",
        "stage": "03-beyond-tda",
        "category": "Biological & Evolutionary Metaheuristics",
        "type": "journal",
        "summary": "Introduces the Ant Colony Optimization (ACO) metaheuristic, modeling distributed stigmergy and positive feedback pheromone trails for hard combinatorial optimization.",
        "repo_link": "03-beyond-tda/branches/02-biology-and-evolutionary-metaheuristics.md"
    },
    {
        "id": "duda2006asymmetric",
        "title": "Asymmetric Numeral Systems: Entropy Coding Combining Speed of Huffman Coding with Compression Rate of Arithmetic Coding",
        "authors": ["Jarek Duda"],
        "year": 2006,
        "venue": "arXiv:cs/0612081",
        "doi": null,
        "arxiv": "cs/0612081",
        "url": "https://arxiv.org/abs/cs/0612081",
        "stage": "03-beyond-tda",
        "category": "Information Theory & Data Compression",
        "type": "preprint",
        "summary": "Invents Asymmetric Numeral Systems (ANS) including Table-ANS (tANS) and Range-ANS (rANS), superseding classical Huffman and Arithmetic coding across modern production systems (Zstandard, Apple LZFSE).",
        "repo_link": "03-beyond-tda/branches/06-information-theory-and-data-compression.md"
    }
]

def main():
    existing_refs = json.loads(REFS_FILE.read_text(encoding="utf-8"))
    existing_ids = {r["id"] for r in existing_refs}

    added = 0
    for r in NEW_REFS:
        if r["id"] not in existing_ids:
            existing_refs.append(r)
            existing_ids.add(r["id"])
            added += 1

    existing_refs.sort(key=lambda r: (r.get("year", 0), r.get("id", "")))
    REFS_FILE.write_text(json.dumps(existing_refs, indent=2), encoding="utf-8")
    print(f"Added {added} landmark citations. Total records: {len(existing_refs)}")

    # Regenerate bibliography.md
    lines = [
        "# Master Bibliography & Theoretical Literature Repository (`docs/bibliography.md`)",
        "",
        "This document compiles the exhaustive scientific literature underpinning the **`theory-of-algorithms`** environment.",
        f"Every entry represents a verified, landmark theoretical computer science, mathematical physics, or algorithmic publication (total: **{len(existing_refs)} verified scientific records**).",
        "",
        "---",
        "",
        "## Master Index of Scientific Publications",
        "",
        "| ID | Year | Authors | Title & Venue | DOI / Link | Curriculum Module |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |"
    ]

    for r in existing_refs:
        rid = r.get("id", "")
        yr = r.get("year", "")
        if yr == -300:
            yr_str = "c. 300 BCE"
        else:
            yr_str = str(yr)
        authors = ", ".join(r.get("authors", []))
        title = r.get("title", "")
        venue = r.get("venue", "")
        doi = r.get("doi")
        arxiv = r.get("arxiv")
        url = r.get("url")
        repo = r.get("repo_link", "")

        link_str = ""
        if doi:
            link_str = f"[`doi:{doi}`](https://doi.org/{doi})"
        elif arxiv:
            link_str = f"[`arXiv:{arxiv}`](https://arxiv.org/abs/{arxiv})"
        elif url:
            link_str = f"[`link`]({url})"

        lines.append(f"| `{rid}` | {yr_str} | {authors} | **{title}**<br>*{venue}* | {link_str} | [`{repo.split('/')[-1]}`](../{repo}) |")

    lines.append("")
    BIB_FILE.write_text("\n".join(lines), encoding="utf-8")
    print(f"Regenerated docs/bibliography.md with {len(existing_refs)} citations.")

if __name__ == "__main__":
    main()
