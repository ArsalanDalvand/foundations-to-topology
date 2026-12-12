---
uid: MK-VN0PCG
kind: problem
subtype: university_proof
slug: rudin-ch1-ex-08
status: canonical
schema_version: 2.0.0
lang: en
title_fa: «تمرین ۱.۸ رودین — مرتب‌ناپذیری میدان مختلط»
title_en: "Rudin Ex. 1.8 — Impossibility of Ordering the Complex Field"
slogan_fa: در هر میدان مرتب مربع هر عضو ناصفر مثبت است و بنابراین تساوی i^2 = -1 با ترتیب سازگار با اعمال میدان ناسازگار است
slogan_en: Every nonzero square is positive in an ordered field, so i^2 = -1 obstructs any ordered-field structure on C.
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: evaluate
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Ch1.Ex8:p22
authors:
  - human:arsalan-dalvand
created: '2026-12-04T12:00:00Z'
updated: '2026-12-04T12:00:00Z'
rel_requires:
  - complex-field-and-modulus
  - ordered-field-and-order-props
rel_applies_theorem:
  - ordered-field-and-order-props
rel_uses_technique:
  - strategy-reexpressing-negations-and-contradiction
tags:
  - complex-numbers
  - ordered-field
  - proof-by-contradiction
  - rudin
  - stage1-english
---

