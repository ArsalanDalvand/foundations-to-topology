---
uid: MK-Y2MZ2Z
kind: concept
subtype: structure
slug: neighborhoods-limit-points-and-open-closed-sets
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۱۸ — همسایگی، نقطهٔ حدی و مجموعه‌های باز و بسته
title_en: 2.18 — Neighborhoods, Limit Points, and Open and Closed Sets
aliases: []
slogan_fa: تعاریف بنیادی توپولوژی متری شامل گوی باز، نقطهٔ حدی، نقطهٔ تنها، نقطهٔ درونی، مجموعهٔ باز، بسته، کران‌دار، چگال و کامل
slogan_en: Core metric topology definitions including neighborhoods, limit points, open, closed, bounded, dense, and perfect sets
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
  - rudin-pma-3e#Sec2.18:p32
  - cummings-real-analysis#Sec5.1-5.2:p137-144
  - tao-analysis1-2023#Sec9.1:p183-188
  - su-real-analysis-lectures#Lec09-10
  - silvia-companion-1999#Sec3.3:p82-87
  - bergman-m104-qa#bqa-30,31,32:p32-33
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:30Z'
updated: '2026-12-06T12:00:00Z'
rel_requires:
  - metric-spaces-and-standard-examples
tags:
  - neighborhood
  - limit-point
  - open-set
  - closed-set
  - perfect-set
  - dense-set
  - rudin
  - stage1-english
---

:::abstract[Motivation and Mental Picture]
Once $X$ carries a metric $d$, we can make precise what it means to sit safely inside a set, to be approached arbitrarily closely by points of a set, or to stand isolated from the rest. Rudin 2.18 packages all ten core topological terms into one unified vocabulary built purely from open balls $N_r(p)$.
:::

---

## 1. Motivation and Formal Definitions (Rudin 2.18)

Why define ten notions at once instead of treating intervals on $\mathbb{R}$ alone? In $\mathbb{R}^k$ or function spaces, there is no order relation $<$; open balls $N_r(p)$ give a universal probe that replaces open intervals $(p - \delta, p + \delta)$.

**In plain terms:** Openness asks whether every point in $E$ has breathing room around it inside $E$, whereas closedness asks whether $E$ already contains every boundary point that $E$ can sneak arbitrarily close to.:sidenote[Cummings (2019, §5.1, pp. 137–138) introduces openness on R via delta-neighborhoods (x - delta, x + delta) and stresses that vacuous truth makes the empty set open automatically.]

