# CR-015 AI explanation source-row audit — 18 December 2026

## Scope and provenance

This audit checks five exact GPT-6 conversation-generated explanations for synthetic change request `CR-015` against the current dataset rows and the Track B rule text. The explanations are saved in `results/gpt6_manual_cr015_explanations.json` and were generated in the ChatGPT conversation, **not through TraceImpact's application adapter**. The application validator independently accepted all seven sample rows structurally; this document checks five sentences for factual support and correct row-local evidence.

Reviewer identity: OpenAI GPT-6 assistant, performing a source-by-source audit at the user's request. This is not represented as a candidate-authored or independent human sign-off. The candidate should be able to explain the checks during the review call.

Dataset SHA-256: `706679ff9b8d558cc7ea4ef85aeaaa5868f8d59852c40d2f7877ad1054b86725`

Change context: `CR-015` is `new supplier, same spec`; changed component `CMP-034` (`IC-1034`), class `chip`; current supplier `OmniParts`; proposed supplier `Helios Qualified Components`; specification unchanged.

## Five checked explanations

### 1. `ASM-001` — PASS

> ASM-001 is affected as an ancestor of directly used Sensor Board ASM-006; BOM-0020 traces the changed component CMP-034 into that board.

**Source rows checked**
- `BOM-0020`: assembly `ASM-006`, component `CMP-034`, reference designator `U14`, quantity `2`.
- `ASM-006`: parent is `ASM-003`.
- `ASM-003`: parent is `ASM-001`.
- `CMP-034`: part number `IC-1034`, class `chip`.

**Finding:** The affected path is `ASM-006 → ASM-003 → ASM-001`; the statement correctly identifies `ASM-001` as an ancestor. Both cited evidence IDs are in the result row's evidence allow-list.

### 2. `ASM-003` — PASS

> ASM-003 is affected because it is the parent of affected assembly ASM-006; BOM-0020 and CMP-034 identify the direct changed-part use.

**Source rows checked**
- `ASM-006.parent_assembly_id = ASM-003`.
- `BOM-0020` places `CMP-034` on `ASM-006`.
- `CMP-034` has part number `IC-1034` and class `chip`.

**Finding:** Correct parent relationship and direct component use. Cited IDs are in the result row's allow-list.

### 3. `ASM-006` — PASS

> ASM-006 is directly affected because BOM-0020 places changed component CMP-034 on the Sensor Board.

**Source rows checked**
- `BOM-0020`: assembly `ASM-006`, component `CMP-034`.
- `ASM-006.name = Sensor Board`.
- `CMP-034.part_number = IC-1034`.

**Finding:** Correct direct BOM use and assembly name. Both cited IDs are in the row's allow-list.

### 4. `TST-023` — PASS

> TST-023 is included because it applies to affected assembly ASM-006; BOM-0020 traces CMP-034 to that assembly.

**Source rows checked**
- `TST-023`: type `incoming inspection`, applies to `ASM-006`.
- `BOM-0020`: direct use of `CMP-034` on `ASM-006`.
- `CR-015`: supplier-change / same-spec request, for which incoming-inspection tests remain in scope.

**Finding:** Correct assembly link and permitted test type under the supplier-change rule. Cited IDs are in the row's allow-list.

### 5. `TST-028` — CONDITIONAL PASS

> TST-028 is included as an incoming-inspection test for the changed component class chip; CMP-034 is a chip and BOM-0020 traces it to affected assembly ASM-006.

**Source rows checked**
- `TST-028`: type `incoming inspection`, applies to component class `chip`, no assembly ID.
- `CMP-034`: class `chip`.
- `BOM-0020`: links `CMP-034` to affected assembly `ASM-006`.
- `CR-015`: supplier-change / same-spec, so only incoming-inspection tests are retained.

**Finding:** This matches the implementation's explicit assumption that a class-linked test applies where the changed class appears on an affected assembly path. The class-level `TST-028` record has no assembly foreign key; conclusion is conditional on the global class-scope interpretation and should be confirmed with the client.

## Summary

- Reasons checked: **5**
- Factual checks passed outright: **4**
- Conditional passes: **1** (`TST-028`, due to the class-scope assumption)
- Incorrect or unsupported statements found: **0**
- Evidence IDs outside each row's allow-list: **0**
- Engineering approval/equivalence claims: **0**

## Important limitation

This audit does **not** prove that the in-app LLM adapter works. The five reasons came from the ChatGPT conversation model, not from a successful live TraceImpact provider request. It is not candidate-authored semantic review.