:::question[Exercise 1.8 — No Ordered-Field Structure on C]{#problem}
Prove that :hyp[no order can be defined in the complex field $\mathbb{C}$ that turns it into an ordered field]{#H1}. *(Hint: $-1$ is a square.)*
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
Assume for contradiction that some relation $<$ turns $(\mathbb{C}, +, \cdot, <)$ into an ordered field in the sense of Rudin Definition 1.17 ([[ordered-field-and-order-props]]). What must the sign of $1$ and $-1$ be in *any* ordered field?
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
By Rudin Proposition 1.18(d) ([[ordered-field-and-order-props]]), every nonzero element $x$ in an ordered field satisfies $x^2 > 0$, and in particular $1 > 0$. Apply this simultaneously to $x = 1$ and $x = i$.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. From $1 \neq 0$ and $1 = 1^2$, deduce $1 > 0$, hence $-1 < 0$ by Proposition 1.18(a).
2. From $i \neq 0$ and $i^2 = -1$ (Theorem 1.28 in [[complex-field-and-modulus]]), deduce $-1 = i^2 > 0$.
3. Observe that $-1 < 0$ and $-1 > 0$ violate trichotomy (Definition 1.5(i) in [[ordered-set-and-least-upper-bound-property]]).
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

:::tip[Key Insight]
In any ordered field, every nonzero square is positive, forcing $1 = 1^2 > 0$ and $-1 < 0$—which collides head-on with $-1 = i^2 > 0$ in $\mathbb{C}$.
:::

:::::proof[Proof by Contradiction via Positivity of Squares]

::::step[Step 1: Suppose C Admits an Ordered-Field Relation]{uses="H1" cites="ordered-field-and-order-props,strategy-reexpressing-negations-and-contradiction"}
Suppose for the sake of contradiction that there exists an order relation $<$ on $\mathbb{C}$ such that $(\mathbb{C}, +, \cdot, <)$ is an ordered field (Rudin Definition 1.17 in [[ordered-field-and-order-props]]).
::::

::::step[Step 2: Establish 1 > 0 and -1 < 0]{cites="ordered-field-and-order-props,field-axioms-and-arithmetic-props"}
By field axiom (M4) in [[field-axioms-and-arithmetic-props]], the multiplicative identity satisfies $1 \neq 0$. Since $1 = 1^2$, Rudin Proposition 1.18(d) ([[ordered-field-and-order-props]]) implies
$$
1 > 0.
$$
By Rudin Proposition 1.18(a) (equivalently, adding $-1$ to both sides of $1 > 0$ using Definition 1.17(i)), we obtain
$$
-1 < 0.
$$
::::

::::step[Step 3: Deduce -1 > 0 from i^2 = -1]{cites="complex-field-and-modulus,ordered-field-and-order-props"}
In $\mathbb{C}$, the imaginary unit $i = (0, 1)$ satisfies $i \neq 0 = (0, 0)$ and, by Theorem 1.28 in [[complex-field-and-modulus]],
$$
i^2 = -1.
$$
Applying Rudin Proposition 1.18(d) to the nonzero element $i \in \mathbb{C}$ gives
$$
-1 = i^2 > 0.
$$

:::warrant[How does this contradiction appear directly from Definition 1.17 without citing Proposition 1.18?]
By trichotomy, either $i > 0$ or $i < 0$. If $i > 0$, Definition 1.17(ii) gives $-1 = i \cdot i > 0$. If $i < 0$, adding $-i$ via Definition 1.17(i) gives $0 < -i$, so Definition 1.17(ii) and Proposition 1.16(d) give $-1 = i^2 = (-i)^2 > 0$. In either case $-1 > 0$; adding $1$ to both sides of $-1 > 0$ via Definition 1.17(i) gives $0 > 1$, whereas $1 = 1^2 > 0$ by the same square argument (since $1 > 0$ or $-1 > 0$ forces $(-1)^2 = 1 > 0$). Thus both $0 < 1$ and $1 < 0$ hold.
:::
::::

::::step[Step 4: Reach a Contradiction with Trichotomy]{cites="ordered-set-and-least-upper-bound-property"}
Steps 2 and 3 give both $-1 < 0$ and $-1 > 0$, which contradicts the trichotomy axiom for an ordered set (Rudin Definition 1.5(i) in [[ordered-set-and-least-upper-bound-property]]). Therefore no order relation can turn $\mathbb{C}$ into an ordered field. $\blacksquare$
::::

:::::

:::example[Concrete Numerical Trace: Testing i and 1 + i]
Suppose $<$ were an ordered-field relation on $\mathbb{C}$. Plugging in $z = i$ and $z = 1 + i$ shows how every sign assignment collapses:
1. **Testing $z = i$:** By trichotomy, either $i > 0$ or $i < 0$. If $i > 0$, then $-1 = i \cdot i > 0$; adding $1$ gives $0 > 1$. If $i < 0$, then $-i > 0$, so $-1 = (-i)^2 > 0$ again forces $0 > 1$. Both branches contradict $1 = 1^2 > 0$.
2. **Testing $z = 1 + i$:** Since $1 + i \neq 0$, an ordered field must satisfy $(1 + i)^2 = 2i > 0$, hence $i > 0$. That immediately forces $-1 = i^2 > 0$ and $1 < 0$, contradicting $1 > 0$.
:::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Confusing ordered sets with ordered fields:** This exercise does *not* say that $\mathbb{C}$ cannot be ordered as a set. In fact, [[rudin-ch1-ex-09]] constructs a valid total order on $\mathbb{C}$ (the lexicographic order). What fails in $\mathbb{C}$ is *simultaneous* compatibility with field addition and multiplication (Definition 1.17).
2. **Assuming $1 > 0$ without justification:** In a general field, $1 > 0$ is not an axiom; it is a theorem deduced from $1 \neq 0$ and $1 = 1^2$ via Proposition 1.18(d).
3. **Forgetting to verify $i \neq 0$:** Proposition 1.18(d) requires $x \neq 0$; here $i = (0, 1) \neq (0, 0) = 0$ (or $i^2 = -1 \neq 0$ since $0^2 = 0$).
:::

:::remark[Big-Picture Insight & Connections]
By the Artin–Schreier theorem in field theory, a field $F$ can be made into an ordered field if and only if $F$ is *formally real*, meaning $-1$ cannot be written as a sum of squares in $F$. For $\mathbb{C}$, the obstruction is immediate because $-1 = i^2$ is already a single square. Consequently, complex analysis replaces order inequalities between complex numbers with inequalities on their real moduli $|z|$ ([[complex-field-and-modulus]]).
:::
