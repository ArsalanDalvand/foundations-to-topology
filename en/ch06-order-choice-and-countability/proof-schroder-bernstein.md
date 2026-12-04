---
uid: MK-SVDXKQ
kind: proof
subtype: rigorous
slug: proof-schroder-bernstein
status: canonical
schema_version: 2.0.0
lang: en
title_fa: برهان قضیهٔ شرودر-برنشتاین
title_en: Proof of the Schröder-Bernstein Theorem
aliases: []
slogan_fa: ساخت تناظر یک‌به‌یک با تفکیک زنجیرهای تبار
slogan_en: Constructing a bijection by partitioning ancestry chains
msc_primary: '03E10'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: procedural
dok: 4
verification_tier: L0_schema
proof_methods:
  - direct
sources:
  - halmos-nst#Sec22
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:45:01Z'
updated: '2026-12-03T21:45:01Z'
rel_proves:
  - theorem-schroder-bernstein
rel_requires:
  - theorem-schroder-bernstein
tags:
  - schroder-bernstein
  - bijection
  - ancestry-chains
  - constructive-proof
  - halmos
  - stage1-english
---

:::abstract[Proof Roadmap and Motivation]
* **Primary strategy:** Direct constructive partitioning via backward ancestry chains (Halmos §22).
* **Three-line roadmap:** Assume $X$ and $Y$ are disjoint and define parent/descendant chains under $f$ and $g$ $\leftarrow$ partition $X$ into $X_X, X_Y, X_\infty$ and $Y$ into $Y_X, Y_Y, Y_\infty$ by ancestry origin $\leftarrow$ match $X_X \leftrightarrow Y_X$ via $f$, $X_Y \leftrightarrow Y_Y$ via $g^{-1}$, and $X_\infty \leftrightarrow Y_\infty$ via $f$ (or $g^{-1}$).
* **Motivation:** Because $f$ may miss elements of $Y$ and $g$ may miss elements of $X$, tracing each point backward tells us which injection must be used to avoid collisions and cover every orphan.
:::

---

## 1. Givens–Goal Setup (Halmos §22)

::::split{ratio="50:50"}
:::pane[Givens]
* $X$ and $Y$ are sets (assumed disjoint without loss of generality)
* $f : X \to Y$ is one-to-one ($H1$)
* $g : Y \to X$ is one-to-one ($H2$)
:::

:::pane[Goal]
* Construct a bijection $h : X \to Y$ establishing $X \sim Y$ ($G$)
:::
::::

---

## 2. Interactive Formal Proof

:::::proof[Ancestry-Chain Partition Proof]

::::step[Step 1: Ensure Disjointness and Define Parent and Descendant Lineages]{uses="H1,H2" cites="injections-surjections-and-bijections"}
By $H1$ and $H2$, let $f : X \to Y$ and $g : Y \to X$ be one-to-one mappings. It is convenient to assume that $X$ and $Y$ have no elements in common; if not, replacing $X$ and $Y$ by disjoint copies such as $X \times \{0\}$ and $Y \times \{1\}$ involves no loss of generality.

Say that $x \in X$ is the *parent* of $f(x) \in Y$, and similarly $y \in Y$ is the *parent* of $g(y) \in X$. Each $x \in X$ has an infinite sequence of *descendants* $f(x), g(f(x)), f(g(f(x))), \dots$, and each $y \in Y$ has descendants $g(y), f(g(y)), g(f(g(y))), \dots$. Each term in a sequence is an *ancestor* of all following terms.

:::warrant[Why does every element have at most one parent?]
Because $f$ and $g$ are injective ($H1, H2$) and $X \cap Y = \emptyset$, any element in $Y$ has a unique parent in $X$ if it lies in $f(X)$ and no parent otherwise; similarly, any element in $X$ has a unique parent in $Y$ if it lies in $g(Y)$ and no parent otherwise.
:::
::::

::::step[Step 2: Partition X and Y by Ancestry Origin]{uses="H1,H2" cites="equivalence-relations-and-partitions"}
Tracing the ancestry of any element in $X \cup Y$ backward as far as possible leads to one of three mutually exclusive outcomes: it terminates at an orphan in $X \setminus g(Y)$, terminates at an orphan in $Y \setminus f(X)$, or regresses ad infinitum.