:::definition[Ten Core Metric Topology Terms]{#definition}
(Rudin 2.18, p. 32.) Let $X$ be a metric space. All points and sets below are elements and subsets of $X$.

* **(a) Neighborhood:** A :cloze[neighborhood]{hint="open ball of radius r around p"} of a point $p$ is a set $N_r(p) = \{q \in X : d(p, q) < r\}$ for some $r > 0$, called its **radius**.
* **(b) Limit point:** A point $p$ is a **limit point** of $E$ if every neighborhood of $p$ contains a point $q \neq p$ with $q \in E$.
* **(c) Isolated point:** If $p \in E$ and $p$ is not a limit point of $E$, then $p$ is an **isolated point** of $E$.
* **(d) Closed set:** $E$ is **closed** if every limit point of $E$ belongs to $E$.
* **(e) Interior point:** A point $p$ is an **interior point** of $E$ if some neighborhood $N$ of $p$ satisfies $N \subseteq E$.
* **(f) Open set:** $E$ is **open** if every point of $E$ is an interior point of $E$.
* **(g) Complement:** The **complement** $E^c$ is $\{p \in X : p \notin E\}$.
* **(h) Perfect set:** $E$ is **perfect** if $E$ is closed and every point of $E$ is a limit point of $E$.
* **(i) Bounded set:** $E$ is **bounded** if there exist $M \in \mathbb{R}$ and $q \in X$ such that $d(p, q) < M$ for all $p \in E$.
* **(j) Dense set:** $E$ is **dense in $X$** if every point of $X$ is a limit point of $E$, or a point of $E$ (or both).
:::

Rudin notes immediately that neighborhoods in $\mathbb{R}^1$ are segments $(p - r, p + r)$, while neighborhoods in $\mathbb{R}^2$ are open disks.:sidenote[Bergman (Comments to p. 32) notes that general topology calls any set containing an open neighborhood of p a "neighborhood," whereas Rudin reserves N_r(p) strictly for open balls.]

---

## 2. Game Semantics and Bergman Quantifier Checks

Misreading the quantifier order in Definition 2.18 causes the majority of errors in introductory topology. Treat each key definition as a two-player game between an **Adversary** ($\forall$) and a **Prover** ($\exists$):

* **Limit point ($p \in E'$):** The **Adversary** picks any radius $r > 0$ ($\forall r > 0$). The **Prover** replies with a witness $q \in E$ satisfying $0 < d(p, q) < r$ ($\exists q$). Notice the witness $q$ may change whenever $r$ shrinks!:sidenote[Bergman Q&A (bqa-30): picking r = d(p, q) after finding one q does not refute p being a limit point; shrinking r simply forces the Prover to pick a closer q' in E.]
* **Open set ($E$):** The **Adversary** chooses any point $p \in E$ ($\forall p \in E$). The **Prover** chooses a single radius $r > 0$ ($\exists r > 0$) such that every $q \in X$ with $d(p, q) < r$ lies in $E$.
* **Closed set ($E$):** The **Adversary** presents any limit point $p$ of $E$ ($\forall p \in E'$). The **Prover** must confirm $p \in E$ (equivalently, for any $p \notin E$, the Prover finds a single separating ball $N_r(p)$ missing $E$).

:::remark[Why Empty Set Is Clopen and Metric Boundedness Differs from Order (Bergman bqa-31, bqa-32)]{foldable}
1. **Vacuous clopenness of $\emptyset$ (bqa-31 & Cummings Ex. 5.2):** Both openness ("for all $p \in \emptyset$, $p$ is interior") and closedness ("for all limit points $p$ of $\emptyset$, $p \in \emptyset$") begin with $\forall$ over an empty domain. Because no counterexample $p \in \emptyset$ exists, $\emptyset$ is both open and closed in every metric space.:sidenote[Bergman Q&A (bqa-31, bqa-32): universal conditions over an empty set hold vacuously, and metric boundedness inside X = (-infinity, 0) does not guarantee a supremum in X.]
2. **Metric boundedness vs. order boundedness (bqa-32):** Metric boundedness ($E \subseteq N_M(q)$) depends on the ambient metric space $X$ and does not imply order completeness. In $X = (-\infty, 0)$, $E = (-1, 0)$ fits inside $N_{1/2}(-1/2)$ yet has no supremum in $X$.
3. **Ambient space dependence:** Whether $E$ is open, closed, or has isolated points depends on $X$ (see [[relative-openness-in-subspaces]]).
:::

---

## 3. Point Classification Matrix (Limit vs. Closure vs. Isolated vs. Interior)

Every point $p \in X$ can be tested relative to $E \subseteq X$ (and Tao §9.1 defines a **closure/adherent point** as any $p \in \overline{E}$ whose every ball $N_r(p)$ meets $E$, allowing $q = p$):

| Point Type | Must $p \in E$? | Quantifier Probe on $N_r(p)$ | Witness $q = p$ Allowed? | Test in $E = [0, 1) \cup \{2\} \subseteq \mathbb{R}$ |
| :--- | :--- | :--- | :--- | :--- |
| **Interior point** | Yes | $\exists r > 0,\ N_r(p) \subseteq E$ | Yes (ball contains $p$) | $p = 1/2$ is interior; $0, 1, 2$ are not |
| **Limit point** | No ($p \in X$) | $\forall r > 0,\ \exists q \in E,\ 0 < d(p,q) < r$ | **No** ($q \neq p$ required) | $0$ and $1$ are limit points; $2$ is not |
| **Closure point** | No ($p \in X$) | $\forall r > 0,\ \exists q \in E,\ d(p,q) < r$ | **Yes** (if $p \in E$) | $0, 1/2, 1, 2$ are all closure points |
| **Isolated point** | Yes | $\exists r > 0,\ N_r(p) \cap E = \{p\}$ | Only $p$ lies in the ball | $p = 2$ is isolated; $0$ is not |

---

## 4. Triad of Examples, Stress-Test, and Converse Check

| Role | Set $E$ in $\mathbb{R}$ | Behavior | Lesson |
| :--- | :--- | :--- | :--- |
| **Standard** | Open segment $(0, 1)$ | Every point is interior; limit points are $[0, 1]$ | Open, not closed, not perfect |
| **Boundary** | Empty set $\emptyset$ | No elements, no limit points | Vacuously both open and closed |
| **Near-Miss** | $\{1/n : n \in \mathbb{N}\}$ | All points isolated; limit point $0 \notin E$ | Neither open nor closed |

| Modification | Does the Property Hold? | Reason |
| :--- | :--- | :--- |
| Drop $q \neq p$ in limit point definition | Changes definition | Every $p \in E$ would qualify, yielding closure points $\overline{E}$ instead of $E'$ |
| Allow $N_r(p)$ with $r = 0$ | Fails openness | $N_0(p)$ would be $\emptyset$ or $\{p\}$, making every singleton open |
| Replace $E = \{1/n\}$ with $\{1/n\} \cup \{0\}$ | Becomes closed | Captures its only limit point $0$; still not perfect since $1$ is isolated |

* **Is the converse true?** If $p$ is an interior point of $E$, must $p$ be a limit point of $E$? **Not in every metric space!** In a discrete space $X$, $\{p\}$ is open so $p$ is an interior point of $\{p\}$, yet $p$ is isolated and not a limit point. Conversely, a limit point of $E$ need not even lie in $E$, let alone be interior (for example, $0$ for $(0, 1)$ in $\mathbb{R}$). Also remember that "open" and "closed" are not negations of one another (see [[pitfall-open-closed-and-ball-closure]]).

* **Dense example:** $\mathbb{Q}$ is **dense** in $\mathbb{R}$ by [[archimedean-property-and-density-of-q]]. Any finite nonempty set in $\mathbb{R}$ is closed yet fails to be perfect because all its points are isolated ([[neighborhoods-open-and-infinite-limit-points]]).

:::question[Learner-Generated Example]
In $\mathbb{R}$ with the Euclidean metric, construct a subset $E \subseteq \mathbb{R}$ that is bounded, contains infinitely many limit points, and also contains at least one isolated point.
:::

:::tip[30-Second Takeaway]
All ten topological notions in Rudin 2.18 rest on open balls $N_r(p)$ and quantifier order: interior asks for **one** ball inside $E$, limit point asks **every** ball to hit $E \setminus \{p\}$, and closure allows $q = p$. The empty set is both open and closed vacuously, and discrete spaces show interior points need not be limit points.
:::
