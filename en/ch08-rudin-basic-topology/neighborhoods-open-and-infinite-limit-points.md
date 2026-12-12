---
uid: MK-M7H0HA
kind: assertion
subtype: theorem
slug: neighborhoods-open-and-infinite-limit-points
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۱۹–۲.۲۱ — باز بودن همسایگی و بی‌نهایت نقطه در اطراف نقطهٔ حدی
title_en: 2.19–2.21 — Every Neighborhood Is Open and Limit Points Yield Infinitely Many Points
aliases: []
slogan_fa: هر همسایگی یک مجموعهٔ باز است و هر همسایگی نقطهٔ حدی شامل بی‌نهایت نقطه از مجموعه است
slogan_en: Every neighborhood is open and every neighborhood of a limit point contains infinitely many points of the set
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - rudin-pma-3e#Sec2.19-2.21:p32-33
  - silvia-companion-1999#Sec3.3:p82-87
  - su-real-analysis-lectures#Lec09
  - bergman-m104-qa#bqa-33:p32-33
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:30Z'
updated: '2026-12-06T12:00:00Z'
rel_requires:
  - neighborhoods-limit-points-and-open-closed-sets
tags:
  - neighborhood
  - open-set
  - limit-point
  - finite-set
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
Two immediate consequences flow from the triangle inequality and the strict inequality in $N_r(p)$. First, every point inside $N_r(p)$ has room around it, so every neighborhood is open. Second, no finite set can approach a point arbitrarily closely, so every neighborhood of a limit point captures infinitely many points of $E$.
:::

---

## 1. Motivation and Formal Statements (Rudin 2.19–2.20)

Are the basic building blocks $N_r(p)$ themselves "open sets" in Rudin's sense, and can a handful of points ever simulate a limit point? Without Theorems 2.19 and 2.20, open balls could fail to be open and finite sets could cluster!

**In plain terms:** Inside an open ball, every point stays strictly inside the boundary wall, leaving a positive margin $h = r - d(p, q)$ for a smaller ball. Meanwhile, finitely many points keep a smallest positive gap from $p$, which makes sneaking arbitrarily close to $p$ impossible.:sidenote[Silvia (Theorem 3.3.5, p. 85) visualizes this clearance as radial slack delta = r - d(p_0, q) > 0 around any off-center point q.]

* **Game Semantics (Margin vs. Minimum Gap):** In Theorem 2.19, the **Adversary** ($\forall$) picks any $q \in N_r(p)$, and the **Prover** ($\exists$) answers with radius $h = r - d(p, q) > 0$. In Theorem 2.20, if the Adversary supplies only finitely many points $q_1, \dots, q_n$ near $p$, the Prover shrinks the radius to $r = \min_m d(p, q_m)$ and locks them all out.