Partition $X$ into three pairwise disjoint subsets:
$$
\begin{aligned}
X_X &= \{\,x \in X \mid x \text{ originates in } X \setminus g(Y)\,\}, \\
X_Y &= \{\,x \in X \mid x \text{ originates in } Y \setminus f(X)\,\}, \\
X_\infty &= \{\,x \in X \mid x \text{ has no parentless ancestor}\,\}.
\end{aligned}
$$
Partition $Y$ similarly into the three pairwise disjoint subsets $Y_X$, $Y_Y$, and $Y_\infty$.

:::warrant[Why are the three sets mutually disjoint and exhaustive?]
Because every element has at most one parent, backward tracing follows a unique deterministic chain. That chain either stops at a unique orphan in $X \setminus g(Y)$, stops at a unique orphan in $Y \setminus f(X)$, or never stops.
:::
::::

::::step[Step 3: Establish Piece-by-Piece Bijections on the Three Blocks]{uses="H1,H2" cites="functions-domain-range-and-restriction,inverse-functions-and-invertibility-criterion"}
Check how $f$ and $g^{-1}$ act on each block of the partition:

1. If $x \in X_X$, then $f(x)$ has the same parentless ancestor in $X \setminus g(Y)$, so $f(x) \in Y_X$. Every $y \in Y_X$ is not an orphan (its ancestor lies in $X \setminus g(Y)$), so $y = f(x)$ for a unique $x \in X_X$. Hence $f \mid X_X$ is a bijection from $X_X$ onto $Y_X$.
2. If $x \in X_Y$, then $x$ is not an orphan in $X$, so $x \in g(Y)$ belongs to the domain of $g^{-1}$ and $g^{-1}(x) \in Y_Y$. Conversely, for every $y \in Y_Y$, $g(y) \in X_Y$. Hence $g^{-1} \mid X_Y$ is a bijection from $X_Y$ onto $Y_Y$.
3. If $x \in X_\infty$, then $f(x) \in Y_\infty$, and every $y \in Y_\infty$ has a parent $x \in X_\infty$ with $f(x) = y$. Hence $f \mid X_\infty$ is a bijection from $X_\infty$ onto $Y_\infty$ (alternatively, $g^{-1} \mid X_\infty$ also gives a bijection from $X_\infty$ onto $Y_\infty$).

:::warrant[Why Must We Use the Inverse of g on the Y-Origin Block Instead of f]
An element $y \in Y \setminus f(X)$ belongs to $Y_Y$ and has no preimage under $f$, so $f$ cannot map $X_Y$ onto $Y_Y$. Using $g^{-1}$ maps $g(y) \in X_Y$ directly back to $y \in Y_Y$, capturing every $Y$-orphan.
:::
::::

::::step[Step 4: Combine the Three Bijections into a Single Bijection]{uses="H1,H2" proves="G"}
Define $h : X \to Y$ piecewise on the partition $X = X_X \cup X_Y \cup X_\infty$ by
$$
h(x) = \begin{cases}
f(x) & \text{if } x \in X_X \cup X_\infty, \\
g^{-1}(x) & \text{if } x \in X_Y.
\end{cases}
$$
Because $X_X, X_Y, X_\infty$ partition $X$, $Y_X, Y_Y, Y_\infty$ partition $Y$, and $h$ restricts to a bijection between each corresponding pair of blocks, $h$ is a one-to-one correspondence between $X$ and $Y$. Thus $X \sim Y$ ($G$). $\blacksquare$
::::

::::step[Distractor: Define h by Taking f on All of X Without Partitioning]{distractor reason="Since f need not be surjective onto Y, defining h(x) = f(x) for every x misses every orphan in Y minus f(X) and fails to be a bijection."}
Since $f : X \to Y$ is already injective and $g : Y \to X$ is injective, define $h(x) = f(x)$ for all $x \in X$ and conclude $X \sim Y$.
::::

:::::

---

* **Nature of proof:** Constructive given $f$ and $g$ (explicitly defines $h : X \to Y$ via the ancestry partition without invoking [[axiom-of-choice]]).
