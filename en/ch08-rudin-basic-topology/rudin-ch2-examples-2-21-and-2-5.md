---
uid: MK-SAMXAY
kind: example
subtype: canonical
slug: rudin-ch2-examples-2-21-and-2-5
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۵ و ۲.۲۱ — مثال‌های کلاسیک شمارایی و رده‌بندی توپولوژیکی در کتاب رودین
title_en: 2.5 & 2.21 — Rudin's Canonical Examples of Countable Sets and Topological Classification
aliases:
  - Rudin Example 2.21
  - Rudin Example 2.5
slogan_fa: فهرست دقیق هشت نمونهٔ کلیدی ۲.۲۱(الف)–(ح) و تناظر ۲.۵ برای تثبیت تفاوت نقاط حدی، درونی، باز، بسته و کامل
slogan_en: Explicit verification of Rudin's canonical enumeration Example 2.5 and the 8 topological benchmarks 2.21(a)-(h)
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 2
sources:
  - rudin-pma-3e#Sec2.5:p25
  - rudin-pma-3e#Sec2.21:p33
  - bergman-m104-qa#bqa-34:p33
authors:
  - human:arsalan-dalvand
created: '2026-12-04T16:30:00Z'
updated: '2026-12-06T12:00:00Z'
rel_requires:
  - rudin-countability-bridge
  - neighborhoods-limit-points-and-open-closed-sets
tags:
  - rudin-ch2
  - canonical-examples
  - open-sets
  - limit-points
---

:::abstract[Why Examples 2.5 and 2.21 Matter]
Memorizing abstract definitions of open, closed, perfect, and limit-point sets without concrete benchmarks leads straight to exam traps. Rudin's Example 2.5 (enumerating $\mathbb{Z}$) and Example 2.21 (classifying canonical subsets in $\mathbb{R}^1$, $\mathbb{R}^2$, and discrete spaces) anchor every definition in concrete counterexamples.
:::

---

## 1. Motivation and Rudin Example 2.5 (Counting $\mathbb{Z}$)

How do you list $\mathbb{Z}$ from $-\infty$ to $+\infty$ without getting stuck on the negative side forever? Instead of exhausting negative numbers first, Rudin folds the integers in half like a zipper.

**In plain terms:** Example 2.5 walks outward from $0$ in alternating hops ($0, -1, 1, -2, 2, \dots$), hitting every integer in finite time. Example 2.21 then stress-tests our intuition for open, closed, and perfect sets on eight textbook cases.:sidenote[Interleaving positive and negative indices via f(n) turns doubly infinite lists into standard sequences, which reappears in Rudin Exercises 1 and 2.]

In Section 2.5 (p. 25), Rudin defines an explicit bijection $f : \mathbb{N} \to \mathbb{Z}$ (with $\mathbb{N} = \{1, 2, 3, \dots\}$):

$$
f(n) =
\begin{cases}
\frac{n-1}{2} & \text{if } n \text{ is odd,} \\
-\frac{n}{2} & \text{if } n \text{ is even.}
\end{cases}
$$

* **Sequence trace:** $f(1)=0, f(2)=-1, f(3)=1, f(4)=-2, f(5)=2, \dots$ alternates between nonnegative and negative integers, hitting every integer once (`1-1` and `onto`).
* **Exam utility:** Combined with [[rudin-countability-bridge]], this interleaving trick powers [[rudin-ch2-ex-01]] and [[rudin-ch2-ex-02]].

---

## 2. Topological Benchmark Table (Rudin 2.21 & Extensions)

All notation follows [[neighborhoods-limit-points-and-open-closed-sets]] ($E'$ denotes limit points, $E^\circ$ interior, and $\overline{E} = E \cup E'$ closure).

| Case | Ambient Space $X$ | Subset $E$ | Limit Points $E'$ | Interior $E^\circ$ | Open? | Closed? | Perfect? | Bounded? |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **(a)** | $\mathbb{R}^2$ (Euclidean) | Closed disc $\{z : \lvert z \rvert \le 1\}$ | $E$ | Open disc $\{z : \lvert z \rvert < 1\}$ | No | Yes | Yes | Yes |
| **(b)** | $\mathbb{R}^2$ (Euclidean) | Open disc $\{z : \lvert z \rvert < 1\}$ | Closed disc $\{z : \lvert z \rvert \le 1\}$ | $E$ | Yes | No | No | Yes |
| **(c)** | $\mathbb{R}^2$ (Euclidean) | Finite nonempty set $\{z_1, \dots, z_m\}$ | $\emptyset$ | $\emptyset$ | No | Yes | No | Yes |
| **(d)** | $\mathbb{R}^1$ (Euclidean) | All integers $\mathbb{Z}$ | $\emptyset$ | $\emptyset$ | No | Yes | No | No |
| **(e)** | $\mathbb{R}^1$ (Euclidean) | $E = \{1/n : n \in \mathbb{N}\}$ | $\{0\}$ | $\emptyset$ | No | No | No | Yes |
| **(f)** | $\mathbb{R}^1$ (Euclidean) | Half-open interval $(a, b]$ | $[a, b]$ | $(a, b)$ | No | No | No | Yes |
| **(g)** | Discrete space $X$ | Any subset $E \subseteq X$ | $\emptyset$ | $E$ | Yes | Yes | Only $\emptyset$ | Yes |
| **(h)** | $\mathbb{R}^1$ (Euclidean) | Rational numbers $\mathbb{Q}$ | $\mathbb{R}^1$ | $\emptyset$ | No | No | No | No |