:::theorem[Every Neighborhood Is Open]{#statement}
(Rudin Theorem 2.19, p. 32.) Let :hyp[$(X, d)$ be a metric space, $p \in X$, and $r > 0$]{#H1}. Then :goal[every neighborhood $N_r(p)$ is an open set]{#G1}.
:::

:::proof[Proof of Rudin Theorem 2.19]{foldable}
Consider a neighborhood $E = N_r(p)$, and let $q$ be any point of $E$. Then $d(p, q) < r$, so there is a positive real number $h$ such that $d(p, q) = r - h$.

For every $s \in X$ with $d(q, s) < h$, the triangle inequality gives
$$
d(p, s) \le d(p, q) + d(q, s) < r - h + h = r,
$$
so $s \in E$. Thus $N_h(q) \subseteq E$, meaning $q$ is an interior point of $E$. Since $q \in E$ was arbitrary, $E$ is open.
:::

:::note[Geometric Margin Intuition (Silvia Theorem 3.3.5)]
Think of $N_r(p_0)$ as a disk of radius $r$ around $p_0$, and $q \in N_r(p_0)$ as an off-center point at distance $d(p_0, q) < r$. The remaining clearance to the boundary is $\delta = r - d(p_0, q) > 0$. Any smaller radius $\delta' \le \delta$ (such as Silvia's $\rho = \frac{1}{4}(r - d(p_0, q))$) guarantees $N_{\delta'}(q) \subseteq N_r(p_0)$.
:::

:::theorem[Neighborhoods of a Limit Point Contain Infinitely Many Points]{#theorem-limit-points-infinite}
(Rudin Theorem 2.20, p. 32–33.) If :hyp[$p$ is a limit point of a subset $E$ of a metric space $X$]{#H2}, then :goal[every neighborhood of $p$ contains infinitely many points of $E$]{#G2}.
:::

:::corollary[Finite Point Sets Have No Limit Points]{#corollary-finite-no-limit-points}
(Rudin Corollary to 2.20, p. 33.) A finite point set has no limit points.
:::

:::proof[Proof of Rudin Theorem 2.20 and Corollary]{foldable}
Suppose some neighborhood $N$ of $p$ contains only finitely many points of $E$. Let $q_1, \dots, q_n$ be the points of $N \cap E$ distinct from $p$ (if none exist, $N$ already violates Definition 2.18(b)). Put
$$
r = \min_{1 \le m \le n} d(p, q_m).
$$
As the minimum of finitely many positive numbers, $r > 0$. The ball $N_r(p)$ contains no $q \in E$ with $q \neq p$, so $p$ is not a limit point of $E$, a contradiction.

For the Corollary, if $E$ is finite, no neighborhood of any $p \in X$ can contain infinitely many points of $E$, so $E$ has no limit points.:sidenote[Bergman Q&A (bqa-33): the Corollary is the contrapositive of Theorem 2.20, and Francis Su (Lec. 9) emphasizes that finite subsets are therefore automatically closed.]
:::

---

## 2. Triad of Examples, Stress-Test, and Converse Check (bqa-33)

| Role | Subset $E \subseteq \mathbb{R}$ | Behavior | Lesson |
| :--- | :--- | :--- | :--- |
| **Standard** | $E = \{1/n : n \in \mathbb{N}\}$ | Every $N_r(0)$ contains infinitely many points of $E$ | Limit point $0$ forces infinite crowding |
| **Boundary** | Finite set $F = \{1, 2, 5\}$ | $F' = \emptyset$, so $F$ is closed vacuously | Minimum positive distance $> 0$ isolates every point |
| **Near-Miss** | Integers $\mathbb{Z}$ | Infinite set, yet $\mathbb{Z}' = \emptyset$ | Infinite size does not guarantee a limit point |

| Modification | Does the Conclusion Survive? | Reason |
| :--- | :--- | :--- |
| Replace $N_r(p)$ by closed ball $\{q : d(p,q) \le r\}$ | Fails openness | Boundary points $d(p, q) = r$ leave zero slack $h = 0$ (e.g., $\mathbb{R}$) |
| Replace $E$ finite by $E$ infinite in 2.20 Corollary | Fails | $\mathbb{Z}$ is infinite with no limit points; $E = \{1/n\}$ has limit point $0$ |
| Drop $q \neq p$ in Theorem 2.20 | Fails | A singleton $\{p\}$ satisfies $p \in N_r(p)$ for all $r > 0$ with only 1 point |

* **Is the converse true? (Bergman bqa-33):** Corollary 2.20 states that every finite set has no limit points. Is the converse true—if $E$ has no limit points, must $E$ be finite? **No:** any infinite discrete set, such as $\mathbb{Z}$ inside $\mathbb{R}$ or an infinite set with the discrete metric, has zero limit points. Also note that Theorem 2.19 says every ball is open, whereas not every open set is a single ball (e.g., $(0, 1) \cup (2, 3)$ in $\mathbb{R}$).:sidenote[Bergman Q&A (bqa-33): Z in R refutes the converse of Corollary 2.20 because every integer sits distance 1 from its neighbors.]

---

## 3. Worked Classification Table (Rudin 2.21)

Rudin 2.21 (p. 33) tests these definitions on seven subsets of $\mathbb{R}^2$ (noting that (d), (e), and (g) may also be viewed in $\mathbb{R}^1$):

| Example in $\mathbb{R}^2$ | Closed | Open | Perfect | Bounded | Key Note |
| :--- | :---: | :---: | :---: | :---: | :--- |
| (a) $\{z \in \mathbb{C} : \lvert z \rvert < 1\}$ | No | Yes | No | Yes | Open unit disk; boundary points $\lvert z \rvert = 1$ are missing limit points |
| (b) $\{z \in \mathbb{C} : \lvert z \rvert \le 1\}$ | Yes | No | Yes | Yes | Closed unit disk; every point is a limit point |
| (c) A finite nonempty set | Yes | No | No | Yes | No limit points by 2.20 Corollary; Bergman notes "nonempty" since $\emptyset$ is open |
| (d) $\mathbb{Z}$ | Yes | No | No | No | All points are isolated; no limit points |
| (e) $\{1/n : n = 1, 2, 3, \dots\}$ | No | No | No | Yes | *Has* limit point $z = 0$, but *contains* no limit point of itself |
| (f) $\mathbb{C}$ (that is, $\mathbb{R}^2$) | Yes | Yes | Yes | No | Both open and closed (clopen) |
| (g) The segment $(a, b)$ | No | — | No | Yes | Not open in $\mathbb{R}^2$, but open in $\mathbb{R}^1$ (see [[relative-openness-in-subspaces]]) |

Rudin stresses in (e) the crucial difference between **having** a limit point ($0$ is a limit point of $\{1/n\}$) and **containing** one (no element of $\{1/n\}$ is a limit point of $\{1/n\}$).

---

## 4. Guided Proof Completion (Silvia Sec. 3.3 & Excursion 3.3.6)

:::question[Guided Proof Completion: Every Neighborhood Is Open (Excursion 3.3.6)]{foldable}
Fill in the five blanks to connect the triangle-inequality radius construction (Theorem 2.19) with the limit-point infinite-points contradiction (Theorem 2.20):

1. **Openness of $N_r(p_0)$:** Given $q \in N_r(p_0)$, set the margin radius to $\delta =$ :cloze[$r - d(p_0, q)$]{hint="remaining distance from q to the boundary of N_r(p_0)"} $> 0$. For any $x \in N_\delta(q)$, the triangle inequality bounds $d(p_0, x)$ above by :cloze[$d(p_0, q) + d(q, x)$]{hint="apply the triangle inequality via q"} $< d(p_0, q) + \delta = r$, yielding :cloze[$N_\delta(q) \subseteq N_r(p_0)$]{hint="inclusion proving q is an interior point"}.
2. **Infinitely many points near a limit point:** Suppose for contradiction that a neighborhood $N$ of $p$ contains only finitely many points $q_1, \dots, q_n \in N \cap E$ distinct from $p$. Defining $r =$ :cloze[$\min_{1 \le m \le n} d(p, q_m)$]{hint="smallest positive distance from p to the finite set q_1, ..., q_n"} $> 0$ produces a ball $N_r(p)$ containing no $q \in E$ with $q \neq p$, which implies :cloze[$p$ is not a limit point of $E$]{hint="contradicts the assumption on p"}.
:::

:::tip[30-Second Takeaway]
Strict inequality $d(p, q) < r$ leaves positive slack $h = r - d(p, q) > 0$, making every neighborhood $N_r(p)$ open. Meanwhile, finitely many points have a positive minimum distance from $p$, so any neighborhood of a limit point contains infinitely many points—and every finite set is closed with no limit points (though infinite discrete sets like $\mathbb{Z}$ also lack limit points).
:::
