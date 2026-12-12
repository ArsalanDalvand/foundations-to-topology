---
uid: MK-ZAEFY4
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-18
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تمرین ۲.۱۸ رودین — وجود مجموعهٔ کاملِ ناتهی بدون عدد گویا در R^1
title_en: Rudin Ex. 2.18 — Nonempty Perfect Set Containing No Rational Number
aliases: []
slogan_fa: ساخت صریح یک مجموعهٔ کامل ناتهی در R^1 با تقاطع بازه‌های بسته‌ٔ دودویی تودرتو که تک‌تک اعضای شمارش‌شدهٔ Q را دور می‌زند
slogan_en: Explicit construction of a nonempty perfect subset of R^1 avoiding all rationals via a binary tree of nested closed intervals
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: create
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Ex2.18:p44
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:30:00Z'
updated: '2026-12-04T15:30:00Z'
rel_requires:
  - cantor-intersection-theorem-compact
  - closed-subsets-of-compact-sets
  - countable-union-and-countability-of-q
  - theorem-heine-borel
rel_applies_theorem:
  - cantor-intersection-theorem-compact
  - closed-subsets-of-compact-sets
  - theorem-heine-borel
  - theorem-uncountability-of-perfect-sets
rel_uses_technique:
  - strategy-proving-existential-goals
  - strategy-proving-universal-goals
tags:
  - perfect-set
  - irrational-numbers
  - cantor-intersection
  - binary-tree
  - rudin-ch2
  - stage1-english
---