* **Game Semantics (Checking a Row):** To mark "Open = No," the **Adversary** exhibits one boundary point (like $z = 1$ in **(a)** or $0$ in **(f)**? No, $b \in (a, b]$ in **(f)**) whose every ball escapes $E$. To mark "Closed = No," the Adversary exhibits one missing limit point (like $0$ for $\{1/n\}$ in **(e)** or $\sqrt{2}$ for $\mathbb{Q}$ in **(h)**).:sidenote[In Rudin's textbook (p. 33), cases (a)-(e) match above, (f) is C itself (clopen), and (g) is the segment (a, b) viewed in R^2; the table adds discrete X and Q for full coverage.]

---

## 3. Triad of Examples, Bergman 2.21(g) Note, and Converse Check

:::info[Bergman Q&A (bqa-34): Why Segment (a, b) Is Not Open in R^2]
In Rudin's original Example 2.21(g) (p. 33), the "Open?" entry for the segment $(a, b)$ is left blank—not because $(a, b)$ is open, but because Rudin embedded $(a, b)$ into $\mathbb{R}^2$ via $x \mapsto (x, 0)$! Every 2-ball around $(x, 0)$ contains points $(x, \varepsilon)$ off the $x$-axis, so $(a, b) \times \{0\}$ is **not open** in $\mathbb{R}^2$, even though $(a, b)$ is open in $\mathbb{R}^1$ (see [[relative-openness-in-subspaces]]).:sidenote[Bergman Q&A (bqa-34): always ask "open in which ambient space?" before classifying a segment (a, b) as open.]
:::

### Triad of Examples Highlights

* **Standard (Cases (a)–(b)):** The closed disk $\{|z| \le 1\}$ captures its circle boundary and is closed and perfect, while the open disk $\{|z| < 1\}$ misses its boundary and is open. Notice $\overline{B_1(0)} = \{|z| \le 1\}$ in $\mathbb{R}^2$, though [[pitfall-open-closed-and-ball-closure]] shows this fails in discrete spaces.
* **Boundary (Cases (c), (d), and (g)):** Finite sets and $\mathbb{Z}$ have $E' = \emptyset$, so $E' \subseteq E$ holds **vacuously**—making them closed! In a discrete space, *every* subset is clopen, yet only $\emptyset$ is perfect because every point is isolated.
* **Near-Miss (Cases (e) and (h)):** Both $\{1/n\}$ and $\mathbb{Q}$ are neither open nor closed. For $\{1/n\}$, $0 \in E' \setminus E$ kills closedness and isolated points kill openness. For $\mathbb{Q}$, [[archimedean-property-and-density-of-q]] gives $\mathbb{Q}' = \mathbb{R}^1 \not\subseteq \mathbb{Q}$ and $\mathbb{Q}^\circ = \emptyset$.:sidenote[Remember Rudin's contrast in (e): a set can HAVE a limit point (0 for {1/n}) without CONTAINING any limit point of itself.]

| Modification | Does the Classification Survive? | Reason |
| :--- | :--- | :--- |
| View $(a, b)$ inside $\mathbb{R}^1$ instead of $\mathbb{R}^2$ | Openness flips to Yes | $1$-balls $(x - r, x + r)$ stay on the line, whereas $2$-balls leave it |
| Add $0$ to $\{1/n : n \in \mathbb{N}\}$ | Closedness flips to Yes | $E' = \{0\} \subseteq E$; still neither open nor perfect |
| Remove $z = 0$ from $\{z : \lvert z \rvert \le 1\}$ | Closedness flips to No | $0$ becomes a missing limit point; punctured disk is neither open nor closed |

* **Is the converse true?** Every perfect set is closed and uncountable (if nonempty in $\mathbb{R}^k$). Conversely, does every closed set with infinitely many points have to be perfect? **No:** $\mathbb{Z}$ in $\mathbb{R}^1$ and $\{1/n : n \in \mathbb{N}\} \cup \{0\}$ are both infinite and closed, yet neither is perfect because they contain isolated points.

> **Next:** Compare these benchmarks directly with [[open-closed-duality-and-arbitrary-unions]] and test yourself using [[ch08-exam-cheatsheet-and-counterexamples]].

:::tip[30-Second Takeaway]
Example 2.5 interleaves $0, -1, 1, -2, 2, \dots$ to count $\mathbb{Z}$. Example 2.21 proves that open and closed are independent: sets can be closed with empty $E'$ (finite sets, $\mathbb{Z}$), neither open nor closed ($\{1/n\}$, $(a, b]$, $\mathbb{Q}$), clopen (discrete $X$), or open in $\mathbb{R}^1$ while failing openness in $\mathbb{R}^2$ (segment $(a, b)$).
:::
