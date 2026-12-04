---
uid: MK-N7SZVD
kind: concept
subtype: type_concept
slug: deductive-validity-and-logical-form
status: canonical
schema_version: 2.0.0
lang: en
title_fa: اعتبار استنتاجی و صورت منطقی
title_en: Deductive Validity and Logical Form
aliases: []
slogan_fa: اعتبار استنتاجی و صورت منطقی
slogan_en: Deductive Validity and Logical Form
msc_primary: 03B05
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
- velleman-3e#Sec1.1:p8-10
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:06:36Z'
updated: '2026-12-03T20:06:36Z'
rel_requires:
- theory-foundations-to-topology
tags: []
---

:::abstract[Why form, not subject matter, decides validity]
Deductive reasoning draws a conclusion from premises. Velleman judges it by one standard: the conclusion may be false only if some premise is false too. Replacing statements by letters exposes the *form* of an argument, which is what makes it valid or invalid.
:::

---

## 1. Definition

:::definition[Valid argument]{#definition}
An argument consists of statements called :cloze[premises]{hint="assumed true"} and a conclusion. The argument is :cloze[valid]{hint="premises force conclusion"} if the premises cannot all be true without the conclusion being true as well.
:::

Velleman's example of an invalid argument: "Either the butler is guilty or the maid is guilty. Either the maid is guilty or the cook is guilty. Therefore, either the butler is guilty or the cook is guilty." If only the maid is guilty, both premises are true and the conclusion is false.

---

## 2. Logical form

Arguments 1 and 3 of Example 1.1.1 (rain or snow; work tomorrow or today) share the form (reading $\lor$, $\neg$, and $\therefore$ as *or*, *not*, and *therefore*):

$$
P \lor Q, \quad \neg Q, \quad \therefore\ P
$$

It is this form, not the subject matter, that makes them valid. Velleman's "framger widget" argument has the same form, so you can see it is valid without knowing what the words mean.

Replacing statements with letters has two advantages. It keeps us from being distracted by features that do not affect validity, and it shows which words (here *or* and *not*) matter.

---

## 3. Quick check

:::quick-check[Can an argument with true premises have a false conclusion and still be valid?]{answer="false"}
No. By definition, if all premises are true, a valid argument's conclusion must be true.
:::

Next: [[basic-logical-connectives]] introduces the symbols for the key words.