:::question[Exercise 2.18 — Nonempty Perfect Set of Irrationals]{#problem}
Is there a nonempty perfect set in $\mathbb{R}^1$ which contains no rational number?
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Do **not** simply take a known perfect set $P$ and delete $\mathbb{Q}$: the set $P \setminus \mathbb{Q}$ typically fails to be closed. Instead, build the perfect set $P$ from scratch so that every rational number is excluded during the construction itself.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
Because $\mathbb{Q}$ is countable ([[countable-union-and-countability-of-q|Theorem 2.13]]), enumerate $\mathbb{Q} = \{r_1, r_2, r_3, \dots\}$. Construct a binary tree of nested closed bounded intervals $I_s$ ($s \in \{0, 1\}^n$). At stage $n$, split each stage-$(n-1)$ interval $I_s$ into two disjoint closed subintervals $I_{s0}$ and $I_{s1}$ of length $< 3^{-n}$ that both avoid $r_n$.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. Set $I_\emptyset = [0, 1]$ and $F_0 = I_\emptyset$. Inductively at stage $n \ge 1$, inside $I_s = [a, b]$ pick a subinterval $[a', b'] \subseteq [a, b] \setminus \{r_n\}$ of length $\ge \frac{3}{10}(b - a)$, and place two disjoint closed subintervals $I_{s0}, I_{s1} \subseteq [a', b']$ of length $< 3^{-n}$.
2. Define $F_n = \bigcup_{s \in \{0, 1\}^n} I_s$ and $P = \bigcap_{n=0}^\infty F_n$.
3. Use the [[cantor-intersection-theorem-compact|Corollary to Theorem 2.36]] to prove $P \neq \emptyset$, and Theorem 2.24(c) to prove $P$ is closed.
4. Check $r_n \notin F_n \supseteq P$ for every $n \ge 1$, so $P \cap \mathbb{Q} = \emptyset$.
5. For any $x \in P$ and $\varepsilon > 0$, pick $n \ge 1$ with $3^{-n} < \varepsilon$. Let $x \in I_{si}$ ($s \in \{0,1\}^n$, $i \in \{0,1\}$); apply the Corollary to Theorem 2.36 to $\{I_{s(1-i)} \cap F_m\}_{m \ge n+1}$ to find $y \in I_{s(1-i)} \cap P \subseteq N_\varepsilon(x) \setminus \{x\}$.
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

**Answer:** **Yes.** There exists a nonempty perfect subset $P \subseteq \mathbb{R}^1$ containing no rational number.

:::tip[Key Insight]
Subtracting $\mathbb{Q}$ from a perfect set destroys closedness, so instead we exclude an enumerated list $\mathbb{Q} = \{r_1, r_2, \dots\}$ step by step inside a binary tree of shrinking closed intervals. Every branch stays nonempty by Cantor's intersection theorem, avoids every $r_n$, and splits at every level so no point is isolated.
:::

:::::proof[Inductive Binary-Tree Construction and Verification]{#proof-ex-18}

::::step[Step 1: Enumerate Q and Construct the Nested Interval Tree]{#step-1 cites="countable-union-and-countability-of-q"}
Since $\mathbb{Q}$ is countable ([[countable-union-and-countability-of-q|Theorem 2.13]]), fix an enumeration $\mathbb{Q} = \{r_1, r_2, r_3, \dots\}$.

We inductively construct closed bounded intervals $I_s \subseteq [0, 1]$ for all finite binary strings $s \in \{0, 1\}^n$ ($n = 0, 1, 2, \dots$) such that for every $n \ge 1$ and every $s \in \{0, 1\}^{n-1}$:

1. $I_{s0}$ and $I_{s1}$ are disjoint nonempty closed bounded intervals contained in $I_s \setminus \{r_n\}$, and
2. $\operatorname{length}(I_{s0}) = \operatorname{length}(I_{s1}) < 3^{-n}$.

* **Base stage ($n = 0$):** Let $\{0, 1\}^0 = \{\emptyset\}$ and set $I_\emptyset = [0, 1]$ (length $1$).
* **Inductive step ($n \ge 1$):** Suppose $I_s = [a, b]$ with $L = b - a > 0$ has been defined for a given $s \in \{0, 1\}^{n-1}$. Choose an auxiliary closed interval $[a', b'] \subseteq [a, b] \setminus \{r_n\}$ as follows:
  1. If $r_n \notin (a, b)$, set $a' = a + \frac{L}{10}$ and $b' = b - \frac{L}{10}$. Then $[a', b'] \subseteq (a, b) \subseteq [a, b] \setminus \{r_n\}$ and $b' - a' = \frac{4L}{5} \ge \frac{3L}{10}$.
  2. If $r_n \in (a, b)$ and $r_n - a \ge \frac{L}{2}$, set $a' = a + \frac{L}{10}$ and $b' = a + \frac{4L}{10}$. Since $b' < a + \frac{L}{2} \le r_n$, we have $[a', b'] \subseteq (a, r_n) \subseteq [a, b] \setminus \{r_n\}$ and $b' - a' = \frac{3L}{10}$.
  3. If $r_n \in (a, b)$ and $r_n - a < \frac{L}{2}$ (so $b - r_n > \frac{L}{2}$), set $a' = b - \frac{4L}{10}$ and $b' = b - \frac{L}{10}$. Since $a' > b - \frac{L}{2} > r_n$, we have $[a', b'] \subseteq (r_n, b) \subseteq [a, b] \setminus \{r_n\}$ and $b' - a' = \frac{3L}{10}$.

In all three cases, $b' - a' \ge \frac{3L}{10} > 0$ and $r_n \notin [a', b']$. Now set

$$
\delta = \min\left(\frac{L}{10},\; \frac{1}{2 \cdot 3^n}\right) > 0,
\qquad
I_{s0} = [a', a' + \delta],
\qquad
I_{s1} = [b' - \delta, b'].
$$

Because $a' + \delta \le a' + \frac{L}{10} < a' + \frac{2L}{10} \le b' - \frac{L}{10} \le b' - \delta$, the intervals $I_{s0}$ and $I_{s1}$ are disjoint, nonempty, closed, bounded, contained in $[a', b'] \subseteq I_s \setminus \{r_n\}$, and each has length $\delta \le \frac{1}{2 \cdot 3^n} < 3^{-n}$.
::::

::::step[Step 2: Define P and Prove P Is Nonempty and Closed]{#step-2 uses="step-1" cites="cantor-intersection-theorem-compact,theorem-heine-borel,open-closed-duality-and-arbitrary-unions"}
For each $n \ge 0$, define

$$
F_n = \bigcup_{s \in \{0, 1\}^n} I_s, \qquad P = \bigcap_{n=0}^\infty F_n.
$$

Each $F_n$ is a finite union of $2^n$ nonempty closed bounded intervals in $[0, 1]$. Hence each $F_n$ is nonempty, bounded, and closed (Theorem 2.24), so each $F_n$ is compact by the Heine–Borel theorem ([[theorem-heine-borel|Theorem 2.41]]). Since $I_{s0} \cup I_{s1} \subseteq I_s$ for every $s \in \{0, 1\}^{n-1}$, we have $F_{n-1} \supseteq F_n$ for all $n \ge 1$.

By the Corollary to Theorem 2.36 ([[cantor-intersection-theorem-compact|Nested Compact Sets Corollary]]), $P = \bigcap_{n=0}^\infty F_n$ is nonempty. Furthermore, because every $F_n$ is closed, $P$ is closed in $\mathbb{R}^1$ (Theorem 2.24(c)).
::::

::::step[Step 3: Prove P Contains No Rational Number]{#step-3 uses="step-1,step-2"}
Let $r \in \mathbb{Q}$ be arbitrary. Because $\mathbb{Q} = \{r_1, r_2, \dots\}$, there exists an integer $n \ge 1$ such that $r = r_n$. By Step 1, $r_n \notin I_{s0}$ and $r_n \notin I_{s1}$ for every $s \in \{0, 1\}^{n-1}$, which means $r_n \notin F_n$. Since $P \subseteq F_n$, we conclude that $r = r_n \notin P$. Thus $P \cap \mathbb{Q} = \emptyset$.
::::

::::step[Step 4: Prove Every Point of P Is a Limit Point of P]{#step-4 uses="step-1,step-2" cites="cantor-intersection-theorem-compact,closed-subsets-of-compact-sets,archimedean-property-and-density-of-q"}
Let $x \in P$ and let $\varepsilon > 0$ be arbitrary. By the Archimedean property ([[archimedean-property-and-density-of-q|Theorem 1.20(a)]]), choose an integer $n \ge 1$ such that $3^{-n} < \varepsilon$.

Since $x \in P \subseteq F_{n+1} = \bigcup_{t \in \{0, 1\}^{n+1}} I_t$, there exists a binary string $t \in \{0, 1\}^{n+1}$ with $x \in I_t$. Write $t = si$, where $s \in \{0, 1\}^n$ and $i \in \{0, 1\}$, and let $\tilde{t} = s(1 - i) \in \{0, 1\}^{n+1}$ be the sibling string sharing the prefix $s$ and differing in the last bit.

Consider the sequence $K_m = I_{\tilde{t}} \cap F_m$ for $m \ge n + 1$. By construction, $I_{\tilde{t}}$ contains $2^{m-(n+1)} \ge 1$ intervals from $F_m$, so each $K_m$ is nonempty. Because $I_{\tilde{t}}$ is closed and $F_m$ is compact, each $K_m$ is compact ([[closed-subsets-of-compact-sets|Theorem 2.35]]), and $K_m \supseteq K_{m+1}$. By the Corollary to Theorem 2.36,

$$
I_{\tilde{t}} \cap P = \bigcap_{m=n+1}^\infty K_m \neq \emptyset.
$$

Pick any $y \in I_{\tilde{t}} \cap P$. Since $x \in I_t$, $y \in I_{\tilde{t}}$, and $I_t \cap I_{\tilde{t}} = \emptyset$ by Step 1, we have $y \neq x$. Moreover, both $I_t$ and $I_{\tilde{t}}$ are contained in $I_s$, which has length $< 3^{-n} < \varepsilon$ (as $n \ge 1$). Hence

$$
|y - x| \le \operatorname{length}(I_s) < 3^{-n} < \varepsilon,
$$

so $y \in N_\varepsilon(x) \cap P$ with $y \neq x$. Thus every $x \in P$ is a limit point of $P$. Combined with Step 2 ($P$ is nonempty and closed), $P$ is a nonempty perfect set containing no rational number.
::::

:::::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Deleting $\mathbb{Q}$ from the Cantor set ($C \setminus \mathbb{Q}$):** A tempting shortcut is to take the Cantor middle-thirds set $C$ ([[cantor-set-construction-and-properties]]) and subtract $\mathbb{Q}$. This **fails** because $C \setminus \mathbb{Q}$ is not closed: every rational point $q \in C \cap \mathbb{Q}$ (such as $1/3$) is a limit point of $C \setminus \mathbb{Q}$. Indeed, every neighborhood of $q$ intersects $C$ in an uncountable set and thus contains irrationals of $C$.
2. **The false "$C - \mathbb{Q}$ is countable" translation fallacy:** Attempting to pick $t \in \mathbb{R}$ so that $(C + t) \cap \mathbb{Q} = \emptyset$ requires $t \notin \mathbb{Q} - C$. Claiming $\mathbb{Q} - C$ is countable because $\mathbb{Q}$ is countable is false: since $C$ is uncountable, $\mathbb{Q} - C$ is uncountable (of cardinality $\mathfrak{c}$). (Proving that $\mathbb{Q} - C$ still leaves points in $\mathbb{R}$ via Lebesgue measure zero lies far outside Chapter 2, whereas the binary-tree avoidance construction uses only Chapter 2 tools.)
3. **Leaving $r_n$ as an endpoint of $I_{s0}$ or $I_{s1}$:** At stage $n$, make sure $[a', b']$ strictly avoids $r_n$, including the case where $r_n$ is an endpoint $a$ or $b$ of $I_s$.
:::

:::remark[Big-Picture Insight & Connections]
By [[theorem-uncountability-of-perfect-sets|Theorem 2.43]], any nonempty perfect set in $\mathbb{R}^k$ must be uncountable, so $P$ automatically has uncountably many irrational points. In fact, $P$ is compact, totally disconnected, nowhere dense, and topologically equivalent (homeomorphic) to the standard Cantor set. Notice how the binary-tree method turns a potential measure-theoretic obstacle (avoiding a countable dense set $\mathbb{Q}$ without losing closedness) into a purely elementary Chapter 2 argument using only countability of $\mathbb{Q}$ and nested compact sets.
:::
