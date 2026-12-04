---
uid: MK-YBAM4G
kind: visual_lab
subtype: geogebra_2d
slug: cantor-set-ternary-visual-lab
status: canonical
schema_version: 2.0.0
lang: en
title_fa: آزمایشگاه بصری مجموعهٔ کانتور و نمایش مبنای سه
title_en: Cantor Set Ternary Visual Lab
aliases: []
slogan_fa: نمایش تعاملی مراحل حذف ثلث میانی و ارتباط نقاط باقی‌مانده با نمایش سه‌تایی بدون رقم یک
slogan_en: Interactive visualization of middle-thirds removal and base-3 representations without digit 1
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: apply
bloom_knowledge: conceptual
dok: 2
visual_engine: geogebra
ggb_app: geometry
ggb_play_button: true
sources:
  - rudin-pma-3e#Sec2.44:p41-42
  - abbott-ua-2e#Sec3.1:p81-83
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_visualizes:
  - cantor-set-construction-and-properties
rel_requires:
  - cantor-set-construction-and-properties
tags:
  - cantor-set
  - ternary-expansion
  - visual-lab
  - geogebra
  - stage1-english
---

:::abstract[Lab Objective and POE Cycle]
This interactive GeoGebra lab visualizes the nested stages $E_0, E_1, E_2, E_3, E_4$ of [[cantor-set-construction-and-properties]] (Rudin 2.44, pp. 41–42). Stepping through the stage slider reveals how the interval count doubles ($2^n$) while each interval length shrinks by a third ($3^{-n}$), driving the total remaining length $(2/3)^n$ toward zero while preserving all endpoints.
:::

---

## 1. Predict

:::question[Predict Before Touching the Controls]
At stage $E_4$, how many disjoint closed intervals remain, what is the length of each individual interval, and what fraction of the original interval $[0, 1]$ is still covered? Does the point $x = 1/3$ ever disappear as $n$ increases?
:::

---

## 2. Observe

::::split{ratio="45:55" sticky="left"}
:::pane
Step through the five stages $E_0$ through $E_4$ and track the interval count $2^n$, individual length $3^{-n}$, and total length $(2/3)^n$:

1. Start at :param[Stage n = 0 (E0 = [0, 1])]{lab="cantor-lab" set="n=0"} — $1$ interval of length $1$ (total length $1$).
2. Advance to :param[Stage n = 1 (E1)]{lab="cantor-lab" set="n=1"} — removing $(1/3, 2/3)$ leaves $2$ intervals of length $1/3$ (total length $2/3$).
3. Advance to :param[Stage n = 2 (E2)]{lab="cantor-lab" set="n=2"} — $4$ intervals of length $1/9$ (total length $4/9$).
4. Advance to :param[Stage n = 3 (E3)]{lab="cantor-lab" set="n=3"} — $8$ intervals of length $1/27$ (total length $8/27$).
5. Advance to :param[Stage n = 4 (E4)]{lab="cantor-lab" set="n=4"} — $16$ intervals of length $1/81$ (total length $16/81 \approx 0.1975$). Notice that $E_n$ looks like two scaled copies of $E_{n-1}$ inside $[0, 1/3]$ and $[2/3, 1]$.
:::

:::pane
```geogebra
id: "cantor-lab"
appName: geometry
width: 800
height: 480
language: en
showToolBar: false
showAlgebraInput: false
showResetIcon: true
showZoomButtons: true
preventFocus: true

commands:
  - "n = Slider(0, 4, 1)"
  - "SetValue(n, 2)"
  - "L0 = {0}"
  - "L1 = {0, 2/3}"
  - "L2 = {0, 2/9, 6/9, 8/9}"
  - "L3 = {0, 2/27, 6/27, 8/27, 18/27, 20/27, 24/27, 26/27}"
  - "L4 = {0, 2/81, 6/81, 8/81, 18/81, 20/81, 24/81, 26/81, 54/81, 56/81, 60/81, 62/81, 72/81, 74/81, 78/81, 80/81}"
  - "E0 = Sequence(Segment((Element(L0, k), 4), (Element(L0, k) + 1, 4)), k, 1, 1)"
  - "E1 = Sequence(Segment((Element(L1, k), 3), (Element(L1, k) + 1/3, 3)), k, 1, 2)"
  - "E2 = Sequence(Segment((Element(L2, k), 2), (Element(L2, k) + 1/9, 2)), k, 1, 4)"
  - "E3 = Sequence(Segment((Element(L3, k), 1), (Element(L3, k) + 1/27, 1)), k, 1, 8)"
  - "E4 = Sequence(Segment((Element(L4, k), 0), (Element(L4, k) + 1/81, 0)), k, 1, 16)"
  - "SetColor(E0, \"#1e293b\")"
  - "SetColor(E1, \"#2563eb\")"
  - "SetColor(E2, \"#0284c7\")"
  - "SetColor(E3, \"#059669\")"
  - "SetColor(E4, \"#7c3aed\")"
  - "SetLineThickness(E0, 7)"
  - "SetLineThickness(E1, 7)"
  - "SetLineThickness(E2, 7)"
  - "SetLineThickness(E3, 7)"
  - "SetLineThickness(E4, 7)"
  - "SetConditionToShowObject(E1, n >= 1)"
  - "SetConditionToShowObject(E2, n >= 2)"
  - "SetConditionToShowObject(E3, n >= 3)"
  - "SetConditionToShowObject(E4, n >= 4)"
  - "ZoomIn(-0.08, -0.6, 1.08, 4.6)"

caption: 'Nested stages E0 through E4 of the Cantor middle-thirds construction stacked vertically'
explain:
  - 'Each row y = 4 - k displays the 2^k closed intervals of stage Ek, each of length 3^(-k).'
  - 'Every left endpoint in Lk has a base-3 expansion using only digits 0 and 2.'
  - 'Every endpoint created at stage k persists vertically through all later stages into the intersection P.'
```
:::
::::

---

## 3. Explain

:::success[Mathematical Explanation]{foldable}
At stage $n$, the surviving set $E_n$ consists of $2^n$ closed intervals of length $3^{-n}$, so its total length is $(2/3)^n \to 0$ and no open segment of length greater than $3^{-n}$ fits inside $E_n$. Yet every endpoint of $E_n$ lies on the boundary of a removed open middle third and is never deleted in any later stage; these endpoints accumulate at every point of $P = \bigcap_{n=1}^\infty E_n$, making $P$ compact, perfect, and uncountable ([[cantor-set-construction-and-properties]]).
:::
