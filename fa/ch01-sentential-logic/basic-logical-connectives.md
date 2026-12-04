---
uid: MK-72N49E
kind: concept
subtype: type_concept
slug: basic-logical-connectives
status: canonical
schema_version: 2.0.0
lang: "fa"
translation_role: "translation"
translation_status: "synced"
source_lang: "en"
source_hash: "sha256:eadfcd897d3c"
translators:
  - "process:ai-translator/2.0"
title_fa: رابط‌های منطقی پایه
title_en: Basic Logical Connectives
aliases:
  - رابط‌های منطقی
  - عطف و فصل و نقیض
slogan_fa: نمادهای منطقی برای ترکیب گزاره‌ها و خوانش صورت منطقی آن‌ها
slogan_en: Basic Logical Connectives
msc_primary: '03B05'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
  - velleman-3e#Sec1.1:p10-14
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:06:37Z'
updated: '2026-12-03T20:06:37Z'
rel_requires:
  - deductive-validity-and-logical-form
tags:
  - منطق_گزاره‌ای
  - رابط_منطقی
---

:::abstract[نمادهایی برای ترکیب گزاره‌ها]
برای تحلیل استدلال‌ها، گزاره‌های بی‌ابهامی را که یا درست‌اند یا نادرست با حروف نمایش می‌دهیم و واژگانی را که آن‌ها را ترکیب می‌کنند با نمادهای رابط منطقی (logical connective) نشان می‌دهیم. خواندن صورت منطقی یک گزاره نیازمند توجه به معنای آن است، نه ترجمهٔ واژه‌به‌واژه.
:::

---

## ۱. تعریف

:::definition[نمادهای رابط منطقی]{#definition}
برای گزاره‌های $P$ و $Q$، نمادهای $\lor$، $\land$ و $\neg$ به‌ترتیب نمایندهٔ واژگان *یا*، *و* و *نه* هستند. گزارهٔ $P \lor Q$ برابر با :cloze[فصل]{hint="رابط یا"} $P$ و $Q$ (disjunction)، گزارهٔ $P \land Q$ برابر با :cloze[عطف]{hint="رابط و"} آن‌ها (conjunction)، و $\neg P$ برابر با :cloze[نقیض]{hint="رابط نفی"} $P$ (negation) است.
:::

نماد $\neg$ تنها بر گزاره‌ای اعمال می‌شود که بلافاصله پس از آن می‌آید؛ بنابراین $\neg P \land Q$ به معنای $(\neg P) \land Q$ است، نه $\neg(P \land Q)$.

---

## ۲. تحلیل صورت منطقی

در مثال ۱.۱.۲(۳) ولمن چنین آمده است: «یا بیل سر کار است و جین نیست، یا جین سر کار است و بیل نیست.» اگر $B$ نشانهٔ «بیل سر کار است» و $J$ نشانهٔ «جین سر کار است» باشد، صورت منطقی این گزاره چنین است:

$$
(B \land \neg J) \lor (J \land \neg B)
$$

پرانتزها به‌روشنی و بدون ابهام مشخص می‌کنند که کدام گزاره‌ها با یکدیگر ترکیب شده‌اند.

---

## ۳. واژگان در برابر نمادها

* نمادهای منطقی با هر کاربرد روزمرهٔ واژگان مطابقت ندارند: در جملهٔ «جان و بیل دوست هستند»، واژهٔ *و* دو گزاره را به هم پیوند نمی‌دهد.
* نمادهای $\land$ و $\lor$ میان دو گزاره قرار می‌گیرند، اما $\neg$ پیش از یک گزاره می‌آید. رشته‌هایی مانند $P \neg \land Q$ فرمول خوش‌ساخت نیستند.
* واژهٔ *اما* اغلب همان معنای *و* را دارد. در مقابل، جملهٔ «باران و برف تنها دو احتمال موجود هستند» در واقع یک ترکیب فصلی را بیان می‌کند.
* منطق در دل نمادگذاری ریاضی نیز پنهان است: $3 \le \pi$ به معنای $(3 < \pi) \lor (3 = \pi)$ است و $3 \le \pi < 4$ به معنای $[(3 < \pi) \lor (3 = \pi)] \land (\pi < 4)$.

:::quick-check[آیا در جمله «جان و بیل دوست هستند» از ترکیب عطفی میان دو گزاره استفاده شده است؟]{answer="false"}
خیر. در اینجا واژهٔ *و* دو اسم را به هم پیوند می‌دهد نه دو گزاره را؛ بنابراین نمی‌توان آن را با نماد $\land$ نمایش داد (ولمن، ص ۱۲).
:::

گام بعد: [[truth-tables-and-tautologies|جدول‌های ارزش و همان‌گوها]].
