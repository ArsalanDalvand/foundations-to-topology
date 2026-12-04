# Baby Rudin Chapters 3–11 Expansion Blueprint (`_pipeline/`)

This blueprint standardizes every future Rudin chapter (`Ch 3` through `Ch 11`) on the exact Gold Standard established in `ch07` and `ch08`.

---

## 1. Standalone Book Integration (`course.yaml`)

Every Rudin chapter resides inside `en/<ch-dir>/` and `fa/<ch-dir>/` with:
- `book_slug: baby-rudin`
- `book_title_fa: "اصول آنالیز ریاضی (والتر رودین)"`
- `book_title_en: "Principles of Mathematical Analysis (Rudin)"`
- `book_entry: rudin-overview`
- Chapter `handout: <ch-dir>-handout`
- Thematic `groups:` separating:
  1. Theory subsections (each spanning 5–12 Rudin sections, prefixed verbatim in `title_fa`/`title_en`, e.g. `3.1–3.14 — ...`)
  2. `exam-prep` (`cheatsheet-and-counterexamples` + `mock-midterm-exam`)
  3. `exercises` (`exercises-hub` + 100% solved `rudin-ch<N>-ex-01..K`)

Note: Never append `-en` inside `en/course.yaml`; `_scan_course_vault()` in `backend/app/manage.py` appends `-en` automatically when `lang: "en"`.

---

## 2. Mandatory Deliverables Per Rudin Chapter

| Asset Kind | Subtype | Naming Pattern | Requirements |
| --- | --- | --- | --- |
| Chapter Handout | `collection / chapter_handout` | `<ch-dir>-handout.md` | Linear chapter story linking theory, labs, exam kit, and PDF downloads |
| Theory Atoms | `concept`, `assertion`, `proof`, `pitfall` | Semantic slug + Rudin number prefix in title | Embedded proofs (`![[proof-...]]`) with `rel_proves` set on proof nodes so `NotePager` skips standalone proof files cleanly |
| Canonical Examples | `example / canonical` | `rudin-ch<N>-examples-*.md` | Every numbered Rudin textbook example verified in table + edge notes |
| Visual Lab (min 1) | `visual_lab / geogebra_2d` | `*-visual-lab.md` | Identical GeoGebra `commands` length & `id` in EN and FA + `:param` POE cycle |
| Exam Cheatsheet & Counterexamples | `collection / index_hub` | `<ch-id>-exam-cheatsheet-and-counterexamples.md` | Mermaid implication graph + summary matrix + 10–12 golden counterexamples |
| Mock Exam | `collection / problem_set` | `<ch-id>-mock-midterm-exam.md` | 6 ` ```quiz ` CBM blocks (single-quoted LaTeX `'...'`, 1 `correct: true`) + 6 T/F + 2 proofs |
| Complete Solved Exercises | `collection / problem_set` + `problem` | `<ch-id>-rudin-ch<N>-exercises-hub.md` + `rudin-ch<N>-ex-XX.md` | 100% of chapter exercises solved with Socratic hints, warrant proofs, and pitfalls; linked from milestone theory `:::tip[Exercises Solvable Up to This Point]` boxes |

---

## 3. Quality, Parity, and UID Gate Before Commit

1. Generate disjoint Crockford Base32 UIDs (`^MK-[0-9A-HJKMNP-TV-Z]{6}$`) checked against `en/`.
2. Author `status: canonical` on verified bilingual notes; never emit Persian characters in `$...$`, `STY-001` handwaving phrases, or emojis.
3. Keep display equations `<= 110` chars per line (`MATH-005`) and use `\lvert x \rvert` inside GFM tables.
4. Sync `source_hash` on every `fa/` translation from `body_sha256_12(en_body)` and require:
   - `python3 _pipeline/check_bilingual_parity.py` -> `0 errors, 0 warnings`
   - `./scripts/garden lint <vault>/en --no-cache` and `.../fa --no-cache` -> `0 errors, 0 warnings`
   - `./scripts/garden export-tex <vault>/en --compile` and `.../fa --compile` -> clean PDF build.
5. Re-import both vaults into DB without `--book` using `--update` (`conflicts == 0`), rebuild `frontend/`, and run Playwright E2E tests.
