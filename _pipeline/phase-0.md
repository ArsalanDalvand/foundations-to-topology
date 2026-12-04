<!--
  Phase 0 Contract — Notation, Standing Conventions, Source Policy & Glossary (_pipeline/phase-0.md)
  WARNING: Kept strictly inside _pipeline/; NEVER wikilink from published notes (LNK-001).
-->

## 1. Course Metadata & Two-Stage Bilingual Workflow

* **Course Title (EN):** Foundations to Metric Topology (Velleman -> Halmos -> Rudin)
* **Course Title (FA):** از منطق و برهان تا توپولوژی متری
* **Course Slug (`course_slug`):** `foundations-to-topology`
* **Primary Language Profile (Stage 1):** English-first (`lang: "en"` in note frontmatter; Stage 2 translates note bodies to Persian using the locked glossary in Section 4)
* **Source Profile:** `textbook`
* **Governing Theory (`theory_scope`):** `theory-foundations-to-topology`
* **Source Isolation Rule:** Every wikilink and `rel_*` edge must stay strictly inside `foundations-to-topology`. Zero links to external vaults or unwritten chapters.

---

## 2. Canonical Source-of-Truth Matrix & Strict Scientific Fidelity Protocol

Because mathematical claims will not be independently re-proved outside the texts, **every definition, theorem statement, truth table, worked scratch-work table, example, counterexample, and proof MUST be grounded verbatim in the primary sources below**:

| Block | Scope | Single Source of Truth (`sources` tag prefix) | Strictly Supplementary Only (Never Replaces Primary) |
| :--- | :--- | :--- | :--- |
| **Block 1 (`ch01`–`ch04`)** | Sentential/quantificational logic, proof strategies, induction (`Ch 1–3, 6.1–6.4`) | `velleman-3e`: Daniel J. Velleman, *How to Prove It* (3rd ed., 2019) | — |
| **Block 2 (`ch05`–`ch06`)** | Axiomatic naive sets, functions, Choice, countability (`§§1–10, 12–15, 22, 23`) | `halmos-nst`: Paul R. Halmos, *Naive Set Theory* (`halmos/qmd/` & `.tex`) | Velleman §5.5, Ch 8; MIT 18.100A PS1 (exercises/examples only) |
| **Block 3 (`ch07`)** | Real & Euclidean core (`1.1–1.21, 1.36–1.37`) | `rudin-pma-3e`: Walter Rudin, *Principles of Mathematical Analysis* (3rd ed., 1976) | Bergman errata/exercises, Francis Su L1–4, Lebl `ch-real-nums.tex`, MIT PS2–3 |
| **Block 4 (`ch08`)** | Basic Topology (`2.1–2.47` full) | `rudin-pma-3e`: Walter Rudin, *Principles of Mathematical Analysis* (3rd ed., 1976) | Abbott Ch 3, Pugh Ch 2, Olmsted Counterexamples, Bergman, Francis Su L8–14, Lebl `ch-metric.tex`, MIT PS4 |

### Fidelity Rules

1. Cite exact source sections and page numbers in every note's `sources` array (e.g., `velleman-3e#Sec1.5:p45-55`) and in theorem/proof headers.
2. Never invent theorem statements, alternative proof shortcuts not justified by the source, or exercise numbers from memory.
3. Preserve Velleman's exact Givens / Goal scratch-work structure alongside final formal proofs (`::::split` + `:::::proof` > `::::step` > `:::warrant`).
4. **No Unsolved Exercises Solved:** Do NOT solve any unsolved textbook exercises (`problem`/`solution`/`hint_ladder` for exercises without solutions in the textbook body). Author only definitions, properties, axioms, theorems, textbook proofs, worked examples with textbook solutions, pitfalls, counterexamples, visual labs, and chapter handouts.

---

## 3. Locked Conventions (`conv_*`) & Standing Assumptions

* `conv_nat: positive_only` — In this unified course, $\mathbb{N} = \{1, 2, 3, \dots\}$ (matching Rudin's positive integer set $J$). Whenever Velleman includes $0$ in $\mathbb{N}$ or Halmos defines $\omega = \{0, 1, 2, \dots\}$, explicitly denote the zero-included set as $\mathbb{N}_0 = \{0, 1, 2, \dots\}$ and note the source convention cleanly.
* `conv_compact: open_cover_only` — A set is compact iff every open cover admits a finite subcover (Rudin Def. 2.31).
* `conv_composition_order: right_to_left` — Composition $(g \circ f)(x) = g(f(x))$ (matching Halmos and Rudin).

---

## 4. Approved KaTeX Notation & Locked English ↔ Persian Glossary

| Concept | Approved KaTeX | English Term (Stage 1) | Locked Persian Term (Stage 2) | Forbidden / Ambiguous Form |
| :--- | :--- | :--- | :--- | :--- |
| Logical negation / conjunction / disjunction | `\neg`, `\land`, `\lor` | negation, conjunction, disjunction | نقیض، عطف، فصل | `~`, `&`, `\|` inside prose math |
| Conditional / Biconditional connectives | `P \to Q`, `P \leftrightarrow Q` | conditional, biconditional | شرطی، دوشرطی | `P \supset Q` |
| Logical equivalence / Meta-implication | `\equiv`, `\implies`, `\iff` | logically equivalent | هم‌ارز منطقی | confusing `\to` with `\implies` |
| Antecedent / Consequent | `P` (in `P \to Q`), `Q` | antecedent, consequent | مقدم، تالی | — |
| Converse / Contrapositive | `Q \to P`, `\neg Q \to \neg P` | converse, contrapositive | عکس، عکس نقیض | reversing converse & inverse |
| Subset / Proper subset | `A \subseteq B`, `A \subsetneq B` | subset, proper subset | زیرمجموعه، زیرمجموعهٔ اکید | bare `\subset` (ambiguous across sources) |
| Set difference / Complement / Power set | `A \setminus B`, `E^c`, `\mathcal{P}(A)` | set difference, complement, power set | تفاضل مجموعه‌ها، متمم، مجموعهٔ توانی | `A - B` |
| Proof rules & roles | `\therefore`, `\blacksquare` | givens, goal, scratch work, modus ponens, modus tollens | مفروض‌ها، هدف، چرک‌نویس استراتژی، قیاس استثنایی، رفع تالی | proof handwaving |
| Induction & Tromino lab | `\mathbb{N}`, `\mathbb{N}_0` | mathematical induction, L-shaped tile (tromino) | استقرای ریاضی، کاشی L-شکل (ترومینو) | ambiguous $\mathbb{N}$ without $0$ note |
| Metric topology (Rudin Ch 2) | `N_r(p)`, `E'`, `\overline{E}`, `E^\circ`, `\partial E` | neighborhood, limit point, closure, interior, boundary | همسایگی، نقطهٔ حدی، بستار، درون، مرز | mixing `B(p, r)` and `N_r(p)` silently |

---

## 5. UMKO v2.0 & Linter Guardrails

1. Filename stem must equal YAML `slug` (`NAM-002`); `title_fa` must not contain `[:/\\*?"<>\|#^[\]]`.
2. Zero `# H1` headings in note bodies (`HDG-001`); begin bodies directly with `:::abstract[...]` and `## 1. ...`.
3. Enclosing directive colons must strictly exceed inner directive colons (`DIR-004`): `::::split` > `:::pane`; `:::::proof` > `::::step` > `:::warrant`.
4. Single-quote every YAML scalar containing LaTeX backslashes (`'...'`).
5. Keep display equations at most 110 chars per line (or use `aligned`), keep prose paragraphs at most 90 words, and use ASCII digits inside math.
