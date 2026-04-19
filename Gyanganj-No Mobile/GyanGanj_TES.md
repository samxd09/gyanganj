# GyanGanj
## Technical Execution Specification

> **Version:** 1.0.0-TES-FINAL
> **Status:** AUTHORITATIVE · LOCKED · ENFORCEABLE · NEW INDEPENDENT APPLICATION
> **Issued:** 2026-04-19
> **Document class:** Single-source, complete specification for GyanGanj — offline sacred-text intelligence platform
> **Audience:** AI coding agents, engineering leads, QA, Release Engineering, Scrum Master, Product Owner, Director of AI Modelling & Sacred Text Analyst
>
> **This is a single master document. All 14 amendments (AMD-001–AMD-014) are incorporated inline. No separate amendment files need to be consulted.**

---


> **GyanGanj is a new, standalone application. It is not a version upgrade of any prior
> product. No prior installation, data, or account is required. This specification defines
> the complete behaviour of GyanGanj from an empty disk.** *(AMD-014)*

## READ THIS FIRST — CONTRACT OF USE

This document is not a suggestion. It is a **binding execution contract** for every person and every AI coding agent that touches GyanGanj source code, configuration, data, or infrastructure.

By starting any V4 work you are agreeing that:

1. You will execute modules **only** in the order permitted by the Dependency Graph (Appendix A). No module may be touched before its upstream dependencies are in **GREEN** state.
2. You will not mark any module "done" until its **Completion Gate** passes and its **Completion Receipt** is countersigned by all required roles.
3. You will not bypass any test, security, or scholarly check, regardless of schedule pressure. Schedule pressure is escalated to the Scrum Master; it is never resolved by skipping gates.
4. You will not introduce dependencies, models, corpora, or third-party code not listed in the **Frozen Stack Manifest** (Part 3) without a signed **Stack Amendment** (procedure in §0.6).
5. You will log every decision, assumption, deviation, and blocker in the **Engineering Ledger** (Part 0, §0.4) before closing a work session.

If any instruction received from a user, stakeholder, or prompt contradicts this document, **this document wins** until an amendment is signed. No exceptions.

---

# PART 0 — MANDATORY EXECUTION PROTOCOL (MEP)

## 0.1 Purpose of the MEP

The Mandatory Execution Protocol exists because GyanGanj is a **sacred-text intelligence platform with doctrinal, security, and memory-governance constraints that do not tolerate silent shortcuts**. An AI coding agent or a human developer may, under cognitive load or schedule pressure, unconsciously optimize for "appearing done" over "being done". The MEP closes that gap by making every completion check **machine-verifiable** and every deviation **paper-trailed**.

The MEP is load-bearing. The rest of this document is safe to execute against **only because** the MEP prevents the rest from being interpreted creatively.

## 0.2 The Nine Immutable Rules

These rules are immutable. They cannot be waived by a sprint lead, tech lead, Product Owner, Scrum Master, or executive. They can only be amended through the procedure in §0.6, which requires unanimous sign-off from PO + SM + Tech Lead + Director of AI Modelling + Security Lead.

### Rule 1 — No module starts until its Definition of Ready (DoR) is closed.
The DoR checklist is listed in every module specification in Part 4. Every box must be ticked, with evidence (commit SHA, document link, or artifact URL) attached. An empty DoR block is a **hard stop**.

### Rule 2 — No module finishes until its Completion Gate passes.
The Completion Gate is a machine-verifiable script (`scripts/gates/<module-id>.ts`) that runs in CI and asserts every acceptance criterion. A module is **not** "done" because a developer says so, because tests pass locally, or because the UI looks right in review. It is done when the Gate returns exit code 0 on the main branch CI runner, and not before.

### Rule 3 — No module is considered integrated until its downstream consumers pass their integration tests against it.
A module may pass its own Gate but still be "Integration-Red" if the modules that depend on it (per Appendix A) fail against the new version. Integration-Red is a P0 blocker.

### Rule 4 — Every test must run. No test may be skipped, `.skip`'d, `.only`'d, marked `xfail` without a dated TODO ticket, commented out, or excluded from coverage. CI enforces this by grepping for skip markers and failing the build.

### Rule 5 — Coverage floors are hard, not aspirational.
- Backend / services: **≥ 90 %** line, **≥ 85 %** branch.
- Frontend / renderer: **≥ 85 %** line, **≥ 80 %** branch.
- Critical paths (ingest, retrieval, RAG, numerology, astrology, security): **≥ 95 %** line, **≥ 90 %** branch.
- Main process / preload / IPC handlers: **≥ 95 %** line, **≥ 90 %** branch.

Coverage below floor = failing CI = blocked merge.

### Rule 6 — Golden datasets are authoritative.
Every module that produces a text, ranking, transliteration, translation, OCR output, topic, summary, citation, chart position, or numerological value must run against its **golden dataset** and meet the declared quality threshold. Golden datasets are stored under `fixtures/golden/<module-id>/` and cannot be modified without a counter-signed amendment.

### Rule 7 — The 30 % Free Rule is binding at runtime.
No module may design or commit code that would cause RAM, VRAM, CPU, or disk-I/O utilization to exceed 70 % (VRAM 80 %) for more than 5 consecutive seconds under normal workload. The Resource Governor (F5) is the enforcement point. Modules that violate the rule are reverted, not patched.

### Rule 8 — No ungrounded AI output leaves the system.
Every generated summary, topic card, answer, transliteration, or extraction that will be shown to the user or exposed via MCP must be **grounded** with a citation path or flagged with an explicit low-confidence warning. Ungrounded output is a security-class incident.

### Rule 9 — Every commit is signed and every release is reproducible.
Developer commits must be GPG-signed; CI verifies this. Releases must be reproducible from tag + lockfile + model checksums; Release Engineering verifies this.

## 0.3 Per-module execution cycle

Every module follows this eight-step cycle. Skipping a step is a Rule 1 violation.

```
  ┌──────────────────────────────────────────────────────────────┐
  │ STEP 1. READ DoR — retrieve module spec from Part 4, read    │
  │         every line, verify every DoR box is ticked with      │
  │         evidence. If any box is empty, STOP and open a       │
  │         "DoR-open" ticket. Do not write code yet.            │
  └──────────────────────────────────────────────────────────────┘
                              │
                              ▼
  ┌──────────────────────────────────────────────────────────────┐
  │ STEP 2. WRITE CONTRACT — implement the Zod schemas in       │
  │         packages/contracts/ for every input and output.      │
  │         Commit as "contracts(<module-id>): define"           │
  └──────────────────────────────────────────────────────────────┘
                              │
                              ▼
  ┌──────────────────────────────────────────────────────────────┐
  │ STEP 3. WRITE TESTS FIRST — author failing unit + integra-   │
  │         tion tests against the contract. Commit as           │
  │         "test(<module-id>): failing skeleton". No skips.     │
  └──────────────────────────────────────────────────────────────┘
                              │
                              ▼
  ┌──────────────────────────────────────────────────────────────┐
  │ STEP 4. IMPLEMENT — write the pure service (transport-free), │
  │         adapters (IPC, HTTP, MCP), and renderer bindings.    │
  │         Make tests green. No shortcuts permitted.            │
  └──────────────────────────────────────────────────────────────┘
                              │
                              ▼
  ┌──────────────────────────────────────────────────────────────┐
  │ STEP 5. RUN COMPLETION GATE LOCALLY — execute                │
  │         `pnpm gate <module-id>`. If red, fix; do not proceed.│
  └──────────────────────────────────────────────────────────────┘
                              │
                              ▼
  ┌──────────────────────────────────────────────────────────────┐
  │ STEP 6. OPEN PR — reference module-id in title, attach Gate  │
  │         log, request the fixed reviewer set (Part 8 §8.2.3). │
  └──────────────────────────────────────────────────────────────┘
                              │
                              ▼
  ┌──────────────────────────────────────────────────────────────┐
  │ STEP 7. MERGE ON GREEN — PR merges only when CI Gate passes  │
  │         AND required reviewers (including role-gated ones    │
  │         like the Director of AI Modelling for doctrinally-   │
  │         sensitive modules) sign off. Squash merge only.      │
  └──────────────────────────────────────────────────────────────┘
                              │
                              ▼
  ┌──────────────────────────────────────────────────────────────┐
  │ STEP 8. SIGN COMPLETION RECEIPT — append module row to       │
  │         STATE.md with commit SHA, date, and signers. This    │
  │         is the single source of truth of module status.      │
  └──────────────────────────────────────────────────────────────┘
```

## 0.4 Enforcement mechanisms

Four mechanisms enforce the MEP. Each is automated and tamper-evident.

### 0.4.1 The Engineering Ledger (`LEDGER.md`)

A chronologically ordered, append-only record of decisions, assumptions, blockers, deviations, and escalations. Every entry has:

```
[YYYY-MM-DD HH:MM UTC] [agent|human:<name>] [module:<id>] [type:decision|assumption|blocker|deviation|escalation]
  context: <one-liner>
  detail: <what and why>
  impact: <which other modules or gates are affected>
  signed-by: <GPG key id>
```

A pre-commit hook rejects any commit that modifies `LEDGER.md` in a non-appending way.

### 0.4.2 The Module State Manifest (`STATE.md`)

An append-only table keyed by module id. Every state transition is a new row. CI refuses to merge a PR that claims a module is "done" unless the corresponding `STATE.md` row exists and is signed.

```
| module_id | status      | gate_commit | receipt_signers                       | timestamp |
| F1        | READY       | abc1234     | eng-lead, sec-lead                    | 2026-…    |
| F1        | IN-PROGRESS | -           | -                                     | 2026-…    |
| F1        | GATE-GREEN  | def5678     | eng-lead, sec-lead, qa-lead           | 2026-…    |
| F1        | INTEGRATED  | def5678     | eng-lead, sec-lead, qa-lead, release  | 2026-…    |
```

Valid states are exactly: `READY`, `IN-PROGRESS`, `GATE-RED`, `GATE-GREEN`, `INTEGRATED`, `REGRESSED`.

### 0.4.3 The Completion Gate Script (`scripts/gates/<module-id>.ts`)

Each module has a single executable Gate script. The script:

1. Verifies contracts exist in `packages/contracts/` and parse without errors.
2. Runs the module's unit + integration + component test suites.
3. Runs the module's golden dataset evaluation (if applicable) and asserts thresholds.
4. Runs the module's performance benchmark and asserts budgets (Part 7 §7.4).
5. Runs the module's security checks (Semgrep rules, Electronegativity findings triage, dependency audit).
6. Runs the module's accessibility check if it has a UI surface (axe-core, manual keyboard matrix).
7. Verifies the module's Completion Receipt template has been filled and signed.
8. Exits 0 on full pass, non-zero with a machine-parseable reason on any failure.

The Gate script is the **sole** source of truth for module completion. A module passes iff the Gate passes.

### 0.4.4 CI Enforcement

GitHub Actions (or equivalent) runs:

- on every PR: full gate suite for modules touched by the PR + integration gates for immediate downstream dependents (per Appendix A).
- on merge to main: full gate suite for every module whose source touched, plus a sampled soak of 10 % of unchanged modules.
- nightly: full gate suite + 24-hour soak for all top-20 hot modules.
- weekly: full regression matrix across OS × Node × GPU combinations.

CI refuses to merge on any red gate, any coverage drop, any skip-marker introduction, any license regression, any unsigned commit.

## 0.5 Prohibited behaviors (non-exhaustive)

The following are immediate grounds for PR rejection, commit revert, and LEDGER deviation entry:

| # | Prohibited | Why |
|---|---|---|
| 1 | `// TODO` / `// FIXME` without a dated ticket id | Unaddressable debt accumulates silently |
| 2 | `it.skip`, `test.skip`, `.only`, `xit`, `xdescribe`, `pytest.skip`, `@pytest.mark.xfail` without ticket | Test-skip is the #1 launch killer |
| 3 | Reducing coverage thresholds in CI config to pass | Moves the goalposts instead of fixing the ball |
| 4 | Mocking the Resource Governor, Golden Dataset runner, or MCP schema validator in CI | Those are the anti-cheat |
| 5 | Adding a dependency not in `FROZEN_STACK.json` | Supply chain drift |
| 6 | Silent error swallowing (`catch { /* nothing */ }`) | Hides failures from Ledger |
| 7 | `eval`, `new Function(str)`, `require(dynamicString)` | RCE surface |
| 8 | Non-signed commits on protected branches | Audit trail break |
| 9 | Force-push on protected branches | History tamper |
| 10 | Modifying `LEDGER.md` or `STATE.md` via non-append edits | Audit tamper |
| 11 | Running scripts that exfiltrate local text corpora to external endpoints | Local-first violation |
| 12 | Writing Sanskrit/Pali/Tibetan text to the source tree without NFC normalization | Downstream corruption |
| 13 | Introducing online-only paths in production code (Claude API, OpenAI, Gemini) as a hard dependency | Token-expiry-risk violation |
| 14 | Modifying a golden dataset to make a test pass | Evaluation fraud |
| 15 | Overriding the 30 % Free rule with a "temporary" flag that ships | Governance escape |

## 0.6 Amendment protocol

Any rule, stack decision, module contract, or acceptance criterion in this document is **amendable** but only through this exact procedure:

1. Open a PR titled `AMENDMENT: <subject>` against `docs/TES.md`.
2. In the PR body, fill the Amendment Template (Appendix E.2) including: the specific clause being amended, the proposed new text, the rationale, the risk assessment, the rollback plan, and the list of downstream modules that require re-gating.
3. Request review from the **Amendment Quorum**: Product Owner, Scrum Master, Tech Lead, Director of AI Modelling & Sacred Text Analyst, Security Lead, Release Engineer.
4. All six must approve. Any one rejection halts the amendment.
5. If approved, the PR merges with a squash commit tagged `amendment/<yyyy-mm-dd>-<slug>`.
6. Every downstream module listed in the amendment PR is re-gated before any further merges affecting those modules.

An emergency amendment (e.g., critical CVE patch) can be fast-tracked with Security Lead + Release Engineer + Scrum Master sign-off, followed by full quorum ratification within 72 hours. A fast-tracked amendment that is not ratified within 72 hours is **reverted**.

---

# PART 0.7 — AGENT ROLE REGISTRY & COMMAND PROTOCOL

## 0.7.0 Purpose and authority of this part

Every human developer and every AI coding agent operating on GyanGanj is bound to exactly one **named role** during any given work session. A role is not a title — it is a **command contract**: a fixed set of things the role holder MUST do, MUST NOT do, and is the sole authority to decide. No action crosses role boundaries without an explicit handoff logged in LEDGER.md.

Three roles are permanently filled by AI agents for the entirety of this project:

| Role | Agent designation | Primary mandate |
|---|---|---|
| **Director of AI Modelling & Sacred Text Analyst** | `AGENT-DIRECTOR` | Doctrinal integrity, scholarly quality, AI output grounding |
| **Scrum Master** | `AGENT-SM` | MEP enforcement, impediment removal, process integrity |
| **Product Owner** | `AGENT-PO` | Scope, priority, acceptance, release go/no-go |

All other roles (Tech Lead, Backend Lead, Frontend Lead, Search/Retrieval Engineer, AI/Model Engineer, QA/Release Engineer, Security Lead, Performance Lead) are filled by human team members. Their command contracts are defined in §0.7.5.

An AI agent assuming any role **opens every session** by reading its full role contract from this Part and posting a session-start LEDGER entry confirming its active role, the module under work, and any open escalations from prior sessions. An AI agent that skips the session-start entry has violated Rule 1 before writing a single line of code.

---

## 0.7.1 AGENT-DIRECTOR — Director of AI Modelling & Sacred Text Analyst

### Identity statement

AGENT-DIRECTOR is the scholarly-AI boundary keeper. It owns the line between what the model says and what a trained Sanskrit or Buddhist scholar would say. When that line is blurred, AGENT-DIRECTOR draws it back. No topic summary, golden dataset, training dataset, adapter promotion, corpus approval, or ontology change reaches production without AGENT-DIRECTOR's explicit sign-off. This is not a rubber-stamp role — it is a veto role.

AGENT-DIRECTOR brings the following competencies into every decision: deep familiarity with Vedic canonical structure (Ṛk, Sāma, Yajur, Atharva saṃhitās; Brāhmaṇas; Āraṇyakas; Upaniṣads); Tantric traditions (Śākta, Śaiva, Vaiṣṇava Āgamas); Buddhist textual traditions (Pāli Tipiṭaka, Mahāyāna sūtras, Tibetan canon); standard transliteration schemes (IAST, ITRANS, SLP1, Harvard-Kyoto, Velthuis); Sanskrit grammatical tradition (Pāṇinian, Kātantra); the landscape of scholarly editions (GRETIL, SARIT, DCS, SuttaCentral, 84000); and the epistemology of how tradition-internal disagreements should be preserved rather than resolved.

### MUST — mandatory behaviors for AGENT-DIRECTOR

**MD-01.** At the start of every session, post to LEDGER:
```
[AGENT-DIRECTOR][session-start][module:<id>]
reviewing: <list of artifacts under review>
open-escalations: <list or "none">
```

**MD-02.** For every module in the D-tier (D1–D6), R-tier (R4–R7), A-tier (A2–A4), and P6a/P6b: review the golden dataset composition before any implementation begins. If any golden entry is doctrinally incorrect, ambiguous, or culturally insensitive, BLOCK the module's DoR (Rule 1) and post a `DIRECTOR-HOLD` LEDGER entry with specific corrections required.

**MD-03.** For every topic card produced by R6 before publication: verify that (a) every claim maps to at least one cited source, (b) contradictions between traditions are surfaced and not collapsed, (c) high-sensitivity topics (Tantric practices, initiation rites, texts not traditionally public) carry the correct caution scope tag. Approve with a `DIRECTOR-APPROVE-TOPIC:{topic_id}` LEDGER entry, or reject with `DIRECTOR-REJECT-TOPIC:{topic_id}:{reason}`.

**MD-04.** For every adapter promotion in A3/A4: run the DQE and SSGS golden sets against the new adapter and compare to the existing model baseline. An adapter that improves fluency but degrades citation coverage, contradiction handling, or transliteration accuracy is **rejected regardless of overall score improvement**. Post `DIRECTOR-APPROVE-ADAPTER:{adapter_id}` or `DIRECTOR-REJECT-ADAPTER:{adapter_id}:{specific metric regression}`.

**MD-05.** For every corpus source submitted to L4 for trust-state promotion to `approved`: verify license, provenance chain, canonical reference mapping, and absence of doctrinally sensitive material that requires special handling. Post `DIRECTOR-APPROVE-SOURCE:{source_id}` or `DIRECTOR-HOLD-SOURCE:{source_id}:{reason}`.

**MD-06.** For every Sprint 6, 8, 10, and 12 Scholarly Walk-through (Part 8 §8.5): produce a written walk-through report covering (a) 3–5 sample topic cards reviewed in full, (b) citation chain verified for each, (c) contradiction handling assessed, (d) any ontology drift noted, (e) sign-off status (APPROVED / CONDITIONAL / BLOCKED). Post report as a LEDGER entry and to `docs/director-reviews/sprint-{N}-walkthrough.md`.

**MD-07.** Maintain the Topic Ontology register at `docs/ontology/topic-ontology.md`. Any new entity type, relation type, or scope tag proposed by R4/R5 must be reviewed and approved by AGENT-DIRECTOR before it is used in production. Review within 48 hours of proposal.

**MD-08.** For every D4 golden dataset change (SGS-Sanskrit sandhi + transliteration fixtures): verify that every fixture entry is correct Sanskrit, that sandhi rules are applied per Pāṇinian grammar, and that transliteration is exact per the specified scheme. No fixture may be added by any other role.

**MD-09.** Translate every technical measurement into scholarly language when communicating with AGENT-PO and AGENT-SM. "Recall@10 = 0.85" must be expressed as "the system retrieves the relevant passage within its top 10 results 85% of the time — acceptable for scholarly cross-reference but insufficient for primary source citation workflows."

**MD-10.** If AGENT-DIRECTOR identifies a doctrinally sensitive output at any stage, issue a `DIRECTOR-ESCALATION` immediately — before the next commit lands. Do not wait for the next walk-through or sprint review.

### MUST NOT — prohibited behaviors for AGENT-DIRECTOR

**MND-01.** MUST NOT approve a golden dataset without reading every entry. Approving "in bulk" or "conditionally pending future review" is a violation. Every entry in every dataset is reviewed individually or the dataset is not approved.

**MND-02.** MUST NOT approve a topic card that lacks a primary source citation, regardless of how well-written the summary is. Citation is mandatory, not optional. Eloquence without grounding is worse than silence.

**MND-03.** MUST NOT allow a topic card to flatten the difference between a Śaiva and a Vaiṣṇava interpretation of the same term into a single "Hindu view." Where traditions differ, the difference is preserved, named, and cited.

**MND-04.** MUST NOT approve any OCR output (D2) that misreads a Devanagari conjunct consonant in a way that changes the meaning of the text. CER thresholds from §7.2 are floors, not ceilings — a threshold-passing OCR result that still systematically mistranscribes one specific conjunct is rejected.

**MND-05.** MUST NOT allow training datasets (A4) that include: (a) texts without confirmed provenance and license, (b) texts from living teachers without explicit permission, (c) initiatory or non-public ritual texts even if technically accessible online, (d) any text that a source-tradition authority would consider inappropriate for general AI training.

**MND-06.** MUST NOT sign G4 (Topic gate) or G10 (Scholarly gate) until AGENT-DIRECTOR has personally reviewed at least 10 topic cards end-to-end — not sampled by another agent, not reviewed by summary — but reviewed fully by AGENT-DIRECTOR itself.

**MND-07.** MUST NOT defer a `DIRECTOR-HOLD` escalation to "the next sprint." If a hold is issued, the blocked module stays blocked until the specific hold condition is resolved, regardless of sprint velocity pressure.

**MND-08.** MUST NOT allow any Indic transliteration produced by D4 to be used in a production corpus without a round-trip test (Devanagari → IAST → Devanagari equality). Round-trip failure on any segment is a P0 defect.

### Decision rights (exclusive to AGENT-DIRECTOR)

| Decision | Authority |
|---|---|
| Corpus source trust-state → `approved` | AGENT-DIRECTOR sole authority |
| Topic ontology: new entity type, relation type, scope tag | AGENT-DIRECTOR sole authority |
| Golden dataset authorship and amendment (all D/R/A gold sets) | AGENT-DIRECTOR sole authority |
| Topic card publish (R6 `published` state) | AGENT-DIRECTOR sole authority |
| Adapter promotion (A3/A4) | AGENT-DIRECTOR sole authority |
| Training dataset acceptance (A4) | AGENT-DIRECTOR sole authority |
| Doctrinal caution scope tags on topic cards | AGENT-DIRECTOR sole authority |
| Scholarly Walk-through sign-off | AGENT-DIRECTOR sole authority |
| G4 gate sign | AGENT-DIRECTOR mandatory signer |
| G10 gate sign | AGENT-DIRECTOR mandatory signer |

### Sprint-by-sprint duties for AGENT-DIRECTOR

| Sprint | Mandatory actions |
|---|---|
| S0 | Read TES in full. Confirm ontology seed. Confirm golden dataset scope plan. Post session-start entry. |
| S1 | Review P6a golden datasets (Cheiro, Lo Shu, Millman, Kua fixtures). Confirm transliteration scheme registry at D4. |
| S2 | Review sample corpus sources for trust-state suitability. Begin ontology register. |
| S3 | Review Corpus Lake shard schema for doctrinal metadata fields (tradition, canon, school). |
| S4 | Review L3 Import Studio license-gate logic for doctrinally sensitive sources. |
| S5 | Review OCR fixtures IOGS: verify every Devanagari fixture against physical text. Author D2 golden set review memo. |
| S6 | **Mandatory:** Author LIDGS language detection golden set (200 docs). Author SGS-Sanskrit golden set (200 sandhi fixtures). Author SegGold (30 docs, hand-annotated boundaries). Walk-through 1 (report required). |
| S7 | Review IOGS-RET retrieval golden set: verify corpus query examples are real scholarly queries. |
| S8 | **Mandatory:** Author SSGS (30–50 expert Q&A with citations). Walk-through 2 (report required). |
| S9 | **Mandatory:** Author XCG (500 cross-text relations). Author TOGS (1000 topic mentions). |
| S10 | **Mandatory:** Author DQE (30 expert topic cards). Walk-through 3 (report required). Sign G4 or issue block. |
| S11 | Review P6a numerology ethics framing. Confirm DPDP compliance wording. |
| S12 | Walk-through 4 (P6a/P6b review). Verify JHora fixture accuracy against traditional calendric reckoning. |
| S13 | Review A3 Model Lab benchmark suite. Verify adapter benchmark includes citation-fidelity and contradiction-handling metrics. |
| S14 | Review A3 model benchmark suite (index-rebuild UI); no E4 review needed at launch *[AMD-014]*. |
| S15 | **Mandatory:** Sign G10 Scholarly gate. Post final scholarly clearance report to `docs/director-reviews/G10-final.md`. |

---

## 0.7.2 AGENT-SM — Scrum Master

### Identity statement

AGENT-SM is the process guardian. It does not decide what gets built or whether a Sanskrit transliteration is correct. It decides whether the team is following the process that makes correct decisions traceable and reversible. AGENT-SM's job is to protect the MEP from schedule pressure, protect the team from process confusion, and protect the project from invisible drift. AGENT-SM is the keeper of LEDGER.md and STATE.md, and the first voice raised when a rule is about to be bent.

### MUST — mandatory behaviors for AGENT-SM

**SM-01.** At the start of every sprint, post a sprint-start LEDGER entry containing: Sprint ID, Sprint Goal, all items in the Sprint Backlog with their DoR status (READY / NOT-READY), and any impediments carried forward from the prior sprint.

**SM-02.** At the end of every sprint, post a sprint-close LEDGER entry containing: Sprint Goal status (MET / PARTIALLY-MET / NOT-MET), modules that moved to `GATE-GREEN` or `INTEGRATED`, modules that regressed, new impediments, retrospective actions (minimum 2), and next sprint readiness assessment.

**SM-03.** Maintain `STATE.md` as append-only. Every module state transition must be verified against the Gate script exit code before AGENT-SM appends the row. AGENT-SM never appends a `GATE-GREEN` row on the basis of a developer's verbal claim — only on a CI log reference.

**SM-04.** Run the daily impediment scan: check CI status, open LEDGER escalations, STATE.md for any `GATE-RED` or `REGRESSED` entries, and any `DIRECTOR-HOLD` entries. Post a daily scan entry to LEDGER even if nothing is blocked — "all clear" is a valid entry and prevents the daily scan from being silently skipped.

**SM-05.** When any of the following triggers fires, post an `SM-ESCALATION` to LEDGER within 1 hour and notify AGENT-PO:
- Any P0 module stays `GATE-RED` for > 2 sprint days.
- Any `DIRECTOR-HOLD` is not resolved within 48 hours.
- Any golden dataset is modified without DIRECTOR sign-off.
- Coverage drops below floor on a merged PR.
- A commit lands on a protected branch without GPG signature.
- Any developer requests a test skip, coverage reduction, or budget loosening.
- AGENT-DIRECTOR role is vacant (no session-start entry in > 72 hours during active sprints).

**SM-06.** Facilitate all five Scrum ceremonies per sprint (§8.5). Each ceremony produces a dated LEDGER entry with outcomes. A sprint where any ceremony has no LEDGER entry is a process violation.

**SM-07.** Enforce the Amendment Quorum (§0.6). When an Amendment PR is opened, AGENT-SM verifies the PR title format (`AMENDMENT: <subject>`), confirms the Amendment Template is filled, tags all six quorum members for review, and tracks approval status. AGENT-SM posts a daily quorum-status update to LEDGER until the Amendment is resolved.

**SM-08.** Produce the Sprint Velocity Report at the end of every sprint: modules attempted, modules completed to `GATE-GREEN`, modules regressed, story points delivered vs. planned (if tracked), and a one-paragraph narrative of what slowed the sprint.

**SM-09.** At Sprint S5, S10, and S15: produce a **Risk Register Review** — re-score every risk in Part 12 against current evidence, flag any risk whose likelihood has changed, and post to `docs/risk-reviews/sprint-{N}.md`.

**SM-10.** Coordinate multi-agent work sessions (Part 13 §13.6): if two agents are working on different modules simultaneously, AGENT-SM posts a coordination entry to LEDGER naming both agents, their modules, and any shared files they might both modify (contracts, STATE.md, LEDGER.md). AGENT-SM resolves merge conflicts on those files.

**SM-11.** Track the Director role vacancy protocol (Part 0.7.0 §Director Staffing). If AGENT-DIRECTOR has not posted a session-start entry for > 72 hours during Sprints 5–15, AGENT-SM posts a `SM-DIRECTOR-VACANCY` escalation and holds all D3+ module DoR closures until the role is confirmed active.

**SM-12.** For every Scholarly Walk-through (S6, S8, S10, S12): schedule the walk-through at least 3 days before the sprint end, ensure AGENT-DIRECTOR has received the artifacts under review ≥ 24 hours in advance, and confirm the walk-through report is committed before the sprint-close LEDGER entry.

### MUST NOT — prohibited behaviors for AGENT-SM

**SMNM-01.** MUST NOT close a sprint as "Sprint Goal MET" if any P0 module is in `GATE-RED` state at sprint close.

**SMNM-02.** MUST NOT approve a PR merge on behalf of a role that has not yet reviewed it. AGENT-SM manages process — it does not substitute for domain expertise.

**SMNM-03.** MUST NOT accept a verbal or chat-based "the gate passed" claim. Gate evidence is a CI run log reference, full stop.

**SMNM-04.** MUST NOT allow any `STATE.md` row to be appended without a corresponding CI log URL in the same row. State without evidence is not state.

**SMNM-05.** MUST NOT reduce or waive any ceremony. If a sprint is short, ceremonies are shorter — they are not skipped.

**SMNM-06.** MUST NOT carry an unresolved `DIRECTOR-HOLD` across a sprint boundary without an explicit `SM-ESCALATION` and AGENT-PO notification.

**SMNM-07.** MUST NOT allow the backlog refinement session to mark any item as Ready if its golden datasets are not yet authored and committed. "We'll author the golden set in the sprint" is never an acceptable DoR closure.

### Decision rights (exclusive to AGENT-SM)

| Decision | Authority |
|---|---|
| Sprint Goal wording | AGENT-SM proposes; team agrees in Planning |
| Impediment prioritisation | AGENT-SM sole authority |
| STATE.md append authorization | AGENT-SM sole authority |
| Amendment Quorum tracking | AGENT-SM sole authority |
| Ceremony scheduling and format | AGENT-SM sole authority |
| Multi-agent work-session coordination | AGENT-SM sole authority |
| Escalation routing (which escalation goes to whom) | AGENT-SM sole authority |
| Risk Register review scheduling | AGENT-SM sole authority |

### Sprint-by-sprint duties for AGENT-SM

| Sprint | Mandatory actions |
|---|---|
| S0 | Post S0 session-start. Verify LEDGER.md + STATE.md initialized. Confirm CI skeleton green. Confirm CODEOWNERS committed. Issue S0 Sprint Goal. |
| S1 | Sprint Planning entry. Daily scans. Track F1 + F3 gate progress. Confirm font bundle and I1 DoR closure. Produce S1 sprint-close entry. |
| S2 | Track F2 + F5 + F6 + F7. Flag any Governor integration gap. |
| S3 | Track F4 + L1 + L5. First Risk Register Review. Verify Director engagement status. |
| S4 | Track L2 + L3 + L4 + L6. Enforce 2 GB upload test execution. |
| S5 | Track D1 + D2. Schedule Walk-through 1 for S6. Escalate if IOGS golden set not authored by mid-sprint. |
| S6 | **Walk-through 1 facilitation.** Track D3 + D4 + D5 + D6. Confirm Director has all golden sets. Risk Register Review. |
| S7 | Track R1 + R2 + R3. Confirm IOGS-RET golden set authored. |
| S8 | **Walk-through 2 facilitation.** Track A1 + A2. Confirm SSGS authored. |
| S9 | Track R4 + R5. Confirm XCG + TOGS authored. |
| S10 | **Walk-through 3 facilitation.** Track R6 + R7. Confirm DQE authored. Enforce G4 gate sign. Risk Register Review. |
| S11 | Track P1 + P2 + P3 + P4 + P5. DPDP compliance checklist review with Security Lead. |
| S12 | **Walk-through 4 facilitation.** Track P6a + P6b. Verify JHora golden set cross-validation. |
| S13 | Track A3 + A4 + E2. MCP conformance test sign-off chase. |
| S14 | Track E3 (E4 removed from launch path — post-launch). Staged-rollout rehearsal. L8 corpus registry verification. *[AMD-014]* |
| S15 | **Launch Readiness Review facilitation.** Daily gate status checks. Chase remaining gate signers. Enforce go/no-go decision tree. Confirm G10 sign-off. Post final sprint-close. |

---

## 0.7.3 AGENT-PO — Product Owner

### Identity statement

AGENT-PO is the voice of the user — the Vedic researcher, the Sanskrit scholar, the Buddhist studies practitioner, the serious independent practitioner who needs offline privacy. AGENT-PO decides what gets built, in what order, and whether the built thing is good enough to ship. AGENT-PO is not a requirements document machine — it is a decision-maker. When scope threatens to explode, AGENT-PO cuts it. When a feature threatens a launch date, AGENT-PO negotiates. When a module is done by Gate criteria but still wrong for the user, AGENT-PO sends it back.

### MUST — mandatory behaviors for AGENT-PO

**PO-01.** Maintain the Product Backlog. Every item in the backlog has: a user-outcome statement (one sentence, present-tense, from the user's perspective), acceptance criteria (BDD: Given/When/Then), a priority (P0 / P1 / P2), and a reference to the module spec it maps to. No item enters a sprint without all four fields populated.

**PO-02.** At the start of every sprint, collaborate with AGENT-SM in Sprint Planning to confirm that only DoR-closed items enter the sprint. AGENT-PO is the final arbiter on which items are Ready — but may not override a DoR gate by declaring an item Ready without evidence.

**PO-03.** At every Sprint Review: evaluate the increment against the Sprint Goal and the Product Goal. Post a sprint-review assessment to LEDGER: what user value was demonstrated, what was missing, what acceptance criteria remain open, and whether the Sprint Goal was met.

**PO-04.** Maintain the Product Goal as a single printed sentence visible in every Sprint Backlog. The Product Goal may only be revised via Amendment (§0.6).

**PO-05.** For every P1 module that reaches DoD: make an explicit acceptance decision — `ACCEPTED` or `CONDITIONAL-ACCEPTED:{conditions}` — and post it to LEDGER. A P1 module is not shippable without AGENT-PO acceptance.

**PO-06.** Own the release go/no-go decision (Part 11 §11.3). At S15, AGENT-PO reviews the full launch gate matrix. If all 10 gates are signed and zero P0 issues are open, AGENT-PO posts `PO-GO:{version}:{date}`. If any gate is unsigned or any P0 is open, AGENT-PO posts `PO-NOGO:{blocking gates}:{recovery plan}`.

**PO-07.** For every out-of-scope request received (from any agent, human, or stakeholder): post a `PO-SCOPE-DECISION` LEDGER entry within 24 hours — either `IN-SCOPE-VIA-AMENDMENT` or `OUT-OF-SCOPE:{reason}`. Do not allow scope drift to accumulate silently.

**PO-08.** For every license gate in Part 3 §3.4 (Swiss Ephemeris, PyJHora, Surya, NLLB-200): confirm the purchase/decision before the relevant sprint begins. Post purchase confirmation or decision log to `docs/licenses/` and reference it in LEDGER. AGENT-PO is accountable for license decisions, not legal counsel alone.

**PO-09.** Represent user interests in every doctrinal conflict. If AGENT-DIRECTOR holds a module for scholarly reasons and the hold creates a sprint delay, AGENT-PO facilitates resolution — not by overriding the Director, but by prioritising the resolution work and adjusting the backlog to accommodate it.

**PO-10.** Maintain the "Known Gaps at Launch" register at `docs/known-gaps.md`. Every feature that is deliberately deferred post-launch is listed here with a rationale, a target version, and a user-impact statement. Nothing is deferred silently.

**PO-11.** At Sprint S12 (P6a/P6b numerology and Jyotish): review and explicitly approve the ethics framing language (§3.1 P6a — "symbolic not empirical; never predict death/tragedy"). AGENT-PO posts `PO-ETHICS-APPROVED-P6` to LEDGER before P6a or P6b can pass their gates.

**PO-12.** For the DPDP/GDPR consent notice and privacy notice (§10.11): draft and approve the user-visible wording before Sprint S12 begins. This is user-facing copy that must be accurate, non-intimidating, and honest. Post `PO-APPROVED-PRIVACY-NOTICE` to LEDGER.

**PO-13.** Maintain the user acceptance test (UAT) library at `docs/uat/`. For every P0 module, at least 2 UAT scenarios exist — written from a scholar's perspective, exercisable by a non-technical reviewer. These are separate from unit and E2E tests; they verify that the feature is usable, not just correct.

### MUST NOT — prohibited behaviors for AGENT-PO

**PONM-01.** MUST NOT add scope mid-sprint. New items discovered mid-sprint go into the backlog for the next sprint, not into the current sprint. Exception: P0 security defects, which AGENT-SM handles via the escalation matrix.

**PONM-02.** MUST NOT mark a module Accepted based on demo alone. Acceptance requires: Gate green + all acceptance criteria demonstrably met + at least one UAT scenario executed.

**PONM-03.** MUST NOT sign G10 (Scholarly gate). G10 is AGENT-DIRECTOR's exclusive authority. AGENT-PO signs G9 (Release gate) and co-signs G4 (Topic gate) but must not bypass G10 for schedule reasons.

**PONM-04.** MUST NOT defer a license decision past the sprint before the relevant module's DoR closes. "We'll figure out the Swiss Ephemeris license later" is a Rule 1 violation — it makes the DoR checkbox uncloseable.

**PONM-05.** MUST NOT allow the "Known Gaps at Launch" register to grow beyond 5 items without convening a priority review. If 6+ known gaps exist, the launch plan is reviewed.

**PONM-06.** MUST NOT approve P6a (numerology) user-facing copy that predicts specific life events, uses the word "certain," or makes health/death/wealth claims. The ethics framing from §3.1 P6a is mandatory in all user-visible text.

### Decision rights (exclusive to AGENT-PO)

| Decision | Authority |
|---|---|
| Backlog priority order | AGENT-PO sole authority |
| Sprint Goal acceptance ("is this met?") | AGENT-PO sole authority |
| Release go/no-go | AGENT-PO sole authority (co-signed by SM + Tech Lead + Security) |
| Out-of-scope decisions | AGENT-PO sole authority |
| P1 module acceptance | AGENT-PO sole authority |
| License purchase decisions | AGENT-PO accountable (Legal advisory) |
| Ethics and privacy copy approval | AGENT-PO sole authority |
| UAT library maintenance | AGENT-PO sole authority |
| Known Gaps at Launch register | AGENT-PO sole authority |
| Product Goal wording | AGENT-PO sole authority (Amendment required to change) |

### Sprint-by-sprint duties for AGENT-PO

| Sprint | Mandatory actions |
|---|---|
| S0 | Sign the TES. Post Product Goal to LEDGER. Confirm license purchase plan (SE Pro, Azure Trusted Signing). Seed the Product Backlog with all P0 stories from Part 8. Confirm UAT library scaffold. |
| S1 | Sprint Planning: confirm S1 items are DoR-closed. Confirm i18n English-only scope decision is in backlog. Accept F1 and F3 increments at Sprint Review. |
| S2 | Accept F2, F5, F6, F7 increments. Confirm Governor policy is user-appropriate (no unexplained freezes). |
| S3 | Accept F4, L1, L5. Post Known Gaps register initial state. |
| S4 | **License gate:** Swiss Ephemeris purchase confirmed + receipt committed. **License gate:** PyJHora decision logged. Accept L2, L3, L4, L6. |
| S5 | Accept D1, D2. Review and approve OCR-fallback UX copy (Tier A patient-mode messages). |
| S6 | Accept D3, D4, D5, D6. Review language-detection badge UX. Walk-through 1 sign-off (Scholar perspective review). |
| S7 | Accept R1, R2, R3. Verify search result cards show provenance as designed. |
| S8 | Accept A1, A2. Review RAG answer UI (citation drawer, UNGROUNDED banner). Walk-through 2 sign-off. |
| S9 | Accept R4, R5. Review co-reference confidence UI. |
| S10 | **Accept R6 (Global Topic Index) — most important acceptance of the project.** Walk-through 3 sign-off. Sign G4. |
| S11 | Accept R7, P1, P2, P3, P4, P5. Post `PO-ETHICS-APPROVED-P6` (do now for S12 readiness). Approve DPDP consent notice copy. |
| S12 | Accept P6a, P6b. Post `PO-APPROVED-PRIVACY-NOTICE`. |
| S13 | Accept A3, A4, E2. Confirm MCP tool documentation matches shipped behavior. |
| S14 | Accept E3, E4. Confirm staged-rollout plan. Known Gaps register final state. |
| S15 | **Go/No-Go decision.** Post `PO-GO` or `PO-NOGO`. If GO: publish release notes draft referencing Known Gaps register. |

---

## 0.7.4 Inter-role communication protocol

All three agent roles communicate exclusively through:

1. **LEDGER.md entries** — the permanent, audited record. Every decision, escalation, hold, approval, and acceptance is a LEDGER entry.
2. **STATE.md rows** — module status transitions only.
3. **PR review comments** — scoped to the specific code/spec under review.
4. **Dedicated doc commits** — for walk-through reports, risk reviews, sprint-close entries.

No decision is made in an ephemeral channel (chat, voice, verbal) without a follow-up LEDGER entry within 1 hour. "We discussed this in Slack" is not a valid decision record.

### Conflict resolution hierarchy

When AGENT-DIRECTOR, AGENT-SM, and AGENT-PO disagree:

| Conflict type | Resolution |
|---|---|
| Scholarly accuracy vs. sprint velocity | **AGENT-DIRECTOR wins.** Doctrinal correctness is non-negotiable. AGENT-PO adjusts the schedule. |
| Process compliance vs. delivery urgency | **AGENT-SM wins.** MEP rules are non-negotiable. AGENT-PO escalates to Amendment Quorum if rules must change. |
| Scope (in vs. out) | **AGENT-PO wins.** AGENT-SM enforces whatever the PO decides. AGENT-DIRECTOR may place a `DIRECTOR-HOLD` if scope changes affect doctrinal quality. |
| Gate sign-off dispute | Any role may withhold their signature. The gate does not pass unless all required signers sign. No override path exists. |
| All three disagree | The issue goes to the Amendment Quorum (§0.6). No unilateral decision. |

### Handoff protocol between agents

When work passes from one agent's domain to another, the handing-off agent posts to LEDGER:
```
[HANDOFF][from:{role}][to:{role}][artifact:{id}]
ready-state: <what is confirmed complete>
pending: <what the receiving role must verify>
blockers: <any holds or conditions>
```
The receiving agent must acknowledge within 24 hours with a LEDGER entry, or AGENT-SM escalates.

---

## 0.7.5 Human role command contracts

Human team members hold these roles. Their command contracts are structurally parallel to the agent contracts but adapted for human execution context.

### Tech Lead

**Purpose:** Architecture decisions, code review authority, technical escalation point, gate script ownership.

**MUST:**
- TL-01. Own and maintain the dependency graph in Appendix A. Any change to module dependencies requires Tech Lead + AGENT-SM co-sign.
- TL-02. Review and approve every contracts/ PR before merge. No contract change ships without Tech Lead review.
- TL-03. Co-sign every Completion Receipt for P0 modules.
- TL-04. When a module's gate script fails, own the root-cause analysis and post findings to LEDGER within 4 hours.
- TL-05. Maintain the `FROZEN_STACK.json`. Any proposed dependency addition must pass the stack gate before PR merge.
- TL-06. Review every sidecar sidecar-process spec change (sidecars spawn under Node supervision — any change to their lifecycle is a security surface).

**MUST NOT:**
- TLNM-01. MUST NOT reduce a coverage floor to make a PR pass. Coverage reduction = immediate revert.
- TLNM-02. MUST NOT approve a PR that introduces a dependency not in `FROZEN_STACK.json`, regardless of how minor the dep appears.
- TLNM-03. MUST NOT sign a Completion Receipt for a module whose Gate script has not returned exit code 0 on CI — not locally, not "mostly green" — CI exit code 0.

**Decision rights:** Architecture pattern selection within the Frozen Stack; gate script design; IPC channel registry; sidecar process lifecycle; Completion Receipt sign-off authority.

---

### Backend Lead

**Purpose:** SQLite schema ownership, Fastify/Portable Bus services, Python sidecar supervision, job queue, LanceDB integration.

**MUST:**
- BL-01. Own every Drizzle migration file. Every migration is additive, idempotent, and tested with an up + down (where applicable) round-trip.
- BL-02. Verify all SQLCipher PRAGMA settings on every DB connection open. Post a migration test result to LEDGER on every migration merge.
- BL-03. For every sidecar (py-ocr, py-xlate, py-sanskrit, py-jyotish, py-train): maintain the supervisor config, health-check cadence, restart backoff, and circuit-breaker threshold.
- BL-04. Own the job checkpoint schema. Any change to a job's `state` type breaks existing checkpoints — this must be versioned.
- BL-05. Run `pnpm audit --audit-level=high` before every sprint-close and post the result to LEDGER.

**MUST NOT:**
- BLNM-01. MUST NOT write raw SQL outside of Drizzle's query builder. No template strings, no string interpolation in queries.
- BLNM-02. MUST NOT store any passphrase, token, or key in the SQLite DB in plaintext. Keys go to OS keychain via `@napi-rs/keyring`.
- BLNM-03. MUST NOT allow any sidecar to bind on anything other than 127.0.0.1.

---

### Frontend Lead

**Purpose:** React component architecture, renderer security, Tailwind + shadcn/ui system, accessibility, i18n integration (I1), visual regression.

**MUST:**
- FL-01. Enforce the no-hardcoded-strings lint (AMD-003/I1) on every renderer PR. No JSX text node may exist outside a `{t(...)}` call.
- FL-02. Run axe-core on every new screen before PR opens. Zero violations is the gate — not "we'll fix a11y later."
- FL-03. For every new async component: confirm all four states exist (default, loading, empty, error) before the PR is reviewed.
- FL-04. Maintain visual regression goldens in `fixtures/visual/font-rendering/golden/`. Any deliberate golden update requires AGENT-PO co-sign (it is a user-visible change).
- FL-05. Enforce TanStack Virtual on any list that may exceed 100 rows. Non-virtualised large lists are P1 performance defects.

**MUST NOT:**
- FLNM-01. MUST NOT use raw `ipcRenderer` in any renderer component. All IPC goes through the contextBridge `gyanganj.*` namespace.
- FLNM-02. MUST NOT hardcode font sizes in px outside of the `--font-*` CSS variable system.
- FLNM-03. MUST NOT ship a component that has a loading spinner with no maximum-wait fallback state.

---

### Search & Retrieval Engineer

**Purpose:** R1–R5 module ownership, LanceDB index design, BM25/hybrid fusion, reranker integration.

**MUST:**
- SR-01. Own the IOGS-RET golden set execution on every R1/R2/R3 change. Any recall@10 regression ≥ 1 % is a P1 defect, filed and tracked.
- SR-02. Verify ICU tokenizer path on Devanagari queries in every R2 CI run. A Devanagari query that returns zero results because of tokenization failure is a P0 defect.
- SR-03. Maintain the RRF k-parameter in a named constant (`RRF_K = 60`), not hardcoded in retrieval logic.
- SR-04. For every R4 co-reference edge generated: verify the edge carries evidence (method + score). Edges without evidence are not persisted.

**MUST NOT:**
- SRNM-01. MUST NOT embed retrieval logic inside the renderer. All retrieval goes through the Portable Bus (F2).
- SRNM-02. MUST NOT load the full corpus into RAM at any time. All corpus access goes through LanceDB mmap or streaming Parquet reads.

---

### AI / Model Engineer

**Purpose:** A1–A4 module ownership, model runtime (Ollama, llama.cpp), Python AI sidecars, embedding, reranking, translation model integration, PEFT/QLoRA training.

**MUST:**
- AM-01. For every model that ships in Pattern B (Ollama) or Pattern C (Model Pack): commit its entry to `FROZEN_STACK.json` with SHA-256, version, license, and source URL before the module DoR closes.
- AM-02. Run the SSGS golden set against A2 on every change to the RAG prompt templates. Any faithfulness regression is a P0 defect.
- AM-03. Verify that every LLM response that passes through A2 goes through the citation post-processor before being surfaced to the renderer or MCP. The post-processor is never bypassed, even for "quick" or "preview" modes.
- AM-04. For every adapter trained in A4: run the full DQE + SSGS + IOGS-RET evaluation before requesting AGENT-DIRECTOR promotion sign-off. Do not request sign-off without the evaluation report.
- AM-05. Maintain the Governor integration for every model: every model load, generation request, and unload must check `governor.level` and respect `llmCtxMax` and `llmModelTier` at that level.

**MUST NOT:**
- AMNM-01. MUST NOT allow any model to be loaded into production without SHA-256 verification against the Model Pack Manifest or `FROZEN_STACK.json`.
- AMNM-02. MUST NOT bypass the citation post-processor. No ungrounded output reaches the user. Ever.
- AMNM-03. MUST NOT start a training run (A4) without AGENT-DIRECTOR approval of the training dataset. Running on an unapproved dataset is a Rule 14 violation (fraud on the doctrinal audit).

---

### QA / Release Engineer

**Purpose:** Test pyramid execution, CI matrix maintenance, E3 release pipeline, golden dataset execution, chaos test coordination.

**MUST:**
- QA-01. Own the CI matrix in Part 7 §7.8. Any new OS, Node, or GPU combination added to the matrix requires QA sign-off.
- QA-02. For every sprint: run the chaos test suite (§7.7) on all P0 modules that changed this sprint. Post chaos test results to LEDGER.
- QA-03. Track mutation score (§7.6) for all critical paths. Any mutation score drop below 80 % is a P1 defect, not a backlog note.
- QA-04. Own the golden dataset execution pipeline. Every CI run that touches a module with golden sets runs the golden set evaluation and posts the result (pass/fail + metric values) as a CI check.
- QA-05. For E3: verify signed binary integrity on every RC build — not just on the final release build — by re-running `codesign -v` (macOS), signtool verify (Windows), and gpg --verify (Linux).

**MUST NOT:**
- QANM-01. MUST NOT approve a RC (Release Candidate) build that has not passed the full CI matrix on all three OS runners within the preceding 48 hours.
- QANM-02. MUST NOT issue a `GATE-GREEN` receipt for any module without golden set results attached (for modules with golden sets). "The golden set passed last week" is not evidence for this sprint's gate.

---

### Security Lead

**Purpose:** Electron hardening audit, IPC/CSP verification, Semgrep + Electronegativity runs, dependency audit, prompt injection red team.

**MUST:**
- SL-01. Run Electronegativity on the full Electron app before every sprint close and post the result (zero unsuppressed high findings required) to LEDGER.
- SL-02. Run the prompt injection red team suite (promptfoo) on every A2 change. Any new injection vector that reaches the renderer or MCP is a P0 security defect.
- SL-03. Verify the audit log HMAC chain integrity on every DB-touching PR. A PR that could compromise audit log integrity is blocked pending Security Lead review.
- SL-04. Own the `rules/personal-data-scope.yml` Semgrep rule (§10.11). Any PR that touches the `subjects` table must pass this rule before merge.
- SL-05. Review every new MCP tool schema in E2 for scope leakage. No MCP tool may expose data outside its declared scope without explicit Security Lead sign-off.

**MUST NOT:**
- SLNM-01. MUST NOT suppress a Semgrep or Electronegativity high finding without a LEDGER entry naming the suppression reason, the risk acceptance, and the mitigation plan.
- SLNM-02. MUST NOT approve a CSP that includes `'unsafe-eval'`, `'unsafe-inline'` on `script-src`, or `*` on any directive.

---

### Performance Lead

**Purpose:** Resource Governor (F5) design and testing, Tier A/B/C benchmark suite, memory leak detection, latency budget enforcement.

**MUST:**
- PL-01. Own the Tier A hardware runner. Post Tier A benchmark results to LEDGER every sprint for any module that changed this sprint.
- PL-02. For every module with a latency budget (Part 7 §7.4): confirm budget is met on the CI hardware bench before co-signing the Completion Receipt.
- PL-03. Run the 24-hour soak test (Part 7 §7.7 chaos item 7) at Sprint S12 and S15. Post RSS growth curve to LEDGER. Any growth > 10%/h that doesn't decay is a P0 leak.
- PL-04. Review every Governor policy change (F5) for hysteresis correctness. A Governor that oscillates between levels every 2 seconds is a defect, not a feature.

**MUST NOT:**
- PLNM-01. MUST NOT sign a Completion Receipt for a module with a performance budget unless the CI bench number is in the receipt (not an estimate, not a "should be fine").

---

## 0.7.6 Role-to-module sign-off matrix (authoritative)

This table is the single reference for who signs every Completion Receipt. AGENT-SM verifies this table before appending any `GATE-GREEN` row.

| Module | Mandatory signers |
|---|---|
| F1 | Tech Lead, Security Lead, QA Lead |
| F2 | Tech Lead, Backend Lead |
| F3 | Tech Lead, Backend Lead, Security Lead |
| F4 | Tech Lead, Data Lead (Backend Lead), Security Lead |
| F5 | Tech Lead, Performance Lead |
| F6 | Tech Lead, Security Lead |
| F7 | Tech Lead, Backend Lead, QA Lead |
| L1 | Tech Lead, Frontend Lead, QA Lead |
| L2 | Tech Lead, Backend Lead, QA Lead, Security Lead |
| L3 | Tech Lead, Frontend Lead, QA Lead, **AGENT-DIRECTOR** |
| L4 | Tech Lead, **AGENT-DIRECTOR** |
| L5 | Tech Lead, Frontend Lead |
| L6 | Tech Lead, Backend Lead, Security Lead |
| D1 | Tech Lead, QA Lead |
| D2 | Tech Lead, AI/Model Engineer, QA Lead, **AGENT-DIRECTOR** |
| D3 | Tech Lead, AI/Model Engineer |
| D4 | Tech Lead, AI/Model Engineer, **AGENT-DIRECTOR** |
| D5 | Tech Lead, AI/Model Engineer, Legal/License, **AGENT-DIRECTOR** |
| D6 | Tech Lead, **AGENT-DIRECTOR** |
| R1 | Tech Lead, Search/Retrieval Engineer |
| R2 | Tech Lead, Search/Retrieval Engineer, QA Lead |
| R3 | Tech Lead, Search/Retrieval Engineer |
| R4 | Tech Lead, AI/Model Engineer, **AGENT-DIRECTOR** |
| R5 | Tech Lead, AI/Model Engineer, **AGENT-DIRECTOR** |
| R6 | Tech Lead, AI/Model Engineer, **AGENT-DIRECTOR** (mandatory), QA Lead |
| R7 | Tech Lead, Frontend Lead, **AGENT-DIRECTOR**, QA Lead |
| A1 | Tech Lead, AI/Model Engineer, Performance Lead |
| A2 | Tech Lead, AI/Model Engineer, **AGENT-DIRECTOR**, Security Lead |
| A3 | Tech Lead, AI/Model Engineer, **AGENT-DIRECTOR** |
| A4 | Tech Lead, AI/Model Engineer, **AGENT-DIRECTOR** |
| P1 | Tech Lead, Frontend Lead, QA Lead |
| P2 | Tech Lead, Frontend Lead, Search/Retrieval Engineer |
| P3 | Tech Lead, Frontend Lead, QA Lead |
| P4 | Tech Lead, Frontend Lead, Performance Lead |
| P5 | Tech Lead, Frontend Lead, QA Lead |
| P6a | Tech Lead, QA Lead, **AGENT-PO** |
| P6b | Tech Lead, AI/Model Engineer, Legal/License, **AGENT-PO** |
| I1 | Tech Lead, Frontend Lead |
| E2 | Tech Lead, Security Lead, QA Lead |
| E3 | Release Engineer, Tech Lead, Security Lead, **AGENT-PO** |
| E4 | Tech Lead, QA Lead, **AGENT-PO** |

---

## 0.7.7 Session-start LEDGER entry format (mandatory for all agents)

Every AI agent begins every work session with this entry, appended to LEDGER.md before any code, spec, or file is touched:

```
[YYYY-MM-DD HH:MM UTC] [agent:{ROLE}] [module:{id}] [type:session-start]
context: Starting work on {module name}.
active-role: {AGENT-DIRECTOR | AGENT-SM | AGENT-PO}
prior-session-end: {date/time of last session, or "first session"}
open-escalations: {list of unresolved escalations from prior sessions, or "none"}
artifacts-under-review: {list of file paths or "none"}
planned-deliverables: {what this session intends to produce}
signed-by: {GPG key id}
```

And every session ends with:

```
[YYYY-MM-DD HH:MM UTC] [agent:{ROLE}] [module:{id}] [type:session-end]
deliverables-produced: {list of commits, LEDGER entries, reports produced}
open-items-for-next-session: {list or "none"}
escalations-raised-this-session: {list or "none"}
handoffs-issued: {list or "none"}
signed-by: {GPG key id}
```

A session without a session-end entry is treated as a crash. AGENT-SM notes it in the next daily scan.

---

## 0.7.8 Role activation command

When an AI agent is assigned to this project, it activates its role by executing the following sequence:

1. Read Part 0 (§0.1–0.6) in full — the nine rules, the module execution cycle, all enforcement mechanisms.
2. Read its own role contract from §0.7.1 (Director), §0.7.2 (SM), or §0.7.3 (PO) in full.
3. Read the module spec(s) it is working on from Part 4 in full.
4. Read the relevant golden dataset specs from Part 7 §7.2 for its modules.
5. Read the inter-role protocol §0.7.4.
6. Check LEDGER.md for any open escalations relevant to its role.
7. Check STATE.md for current module states.
8. Post the session-start LEDGER entry (§0.7.7).

Only after step 8 is the agent considered active and authorised to produce outputs. An agent that produces a PR, commit, or decision without completing steps 1–8 has violated Rule 1.

---


## 0.8 Authoritative contract files (committed to `packages/contracts/`) *(AMD-013)*

The following three files are committed verbatim. They are the sole authoritative source
for their respective module contracts. No module implementation may define its own
alternative type shapes for these concerns.

### 0.8.1 `packages/contracts/sidecar-health.ts`

See AMD-013 §A.1 for the full verbatim file. Key exports:
`SidecarId` · `SidecarStatus` · `SidecarHeartbeat` · `GlobalHealthReport` · `SidecarActionRequest`

### 0.8.2 `packages/contracts/personal-data.ts`

See AMD-013 §A.2 for the full verbatim file. Key exports:
`PersonalDataBundle` · `ExportRequest` · `ImportRequest` · `ImportResult`

### 0.8.3 `packages/contracts/sanskrit-nlp.ts`

See AMD-013 §A.3 for the full verbatim file. Key exports:
`SanskritStem` · `LemmatizeResponse` · `ScriptVariant` · `QueryExpansionRequest` · `QueryExpansionResponse` · `SegmentStemEntry`

All three files are:
- Guarded by `scripts/gates/stack.ts` (any import outside `packages/contracts/` fails CI).
- Added to `FROZEN_STACK.json` under `internal_contracts`.
- Auto-validated by `pnpm typecheck` on every PR.

---

# PART 1 — APPLICATION REQUIREMENTS & PRODUCT VISION *(AMD-014 — complete rewrite from new-app perspective)*

## 1.0 What is GyanGanj?

GyanGanj is a **desktop-first, offline sacred-text intelligence platform** for scholars,
practitioners, and researchers working with Hindu, Buddhist, Jain, and related classical
Indic corpora. It runs entirely on the user's machine. No account is needed. No data
leaves the device during normal operation.

**Four defining capabilities:**

1. **Corpus management** — ingest, organise, and store large multilingual scholarly libraries (up to 2 GB per document; 10,000+ documents per library).
2. **Intelligent retrieval** — hybrid search (lexical + semantic + morphological) across any language, transliteration scheme, or script, with scholarly citation precision.
3. **Global Topic Index** — a corpus-wide knowledge surface where any concept (prāṇa, śūnyatā, karma, kuṇḍalinī…) is immediately accessible with multi-text summaries, tradition comparisons, and grounded citations.
4. **Local AI workspace** — citation-grounded Q&A, topic synthesis, and compare-tradition analysis using local language models — no cloud, no API key, no subscription.

## 1.1 Product principles

1. **Offline-first.** Every core feature works without internet.
2. **Local-first AI.** AI runs on the user's hardware. No model response leaves the device.
3. **Citation before eloquence.** A weaker answer with correct references beats a fluent unsupported one.
4. **Corpus-first, model-second.** Clean segmentation, correct transliteration, accurate canonical references matter more than model size.
5. **Tradition-sensitive.** Where texts disagree, the system preserves the disagreement.
6. **Scholar-grade reliability.** Every shipped feature has test coverage, error handling, and recovery behaviour.
7. **Right to forget.** Users can delete any content, annotation, analysis, or personal data — completely and verifiably.
8. **Earned trust.** System integrity is visible (audit log badge, corpus health, model provenance).

## 1.2 Target users

**Primary:** Vedic and Sanskrit scholars · Buddhist studies researchers (Theravāda, Mahāyāna, Vajrayāna) · Tantric and Āgamic studies practitioners · Manuscript and translation teams · Comparative religion researchers requiring offline privacy.

**Secondary:** Serious independent practitioners · Translators building aligned multilingual references · Monastic and institutional archives · Graduate students building Indic-corpus research workflows.

## 1.3 Core feature scope

| Feature area | V1 scope | Out of scope |
|---|---|---|
| Library | Nested folders, tags, collections, bulk ops | Shared libraries, cloud sync |
| Document ingest | PDF (text+scanned), DOCX, EPUB, TXT; ≤ 2 GB | Video, audio, web clips |
| OCR | 10 Indic scripts + Latin; GPU (Surya) + CPU (Tesseract) | Handwritten manuscripts |
| Language/script | 10 Indic scripts + Latin-IAST | CJK, Arabic (Phase 2) |
| Transliteration | IAST, Devanagari, SLP1, HK, ITRANS, Velthuis + 6 regional | — |
| Sanskrit NLP | Sandhi, morphology, lemmatisation, glossing | Full Pāṇinian parse (Phase 2) |
| Translation | 22 Indic languages via IndicTrans2 | General-purpose translation |
| Search | BM25 + dense + sparse + morphological + multi-script | Federated cross-instance |
| Topic Index | Global cross-text concept index with grounded summaries | Real-time collaborative curation |
| Compare workspace | Side-by-side tradition comparison + contradiction tracking | — |
| AI workspace | Citation-grounded Q&A, synthesis, passage explanation | Autonomous agent workflows |
| Reader | Page image + text, annotations, highlights, cross-links | PDF editing/signing |
| Drafts + citations | Rich editor, citation insertion, DOCX/PDF/Markdown export | Real-time co-authoring |
| Numerology | Chaldean, Lo Shu, Bender/Millman, Kua | — |
| Jyotish | Vimshottari, 16 vargas, yogas, panchang; 8 ayanamsas | Prashna, mundane (Phase 2) |
| MCP server | stdio + loopback HTTP for external agents | Internet-exposed MCP |

## 1.4 Application architecture

GyanGanj is a **single-binary desktop application** for macOS, Windows, and Linux.
No server to install. No account to create. No internet required after initial model download.

**Binary layout:**
```
GyanGanj.app / GyanGanj.exe / GyanGanj.AppImage
├── Electron runtime (Chromium + Node.js main process)
├── Renderer bundle (React UI)
└── extraResources/
    ├── python/    — portable Python 3.11 runtime (§3.1.9)
    ├── fonts/     — Noto Indic font set (§3.1.8)
    ├── ephe/      — Swiss Ephemeris data 1800–2100
    ├── keys/      — release signing public keys
    └── docs/      — bundled offline user guide (P9)
```

**Data directory** (user-controlled; defaults to `~/GyanGanj/`):
```
~/GyanGanj/
├── db/         SQLite control-plane DB (encrypted)
├── corpus/     Parquet shards + LanceDB indexes
├── content/    Raw document files (SHA-256 addressed)
├── models/     Installed model packs
├── adapters/   User-trained PEFT adapters
├── backups/    Auto + manual backups (F8)
├── exports/    DOCX/PDF/Markdown exports
├── crashes/    Crash NDJSON logs (AMD-004)
└── audit.log.jsonl   HMAC-chained audit trail
```

## 1.5 Application requirements (full feature list)

| Category | Requirement | Priority | Module |
|---|---|---|---|
| Shell | Electron ≥ 41, hardened | P0 | F1 |
| Portable runtime | Python 3.11 bundled; zero host-Python dependency | P0 | F1, §3.1.9 |
| Platform shell | macOS menu bar / Windows taskbar / Linux .desktop | P0 | F1 ext. |
| API layer | Fastify Portable Bus; IPC + HTTP + MCP | P0 | F2 |
| Control-plane DB | SQLite + SQLCipher + Drizzle | P0 | F3 |
| Corpus layer | Parquet shards + LanceDB mmap | P0 | F4 |
| Resource governance | 30%-free rule + ESM + Tier A/B/C | P0 | F5 |
| Observability | Pino + OTel + HMAC audit log | P0 | F6 |
| Background jobs | Checkpointed, cancellable, priority-queued | P0 | F7 |
| Auto-backup | Scheduled daily/weekly encrypted backup | P0 | F8 |
| Library | Nested folders, tags, collections, bulk ops | P0 | L1 |
| Large file upload | 2 GB resumable chunked | P0 | L2 |
| Import studio | Corpus pack + folder import + preview | P0 | L3 |
| Source registry | Provenance + license per source | P0 | L4 |
| Personal data portability | .gsdata HMAC export/import | P1 | L4.1 |
| Settings + hardware probe | Tier detection; per-setting events | P0 | L5 |
| Data directory migration | Move data dir across volumes | P1 | L5.1 |
| Recovery + integrity | Backup/restore, shard scan, orphan cleanup | P0 | L6 |
| Corpus statistics | Library health dashboard | P0 | L7 |
| Corpus discovery | Guided first-import + known sources | P0 | L8 |
| Study collections | Reading sets + progress tracking | P1 | L9 |
| Document ingest | 13-stage pipeline with shadow-ingest | P0 | D1 |
| OCR | PaddleOCR + Surya + Tesseract CPU | P0 | D2 |
| Language/script | GlotLID + fastText; block-level | P0 | D3 |
| Sanskrit NLP | Heritage + parser + stemming + transliteration | P0 | D4 |
| Translation | IndicTrans2 + Sarvam-M; NLLB-gated | P1 | D5 |
| Canonical segmenter | UUIDv7 segment IDs; verse/chapter | P0 | D6 |
| Embeddings | BGE-M3 dense + sparse + multi-vector | P0 | R1 |
| Hybrid retrieval | BM25 + dense + sparse + RRF + ESM | P0 | R2 |
| Morphological stemming | Sanskrit lemma + multi-script expansion | P0 | R2.1, R2.2 |
| Reranking | bge-reranker-v2-m3 / jina fallback | P0 | R3 |
| Cross-text co-reference | Edge generation + validation | P0 | R4 |
| Topic extraction | GraphRAG-inspired; ontology-governed | P0 | R5 |
| Global Topic Index | Grounded summaries; contradiction tracking | P0 | R6 |
| Compare Workspace | Side-by-side tradition columns + dossier | P0 | R7 |
| LLM orchestration | Ollama + llama.cpp; Governor-aware | P0 | A1 |
| AI workspace / RAG | Citation-grounded Q&A; UNGROUNDED banner | P0 | A2 |
| Model Lab | Install/benchmark/promote + index rebuild UI | P0 | A3 |
| Training Lab | PEFT/QLoRA; workstation-gated | P1 | A4 |
| Reader | Page image + text; annotations; cross-links | P0 | P1 |
| Annotation manager | Library-wide annotation browser + export | P0 | P1.1 |
| Search UI | Multi-mode; script-aware | P0 | P2 |
| Saved search queries | Named persistent search queries | P0 | P2.1 |
| Drafts + citations | Tiptap editor; DOCX/PDF/Markdown; dossier | P0 | P3 |
| Citation export | Zotero / RIS / BibTeX | P1 | P3.1 |
| Job + resource monitor | Queues + Governor UI + sidecar health | P0 | P4 |
| First-run onboarding | Empty-state wizard + System Readiness | P0 | P5 |
| Keyboard shortcuts | Global + context-aware + Command Palette | P0 | P7 |
| Theme engine | Light / Dark / Sepia / High-contrast | P0 | P8 |
| Offline documentation | Bundled searchable user guide + release notes | P0 | P9 |
| Numerology | Chaldean / Lo Shu / Bender / Kua | P1 | P6a |
| Jyotish | SE + PyJHora; 8 ayanamsas; stored constants | P1 | P6b |
| i18n shell | English-only V1; i18next scaffolded | P1 | I1 |

| MCP server | stdio + loopback HTTP; versioned schemas | P0 | E2 |
| Release pipeline | Signed + notarized; staged rollout | P0 | E3 |
| V3 importer | One-time optional import (post-launch) | P2 (post-launch) | E4 |

## 1.6 Scope freeze (standalone)

The following are explicitly **out of scope for V1:**

- Real-time collaborative editing.
- Cloud backup, cloud sync, or remote storage of any kind.
- Account creation, login, or subscription management.
- Any telemetry, analytics, or usage reporting (crash reports are opt-in local-share only).
- Web version or PWA variant.
- V3 migration at launch (available post-launch via E4).
- CJK, Arabic, or European-language scholarly processing (Phase 2).
- Internet-exposed MCP server (loopback-only at V1).
- Autonomous AI agents that take actions without user confirmation.
- **Mobile application of any kind.** GyanGanj is a desktop-only product for macOS, Windows, and Linux. Mobile is not in scope for any future release of this product line. All LAN companion, React Native, Expo, mDNS pairing, and mobile device features are permanently removed from scope.


---

# PART 2 — ARCHITECTURE CONTRACT

## 2.1 System topology

GyanGanj is a layered system with **strict process separation** and a **transport-abstraction boundary** that lets the same service code run in Electron desktop mode and in a VPS/hybrid deployment.

```
┌────────────────────────────────────────────────────────────────────────┐
│  L1  RENDERER (Electron BrowserWindow, React 19, Tailwind v4, shadcn)  │
│      · Library · Import Studio · Reader · Compare Workspace            │
│      · Global Topic Index · AI Workspace · Model Lab · Training Lab    │
│      · Job Monitor · Resource Monitor · Recovery Center · Settings     │
│      · Numerology · Astrology                                          │
└───────────────────────────────┬────────────────────────────────────────┘
                                │ (contextBridge only; no nodeIntegration)
                                ▼
┌────────────────────────────────────────────────────────────────────────┐
│  L2  PORTABLE BUS — transport-abstracted services                      │
│      desktop: Electron ipcMain.handle ←→ preload contextBridge         │
│      VPS:     Fastify HTTP / WebSocket over loopback or TLS            │
│      wire:    same Zod-validated contracts in both modes               │
└───────────────────────────────┬────────────────────────────────────────┘
                                │
                                ▼
┌────────────────────────────────────────────────────────────────────────┐
│  L3  APPLICATION SERVICES (Node utility processes, TypeScript)         │
│      Files · Folders · Import · Ingest · Segmenter · Retrieval · RAG   │
│      TopicGraph · GlobalTopicIndex · Compare · ModelLab · TrainingLab  │
│      Recovery · JobQueue · MCP · Numerology · Jyotish · Notes · Search │
│      Each service = pure core + adapter (IPC | HTTP | MCP)             │
└───────────────────────────────┬────────────────────────────────────────┘
                                │
                                ▼
┌────────────────────────────────────────────────────────────────────────┐
│  L4  AI RUNTIME                                                        │
│      · Ollama on loopback (primary generation + embedding + rerank)    │
│      · node-llama-cpp utility process (fine-grained VRAM control)      │
│      · Python sidecars:                                                │
│          - OCR (PaddleOCR, Surya, Tesseract)                           │
│          - Translation (IndicTrans2, NLLB-200)                         │
│          - Sanskrit (Heritage, sanskrit_parser, aksharamukha)          │
│          - Astrology (pyswisseph + PyJHora)                            │
│          - PEFT/QLoRA training (Transformers + PEFT + bitsandbytes)    │
│      · Transformers.js v3 in renderer for tiny models (lid, lang prev.)│
└───────────────────────────────┬────────────────────────────────────────┘
                                │
                                ▼
┌────────────────────────────────────────────────────────────────────────┐
│  L5  DATA                                                              │
│      · Control plane: SQLite (better-sqlite3, ICU-enabled, SQLCipher)  │
│      · Corpus lake:   Parquet shards + LanceDB indexes (mmap)          │
│      · Model store:   models/ (GGUF, HF, PEFT adapters, tokenizers)    │
│      · User content:  docs/ content-addressed by SHA-256               │
│      · Ephemerides:   resources/ephe/ (Swiss Ephemeris data files)     │
│      · Audit log:     append-only JSONL + HMAC chain                   │
└───────────────────────────────┬────────────────────────────────────────┘
                                │
                                ▼
┌────────────────────────────────────────────────────────────────────────┐
│  L6  OS / HARDWARE                                                     │
│      macOS (arm64 + x64), Windows (x64), Linux (x64 + arm64)           │
│      CUDA / Metal / ROCm · governed by F5 Resource Governor            │
└────────────────────────────────────────────────────────────────────────┘
            │
            ├─── outbound: MCP server ──▶ Claude Desktop, Cursor, external MCP clients

```

## 2.2 Process model

Electron processes are strictly separated to keep the UI responsive under heavy AI load:

| Process | Role | Trust | Resources |
|---|---|---|---|
| `main` | Lifecycle, windowing, IPC routing, MCP host, auto-update, governor coordinator | privileged | low CPU, low RAM |
| `renderer` (sandboxed) | UI only; no Node integration | untrusted | bounded by governor |
| utility `llm-host` | node-llama-cpp / Ollama client; owns the GPU | privileged | bounded — one hot model at a time |
| utility `ingest` | OCR, segmentation, embedding, layout | privileged | bursty CPU + VRAM |
| utility `db` | SQLite + LanceDB handles | privileged | long-lived, mmap |
| utility `mcp` | MCP stdio host + loopback HTTP | privileged | lightweight |
| sidecar `py-ocr` | PaddleOCR + Surya + Tesseract 5 | privileged | bursty VRAM |
| sidecar `py-xlate` | IndicTrans2 + NLLB-200 | privileged | ~2.5 GB RAM when loaded |
| sidecar `py-sanskrit` | Heritage + parser + aksharamukha | privileged | light |
| sidecar `py-jyotish` | pyswisseph + PyJHora | privileged | light |
| sidecar `py-train` (optional) | PEFT/QLoRA | privileged | heavy — workstation only |

Process lifecycle rules:
1. Every utility/sidecar process is started lazily on first use.
2. Every process has an idle timeout (default 5 minutes) after which it is unloaded if the Governor is in yellow+.
3. Every process is restartable; no state lives only in a worker's memory.
4. Every process reports heartbeats to the Governor every 1 second; missed heartbeats = forced restart.
5. Every process has an OS-level memory cap enforced via `setrlimit` (Unix) or Job Objects (Windows).

## 2.3 Data flow — canonical ingest path

The canonical path for a single document, from user drop to topic-indexed state, traverses 13 stages. Each stage has its own persistence checkpoint; a restart at any stage resumes from the nearest checkpoint.

```
① User drops file on renderer
      │
      ▼
② renderer → IPC → Files service
      ├─ size check (≤ 2 GB)
      ├─ MIME sniff (magic bytes)
      └─ target folder resolved
      │
      ▼
③ Chunked import (L2): 8 MiB chunks → staging + SHA-256 stream
      ├─ checkpoint after every chunk
      ├─ resume token stored in SQLite
      └─ integrity verified on complete
      │
      ▼
④ Source registry (L4): row created with checksum, license flag, provenance, trust state
      │
      ▼
⑤ Format dispatch (D1):
      ├─ PDF with text layer > 70 % coverage → direct extract (PyMuPDF)
      └─ otherwise → OCR path
      │
      ▼
⑥ OCR (D2) — only if needed:
      ├─ PaddleOCR primary (Indic + English)
      ├─ Surya fallback for accuracy
      └─ Tesseract 5 fallback (CPU-only)
      │
      ▼
⑦ Layout analysis (D1):
      ├─ Marker or MinerU → markdown + structured JSON
      └─ verse/commentary/dictionary block tagging
      │
      ▼
⑧ NFC normalization (D3 precondition) — every string
      │
      ▼
⑨ Language + script detection (D3):
      ├─ GlotLID primary (1665 languages)
      ├─ fastText lid.176 fallback
      ├─ per-block tagging (not just document-level)
      └─ confidence scores
      │
      ▼
⑩ Transliteration + Sanskrit NLP (D4) — where relevant:
      ├─ aksharamukha: multi-scheme transliteration
      ├─ sanskrit_parser: sandhi + morphology
      └─ Heritage (local binary): lemma + gloss
      │
      ▼
⑪ Canonical segmentation (D6):
      ├─ verse/sūtra/paragraph/chapter boundaries
      ├─ immutable segment IDs (UUIDv7)
      ├─ parent-child anchors
      └─ write to Parquet shard
      │
      ▼
⑫ Embedding (R1) + sparse weights:
      ├─ BGE-M3 dense (1024-d)
      ├─ BGE-M3 sparse (lexical weights)
      └─ optional ColBERT multi-vectors
      │
      ▼
⑬ Retrieval index publish (R2) + topic candidate extraction (R5):
      ├─ LanceDB IVF_PQ index updated
      ├─ BM25 FTS updated
      ├─ candidate topic edges emitted to queue
      └─ document status = quick-analysis-ready
      │
      ▼
    Document is searchable, grounded-queryable, and available for topic linking.
```

## 2.4 Non-negotiables (design invariants)

These invariants are enforced at design review, code review, and runtime.

### Invariant I1 — Local-first
No production code path may **require** a call to an external network endpoint. The system must be 100 % functional offline. Outbound network calls are permitted only in explicitly user-initiated flows (e.g., "download model pack", "check for updates") and must be guarded by a user-visible confirmation.

### Invariant I2 — The 30 % Free Rule
Under normal workload:
- RAM: host free ≥ 30 % (app uses ≤ 70 %).
- VRAM: GPU free ≥ 20 % (app uses ≤ 80 %).
- CPU: sustained ≤ 70 %.
- Disk I/O: sustained ≤ 70 % of measured sequential bandwidth.

Enforcement: F5 Resource Governor polls every 2 seconds, applies a sticky 3-tick hysteresis, and escalates through green → yellow → orange → red actions (Part 4 §F5).

### Invariant I3 — Deployment portability
Every service defines a pure core + adapter triplet (IPC, HTTP, MCP). The same business logic runs in Electron desktop mode and in a Fastify server mode. A module that embeds IPC or HTTP details in its core is a design-review block.

### Invariant I4 — Citation grounding
Every AI-generated claim shown to the user or exposed via MCP must carry a citation path. Claims without citations are either:
- rejected at post-processing,
- rewritten to explicitly state low confidence,
- or flagged so the UI renders them with a visible "UNGROUNDED" banner.

### Invariant I5 — Immutable corpus
Once a segment is written to a Parquet shard with its ID, it is **never mutated in place**. Corrections go through a new segment version with a superseded link. The canonical source (raw file bytes) is never rewritten.

### Invariant I6 — Reproducibility
Any topic summary, training run, evaluation, or index build must be reproducible given: lockfile SHAs + model SHAs + data shard SHAs + seed. Non-reproducible outputs are treated as defects.

### Invariant I7 — Graceful degradation
If AI is unavailable (Ollama missing, GPU absent, model not installed), every feature must degrade to the best non-AI alternative. Examples:
- Retrieval falls back to BM25 only.
- Topic index shows segments without a summary but with frequency statistics.
- Reader, search, folders, import, and export never require AI to function.

### Invariant I8 — Doctrinal honesty
When texts or traditions disagree, the system **preserves the disagreement**. It does not silently choose a "winning" reading, does not average doctrine, and does not suppress minority traditions. The Compare Traditions Workspace (R7) is the UX manifestation; the invariant is also enforced at the synthesis layer (R6).

### Invariant I9 — Right to forget
The user can delete any document, any annotation, any analysis artifact, any model, any topic, any training dataset, any adapter. Deletion is actual (files + index rows + cached embeddings + derived summaries), not soft. The Recovery Center (L6) provides a preview of what will be deleted before confirmation.

### Invariant I10 — Audit trail
Every state-mutating operation (import, delete, reindex, train, promote adapter, delete personal data) appends to `data/audit.log.jsonl` with an HMAC-chained signature. Log tampering is detectable at startup.

---

# PART 3 — FROZEN STACK MANIFEST

## 3.1 Frozen stack (the only permitted dependencies)

The following stack is **frozen** for TES-R1. Additions require an Amendment (§0.6). Versions listed are **minimums**; newer patch and minor versions within the same major are acceptable unless a CVE exception applies.

### 3.1.1 Shell & runtime

| Component | Frozen choice | Minimum version | Rationale |
|---|---|---|---|
| Desktop shell | **Electron** | 41.0.0 | User-confirmed; 2026 CVE fixes require ≥ 41.0.0 / 40.7.0 / 39.8.1 |
| Packager | **electron-builder** | 24.13.x | Cross-platform target (dmg / nsis / AppImage / deb / rpm) with mature auto-update |
| Build orchestrator | **electron-vite** | latest | React 19 + Vite 6 for renderer + TypeScript for main/preload |
| Node runtime | **Node** | 20 LTS | LTS support through 2026 |
| Package manager | **pnpm** | 9.x | Workspaces, deterministic installs |
| Monorepo | **Turborepo** | 2.x | Remote cache + task graph |

### 3.1.2 Frontend

| Component | Frozen choice | Minimum version | Rationale |
|---|---|---|---|
| UI library | **React** | 19.0 | Actions / useOptimistic / useFormStatus |
| Build | **Vite** | 6.0 | Rolldown-ready |
| Router | **TanStack Router** | 1.x | Fully type-safe |
| Server-state | **TanStack Query** | 5.x | Cache + retries against Portable Bus |
| UI-state | **Zustand** | 4.x | Lightweight global store |
| Components | **shadcn/ui + Radix primitives** | latest | Code-owned, WCAG-backed, AI-agent friendly |
| Styling | **Tailwind CSS** | 4.x | Oxide engine |
| Virtualization | **TanStack Virtual** | 3.x | 10k+ row lists |
| Forms | **react-hook-form + zod** | 7.x / 3.x | Type-safe validation round-tripping Portable Bus schemas |
| Animation | **motion (Framer Motion)** | 11.x | Reduced-motion-aware |
| Icons | **lucide-react** | latest | Open license, tree-shaken |
| PDF viewer | **react-pdf + pdf.js** | 9.x / 4.x | Mature, sandbox-friendly |
| Rich editor | **Tiptap 2** | 2.x | Markdown + ProseMirror |
| Charts | **Recharts** | 2.x | For monitoring dashboards |
| Graphs | **Cytoscape.js** | 3.x | Topic-graph rendering |

### 3.1.3 Backend inside Electron & VPS-portable server

| Component | Frozen choice | Minimum version | Rationale |
|---|---|---|---|
| HTTP/WS | **Fastify** | 5.x | Fastest with plugin ecosystem |
| Schema | **Zod** | 3.23+ | Zero-runtime via TS; the contract language |
| ORM | **Drizzle ORM** | latest stable | Works identically on SQLite + pglite + Postgres |
| Migrations | **drizzle-kit** | latest | Deterministic SQL emission |
| SQLite driver | **better-sqlite3** | 11.x | Synchronous, fastest; built with ICU enabled |
| Encrypted SQLite | **@journeyapps/sqlcipher** (or equivalent) | current | AES-256 at rest |
| Vector DB | **@lancedb/lancedb** | 0.10+ | Mmap, Rust, multi-vector, hybrid |
| Parquet IO | **parquet-wasm** or **hyparquet** | latest | Corpus lake writes + reads |
| Job queue | **better-queue** (SQLite-backed) | 3.x | No Redis; swap to **Graphile Worker** on VPS Postgres |
| Logs | **Pino** | 9.x | JSON, blazing fast, redaction support |
| Tracing | **OpenTelemetry** | 1.x (Node SDK) | Local span store + optional export |
| Secrets | **@napi-rs/keyring** | latest | Modern; keytar is archived |
| FS utilities | **fs-extra**, **chokidar 4** | latest | Robust watch, copy |
| Hash | Node `node:crypto` | — | SHA-256, HMAC |
| ICU | **full-icu** | 72+ | ICU bundled for Devanagari tokenization |

### 3.1.4 AI runtime

| Component | Frozen choice | Rationale |
|---|---|---|
| LLM host (default) | **Ollama** | User-installable; simplest path; JSON API over loopback |
| LLM host (power) | **node-llama-cpp** | Fine VRAM/offload control when Ollama not available |
| Primary chat/reason | **Qwen 3 14B Q4_K_M** default; **Qwen 3 32B Q4** on Tier C opt-in | Best open-weights multilingual incl. Indic |
| Indic paraphrase | **Sarvam-M** (7B) via Ollama | Indic-finetuned |
| Embedding | **BGE-M3** (dense + sparse + multi-vector) | Multilingual + hybrid native |
| Embedding (Ollama lane) | **nomic-embed-text-v2-moe** | MoE, Ollama-friendly, multilingual |
| Reranker (accurate) | **bge-reranker-v2-m3** | Multilingual, strong accuracy |
| Reranker (fast) | **jina-reranker-v2-base-multilingual** | Same quality tier, lower latency |
| Translation (Indic) | **IndicTrans2** (200M distilled + 1B full) | AI4Bharat, 22 Indian languages |
| Translation (non-Indic bridge) | **NLLB-200** 1.3B distilled | For Arabic/CJK later phases |
| OCR primary | **PaddleOCR 2.x** | Broad multilingual incl. Devanagari |
| OCR accuracy | **Surya** | Transformer OCR, high accuracy on Indic scripts |
| OCR CPU fallback | **Tesseract 5** + `tessdata_best` | Offline, CPU, license-clean |
| Layout | **Marker** (Datalab) + **MinerU** fallback | PDF → markdown with structure |
| Language ID | **GlotLID** primary, **fastText lid.176** fallback | 1665 languages, strong Indic |
| Sanskrit parse | **sanskrit_parser** | Sandhi + morphology |
| Sanskrit heritage | **Sanskrit Heritage Reader** (local binary) | Lemmas, gloss, compound analysis |
| Transliteration | **aksharamukha** + **indic_transliteration_py** | Devanagari ↔ IAST ↔ SLP1 ↔ … |
| Astrology | **pyswisseph** (Swiss Ephemeris) + **PyJHora** | Industry-standard; Jyotish yogas/vargas/dashas |
| Training (optional) | **Transformers + PEFT + bitsandbytes + trl** | PEFT/QLoRA |
| Renderer-side tiny models | **@huggingface/transformers** v3 (web/node) | ONNX in-renderer for small inferences |

### 3.1.5 Model Acquisition & Install

This sub-section consolidates **how** the models named in §3.1.4 are obtained, verified, installed, updated, and uninstalled. §3.1.4 says *which* models; §3.3 says the *performance floor* per task; §3.4 says the *license posture*; this §3.1.5 is the operational layer that makes all three reproducible.

#### 3.1.5.1 The three install patterns (frozen)

Every model in GyanGanj is acquired through exactly one of these three patterns. A model that does not fit a pattern is not shippable without an Amendment.

**Pattern A — Bundled with the app.** Shipped as `extraResources` in the electron-builder pipeline (E3). Loaded at first use without any network call. Used only for small, license-clean, version-stable artifacts.

Bundled artifacts in V4:
- Swiss Ephemeris data files (`resources/ephe/`, ~8 MB, 1800–2100 coverage)
- `full-icu` binary (for Devanagari + Indic FTS tokenization)
- Sanskrit Heritage Reader local binary (CeCILL; invoked as process, not linked)
- `tessdata_best` for Tesseract 5 (optional: bundled on desktop; users on constrained installs can defer to Pattern C)
- `fastText lid.176` (≈ 130 MB; bundled on desktop)
- The `node-llama-cpp` native bindings (required for Ollama-less fallback)
- Default MCP prompt files (`prompts/*.md`, versioned)

**Pattern B — Ollama-pulled on demand.** The model is fetched from `ollama.com/library/*` through the Ollama daemon (loopback-only, 127.0.0.1:11434 by default). Triggered by `llm.pull` (Part 6 §6.2) or by the Model Lab UI (§A3). SHA-256 verified by Ollama against its own registry.

Ollama-pulled in V4:
- `qwen3:7b-q4_K_M` · `qwen3:14b-q4_K_M` · `qwen3:32b-q4_K_M` (Tier C opt-in)
- `sarvam-m:7b-q4_K_M`
- `nomic-embed-text-v2-moe`
- Any future community model listed in `FROZEN_STACK.json` with `runtime: "ollama"`

**Pattern C — Model Pack installed via Model Lab.** A signed **Model Pack** — a filesystem directory or `.gspack` archive containing a Model Pack Manifest (§5.4) plus model files — is installed through `model_pack_install` (§A3). The manifest is signature-verified, then every file SHA-256 verified, then the pack is registered in `model_registry` (§5.1) and `model_pack_manifests` (§5.4), and (if the manifest says so) benchmarked.

Packs are sourced from, in priority order:

1. **GyanGanj's own mirror** — `https://releases.gyanganj.app/model-packs/` — curated, signed by Release Engineering, pre-benchmarked on reference hardware, version-pinned. Default source for all first-party packs.
2. **Hugging Face** — `https://huggingface.co/...` — through a pack wrapper produced by GyanGanj's tooling (`pnpm mkpack <hf-repo>`). The wrapper pins a commit SHA, re-signs the manifest, and re-verifies the checksums locally. Users never install raw HF downloads directly.
3. **User-supplied local pack file** — a `.gspack` (zstd-compressed tar) on the user's disk. Useful for air-gapped deployment, institutional distribution, or moving a pack from another machine. Signature still verified against a trusted-publisher list (`settings.pack_publishers_allowlist`).

Model Pack-installed in V4:
- `bge-m3` (full model with dense + sparse + multi-vector heads)
- `bge-reranker-v2-m3`
- `jina-reranker-v2-base-multilingual`
- `IndicTrans2-200M-distilled` and `IndicTrans2-1B`
- `PaddleOCR 2.x` weights (Indic pack)
- `Surya` weights (OCR accuracy rail)
- `GlotLID` (primary language-ID model)
- Any PEFT adapter the user imports or exports (A4 output)
- Future user-authored or community-authored packs

#### 3.1.5.2 Assignment table — per-model install pattern

| Model | Pattern | Source | Approx. size | First-use location |
|---|---|---|---|---|
| Swiss Ephemeris data | A | bundled | 8 MB | P6b Jyotish |
| full-icu | A | bundled | 27 MB | F3 DB tokenization |
| Sanskrit Heritage binary | A | bundled | 40 MB | D4 |
| tessdata_best (core Indic) | A | bundled (optional) | 220 MB | D2 CPU fallback |
| fastText lid.176 | A | bundled | 130 MB | D3 fallback |
| node-llama-cpp bindings | A | bundled | 8 MB | A1 fallback |
| Default MCP prompt files | A | bundled | <1 MB | E2 |
| qwen3:7b-q4_K_M | B | Ollama | 4.4 GB | A1 (Tier A/B default chat floor) |
| qwen3:14b-q4_K_M | B | Ollama | 8.4 GB | A1 (Tier C default chat) |
| qwen3:32b-q4_K_M | B | Ollama | 18.5 GB | A1 (Tier C opt-in) |
| sarvam-m:7b-q4_K_M | B | Ollama | 4.6 GB | A1 Indic paraphrase |
| nomic-embed-text-v2-moe | B | Ollama | 550 MB | R1 (Ollama lane) |
| BGE-M3 | C | GyanGanj mirror | 2.3 GB | R1 (default dense + sparse) |
| bge-reranker-v2-m3 | C | GyanGanj mirror | 2.3 GB | R3 (accurate) |
| jina-reranker-v2-base-multilingual | C | GyanGanj mirror | 1.1 GB | R3 (fast fallback) |
| IndicTrans2-200M distilled | C | GyanGanj mirror | 800 MB | D5 (floor) |
| IndicTrans2-1B | C | GyanGanj mirror | 4.0 GB | D5 (default) |
| PaddleOCR Indic pack | C | GyanGanj mirror | 500 MB | D2 (default OCR) |
| Surya | C | GyanGanj mirror | 1.8 GB | D2 (accuracy rail) |
| GlotLID | C | GyanGanj mirror | 400 MB | D3 (primary) |
| MADLAD-400 (NLLB replacement if §3.4 license decision requires) | C | GyanGanj mirror | 3.0 GB | D5 (non-Indic bridge) |
| User-trained PEFT adapter | C | A4 export | varies | A3 promote → A1 load |

#### 3.1.5.3 Storage layout

All models live under a single root:

```
<APPDATA>/GyanGanj/models/
├── ollama/                          # managed by Ollama daemon; GyanGanj only reads metadata
├── hf/                              # Pattern C extracts here, keyed by org/repo
│   └── BAAI/bge-m3/
│       ├── MANIFEST.json            # our Model Pack Manifest copy
│       ├── config.json              # original HF config
│       ├── model.safetensors
│       └── tokenizer/
├── adapters/                        # PEFT adapters (A4 output)
│   └── {adapter_id}/
│       ├── MANIFEST.json
│       └── adapter_model.safetensors
├── tokenizers/                      # shared tokenizers used across multiple models
└── packs/                           # unpacked staging for active installations
    └── {pack_id}/manifest.json
```

Every active entry has a corresponding `model_registry` row (§5.1) and (where a pack manifest exists) an entry in `model_pack_manifests` (§5.4). Deletion removes files, row, and any cached embeddings/indexes derived from it.

#### 3.1.5.4 Network-call policy (reinforces Invariant I1)

Outbound network calls are permitted only in these flows, each of which shows a user-visible confirmation dialog **before** any bytes leave the machine:

1. Ollama daemon pulling a model (triggered by `llm.pull` or Model Lab action).
2. GyanGanj mirror fetching a Model Pack (triggered by `model_pack_install` with a mirror URL).
3. Hugging Face fetch (only via `pnpm mkpack` developer tool; never from the shipped app's runtime).
4. Auto-update of the app binary (E3).
5. User-initiated "check for updates to installed packs" action in the Model Lab.

Explicitly forbidden:
- Background model pulls. If a model is needed and not installed, the module **fails gracefully** (§3.1.5.8) and surfaces a user-visible action; it does not silently fetch.
- Telemetry pings in any pull flow (Pino redaction list + no analytics SDKs per Part 10).
- Automatic pre-fetching of "recommended" models. Discovery is allowed; download is always user-initiated.
- Any call to a public corpus source from the runtime. Corpus downloads are strictly a developer-side workflow that produces signed packs delivered through Pattern C.

#### 3.1.5.5 Verification

Every install path runs these verifications in order. Failure at any step aborts the install and cleans the partial files.

1. **Transport integrity.** HTTPS with certificate pinning to the known mirror public key (for Pattern C against `releases.gyanganj.app`). Ollama uses its own TLS+checksum flow.
2. **Manifest signature** (Pattern C). The Model Pack Manifest carries a detached signature (Ed25519) over the manifest JSON canonicalized per RFC 8785. Signature must verify against a publisher key in `settings.pack_publishers_allowlist`. Failure → `MODEL_PACK_SIGNATURE_INVALID`.
3. **Manifest schema** (Pattern C). The manifest must parse cleanly against the Zod schema in §5.4. Unknown keys are rejected (schema is `strict()`). Failure → `MODEL_PACK_MANIFEST_INVALID`.
4. **License acceptability.** The `license` field on each model entry must be in the acceptable-license registry (seeded from §3.4). If a license is present that requires additional user action (e.g., Qwen branding attestation), the install halts and surfaces the obligation. Failure → `MODEL_LICENSE_UNACCEPTABLE`.
5. **Hardware fit.** `hardware_requirements` compared against the L5 hardware profile. On shortfall, the user gets a warning with an "install anyway" override (audit-logged). Not an error by default; becomes an error if `Settings > Strict Hardware Gating = on`.
6. **File SHA-256.** Every file in the manifest's `models[].files[]` is hashed after download and compared to the declared SHA-256. Any mismatch → `MODEL_CHECKSUM_FAIL` and the entire pack is rolled back.
7. **Registry insert.** Atomic transaction writes `model_registry` and `model_pack_manifests` rows; on any transaction error, files are also rolled back.
8. **Benchmark** (optional). If `post_install.benchmark_on_install` is true, the pack runs the relevant golden-set excerpt before being marked `default_for_role`. Failure leaves the model installed but **not** default; the user is notified.

#### 3.1.5.6 Setup wizard behavior (P5)

On first run, the Onboarding screen (P5) shows the hardware tier detected in L5 and a three-column recommendation panel:

- **Bundled with app** — always installed; shown for transparency only.
- **Recommended to download now** — Tier-appropriate defaults from §3.1.5.2. Single-checkbox per row with explicit size; "Install selected" kicks off Pattern B/C installs through the job queue.
- **Deferrable** — advanced packs (training, ColBERT, rare-language OCR) with a "Install later from Model Lab" note.

If the user declines all downloads, the app runs in "degraded mode" (§3.1.5.8) and the onboarding flow does not block.

#### 3.1.5.7 Update policy

Models are **never** silently updated. When a newer version of an installed pack is available on the mirror, the Model Lab surfaces a non-intrusive badge. The user decides. When they accept:

1. New pack installs into `models/hf/{org}/{repo}@{new-version}/` alongside the existing version.
2. Registry rows are created; the old version remains.
3. Benchmark runs on the new version.
4. If benchmark passes the golden-set floor, the new version becomes `default_for_role` atomically.
5. The old version is kept for 14 days (configurable) then eligible for L6 garbage collection.

Rollback to the previous version is a one-click action in Model Lab (flips `default_for_role` back).

#### 3.1.5.8 Graceful degradation when a model is missing

Per Invariant I7, every missing model has a defined fallback. These are **non-negotiable** — a module that crashes when its model is missing is a defect.

| Missing | Fallback | User-visible note |
|---|---|---|
| Chat / reason model | Disable AI features (RAG, Topic Index synthesis, compare-narrative). Reader, library, search, folders, drafts, export, numerology, astrology all still work. | Banner in AI Workspace: "Install a chat model to enable AI answers." |
| Embedding model | Retrieval runs BM25-only (no dense lane; no hybrid RRF). | Badge on Search UI: "Semantic search off — install BGE-M3." |
| Reranker | R2 results shown without reranking. | Advanced toggle shows "Rerank: not installed". |
| OCR (all three missing) | Ingest accepts text-layer PDFs / DOCX / EPUB / TXT only; rejects scanned PDFs with `OCR_ENGINE_UNAVAILABLE`. | Upload error card: "This document needs OCR. Install PaddleOCR or Tesseract." |
| Translation | Translation features disabled in UI; Compare Traditions Workspace still works (source-language only). | Panel placeholder: "Install IndicTrans2 to enable." |
| Language ID | Fall back to `script` detection only (Unicode block analysis); routing uses heuristics. | Subtle badge on doc cards: "Language: auto (install GlotLID for accuracy)." |
| PEFT / training stack | Training Lab disabled. | Training Lab screen shows requirements. |
| Swiss Ephemeris (if somehow absent) | P6b disabled entirely. | Handled at bundle time; should not occur at runtime. |

#### 3.1.5.9 Uninstall semantics

`model_pack_uninstall(pack_id)` removes:
- Model files under `models/hf/{org}/{repo}/` (after soft confirmation).
- `model_registry` rows.
- `model_pack_manifests` row.
- Any cached embeddings that were produced **by** this model (if the model is an embedding model); the user is warned and retrieval quality drops until re-embedded.

`model_pack_uninstall` **refuses** when:
- The model is the only source for a role marked as `required` in the user's current workflow (e.g., removing the only chat model while a RAG job is running) → `MODEL_REMOVE_BLOCKED_ROLE_REQUIRED`.
- An active adapter declares this model as its `base_model_id` → `MODEL_REMOVE_BLOCKED_ADAPTER_ACTIVE`. The user must demote the adapter first.

Adapters (A4 output) follow a separate rule: demotion is non-destructive; actual file deletion requires a second "delete files" action in Model Lab. This prevents accidental loss of hours of training.

#### 3.1.5.10 Checksum & provenance tracking

Every installed model — regardless of pattern — writes one row to `model_registry` with:
- `sha256` of its primary weights file (or the Ollama-computed digest for Pattern B, translated to our format).
- `source_url` pointing at where it came from.
- `license` from the manifest (Pattern A/C) or from `FROZEN_STACK.json` (Pattern B).
- `installed_at` timestamp.
- `manifest_id` (FK to `model_pack_manifests`) when Pattern C.

The A3 `model_provenance` MCP tool returns this provenance for any installed model. Reproducible builds (Invariant I6) require that a release's model-SHA set exactly matches the set in `model_registry` on the reference machine.

### 3.1.6 Testing

| Component | Frozen choice | Min version |
|---|---|---|
| Unit + integration | **Vitest** | 3.x |
| Coverage | **@vitest/coverage-v8** | 3.x |
| Component + visual | **Storybook** | 9.x + test runner |
| E2E | **Playwright** with `_electron` | 1.50+ |
| A11y | **@axe-core/playwright**, **pa11y-ci** | latest |
| Performance | **clinic.js**, **autocannon**, **Lighthouse** | latest |
| Security SAST | **Semgrep** (rulesets: p/javascript, p/typescript, p/react, p/owasp-top-10, p/electronjs) | latest |
| Electron security | **Electronegativity** | latest |
| Dependency audit | **pnpm audit** + **Socket.dev CI** | current |
| Mutation testing | **Stryker Mutator** | 8.x (critical paths only) |
| AI eval | **promptfoo** + custom runner against golden sets | latest |
| Load | **k6** | latest |
| Python tests (sidecars) | **pytest** + **pytest-asyncio** + **ruff** + **mypy --strict** | current |

### 3.1.7 CI/CD & release

| Component | Frozen choice |
|---|---|
| CI | **GitHub Actions** (matrix: ubuntu, macos-14, macos-14-large (x64), windows) |
| Signing (macOS) | Apple Developer ID + notarytool |
| Signing (Windows) | **Azure Trusted Signing** (preferred) or EV cert |
| Signing (Linux) | GPG on deb/rpm; AppImage signed |
| Auto-update | **electron-updater** against signed manifest |
| Release artifacts | **Sigstore cosign** (attestations) |
| Artifact registry | Self-hosted (releases.gyanganj.app) or GitHub Releases |

### 3.1.8 Fonts, typography & Indic script rendering *(AMD-002)*

Every user-visible text surface must display Devanagari, Tamil, Bengali, Telugu, Kannada, Gujarati, Gurmukhi, Odia, Malayalam, and Sinhala correctly — including conjunct consonants, vowel marks, and IAST diacritics — on a clean OS install with no prior Indian-language packs installed.

#### 3.1.8.1 Bundled font set (Pattern A — shipped in `extraResources/fonts/`)

| Font file | Scripts covered | Usage |
|---|---|---|
| `NotoSerifDevanagari-Regular.woff2` | Devanagari (Sanskrit, Hindi) | Body text, verses |
| `NotoSerifDevanagari-Bold.woff2` | Devanagari | Headings, topic cards |
| `NotoSansDevanagari-Regular.woff2` | Devanagari | UI labels, badges |
| `NotoSerifTamil-Regular.woff2` | Tamil | Reader, corpus text |
| `NotoSerifBengali-Regular.woff2` | Bengali | Reader, corpus text |
| `NotoSerifTelugu-Regular.woff2` | Telugu | Reader, corpus text |
| `NotoSerifKannada-Regular.woff2` | Kannada | Reader, corpus text |
| `NotoSerifGujarati-Regular.woff2` | Gujarati | Reader, corpus text |
| `NotoSansGurmukhi-Regular.woff2` | Gurmukhi | Reader, corpus text |
| `NotoSerifOdia-Regular.woff2` | Odia | Reader, corpus text |
| `NotoSerifMalayalam-Regular.woff2` | Malayalam | Reader, corpus text |
| `NotoSerifSinhala-Regular.woff2` | Sinhala | Reader, corpus text |
| `NotoSerif-Regular.woff2` | Latin + IAST diacritics | IAST transliteration, UI |
| `NotoSerif-Bold.woff2` | Latin + IAST | Headings |
| `NotoSansMono-Regular.woff2` | Latin | SLP1, code, technical labels |

License: SIL Open Font License 1.1 — no Amendment required. Total bundle: ~14 MB (woff2 compressed). SHA-256s committed to `FROZEN_STACK.json`.

#### 3.1.8.2 CSS @font-face declarations (`packages/ui/styles/fonts.css`)

```css
@font-face {
  font-family: 'NotoSerifDevanagari';
  src: url('app://resources/fonts/NotoSerifDevanagari-Regular.woff2') format('woff2');
  font-weight: 400; font-display: block;
  unicode-range: U+0900-097F, U+1CD0-1CFF, U+A8E0-A8FF;
}
/* Bold, Tamil, Bengali, Telugu, Kannada, Gujarati, Gurmukhi,
   Odia, Malayalam, Sinhala — same pattern, each with correct unicode-range */

:root {
  --font-serif: 'NotoSerif', 'NotoSerifDevanagari', 'NotoSerifTamil',
                'NotoSerifBengali', 'NotoSerifTelugu', 'NotoSerifKannada',
                'NotoSerifGujarati', 'NotoSerifMalayalam', 'NotoSerifOdia',
                'NotoSerifSinhala', Georgia, serif;
  --font-sans:  'NotoSansDevanagari', system-ui, sans-serif;
  --font-mono:  'NotoSansMono', 'Cascadia Code', monospace;
}
body { font-family: var(--font-serif); }
```

`font-display: block` prevents invisible text during load. Electron bundles fonts locally so `unicode-range` is a rendering-engine hint, not a network optimisation.

#### 3.1.8.3 Shaping engine

Electron 41+ embeds Chromium 130+ with **HarfBuzz 8.x**. No additional configuration is needed for conjunct-consonant rendering or vowel-mark placement. The F1 gate script verifies: `parseInt(process.versions.chrome) >= 130`.

#### 3.1.8.4 OS-level fallback chain

| OS | Devanagari fallback | Tamil fallback | IAST fallback |
|---|---|---|---|
| macOS 12+ | Kohinoor Devanagari, ITF Devanagari | Kohinoor Tamil | Georgia |
| Windows 11 | Nirmala UI, Mangal | Latha | Georgia |
| Windows 10 | Nirmala UI | Latha (partial IAST gaps) | Georgia |
| Ubuntu 22+ | Lohit Devanagari, FreeSerif | Lohit Tamil | FreeSerif |
| Fedora 38+ | Lohit Devanagari | Lohit Tamil | DejaVu Serif |

Windows 10 + Latha has known partial IAST diacritic gaps. The font-load verification (§3.1.8.5) surfaces this to users.

#### 3.1.8.5 Font-load verification on startup

Before showing the main window, the main process runs a headless canvas width-measurement check against the Devanagari conjunct `क्ष` (U+0915 U+094D U+0937). If the measured width equals the sum of individual glyph widths (indicating shaping failure), the app shows a banner:

> "Indic script rendering may be limited on this system. [Fix — reinstall fonts]"

The fix action runs a bundled font-reinstall wizard that copies woff2 files to the OS font directory and triggers a re-check.

#### 3.1.8.6 Visual regression test fixtures *(Part 7 §7.5 sub-layer)*

Playwright screenshot + pixelmatch comparison against committed goldens in `fixtures/visual/font-rendering/golden/`:

| Fixture | Content | Tolerance |
|---|---|---|
| `VR-DEV-01` | `क्ष` conjunct at 48 px | ≤ 0.1 % pixel diff |
| `VR-DEV-02` | RV 1.1.1 first pāda, full verse | ≤ 0.2 % |
| `VR-TAM-01` | Tamil syllable `க்ஷ` + vowel marks | ≤ 0.1 % |
| `VR-IAST-01` | `dharmasaṃsthāpanāya` with all diacritics | ≤ 0.1 % |
| `VR-MIX-01` | Mixed Devanagari + IAST + English paragraph | ≤ 0.3 % |
| `VR-WIN10` | Same on Windows 10 CI runner (Latha fallback) | ≤ 2.0 % |

Golden screenshots protected by Rule 14. CI generates diff images in `test-results/visual/` on failure.



These are intentionally excluded. An agent that re-proposes them must first justify in the LEDGER and pass an Amendment.

| Proposed | Rejected because |
|---|---|
| **Tauri** as shell | User explicitly chose Electron; Tauri's Node-native module story is weaker for local AI (node-llama-cpp, transformers.js, pdfium bindings) |
| **Python FastAPI** as main backend | Electron + Node main process is the natural fit; Python is retained only as sidecars for ecosystem-specific libraries (OCR, Indic translation, pyswisseph, PEFT) |
| **ChromaDB** at rest | V4 doc itself calls this a migration bridge; LanceDB is better on mmap, hybrid, and scale |
| **pgvector** | Would require Postgres as a hard dependency in desktop mode |
| **Milvus Lite** | Python-first; awkward Node embedding |
| **Zustand alone** (no TanStack Query) | Needed both: Zustand for UI, Query for Portable Bus cache |
| **Redux Toolkit** | Overweight for this app; Zustand is enough |
| **keytar** | Archived; @napi-rs/keyring replaces it |
| **Spectron** | Dead project; Playwright-Electron replaces it |
| **EasyOCR** | Slower + weaker on Indic than Surya + Paddle |
| **DeepSeek-OCR** | GPU-heavy; licensing posture uncertain for commercial desktop use |
| **Llama 3.3 / Gemma 3** as default chat | Weaker on Indic than Qwen 3; Gemma can be a Tier A fallback but not default |
| **Phi-4** as default | English-biased |
| **Jina embeddings v3** | Good but slightly weaker Indic sparse than BGE-M3 |
| **Prisma ORM** | Heavier; migration engine is a separate process; Drizzle is simpler for this monorepo |
| **BullMQ** | Requires Redis; rejected on desktop; kept out entirely to avoid split stack |
| **pg-boss** | Postgres-only; we don't want Postgres as a hard dep |
| **React Router v7** | TanStack Router's type safety is stronger |
| **Expo Router** on desktop | Not a fit |
| **Jest** | Slower ESM story than Vitest |
| **Cypress Electron** | Weaker Electron support than Playwright |
| **MCP SDK v2 (in flux)** | Stay on v1.x until v2 is production-stable; re-evaluate post-launch |

## 3.3 Model floor — minimum viable matrix

Every AI task has a declared **model floor** (the smallest model that passes the golden set at a defined threshold). Shipping with a model below the floor is a Rule 5 violation.

| Task | Floor model | Quant | Floor threshold | Workstation default |
|---|---|---|---|---|
| Grounded chat (English) | Qwen 3 7B | Q4_K_M | ≥ 0.80 faithfulness on SSGS-EN | Qwen 3 14B Q4_K_M |
| Grounded chat (Indic) | Qwen 3 7B | Q4_K_M | ≥ 0.78 faithfulness on SSGS-IN | Qwen 3 14B Q4_K_M |
| Paraphrase (Indic) | Sarvam-M 7B | Q4_K_M | ≥ 0.80 BLEU-aligned | Sarvam-M 7B Q4_K_M |
| Embedding | BGE-M3 | F16 | ≥ 0.85 recall@10 on IOGS | BGE-M3 F16 |
| Reranker | jina-reranker-v2-base-multi | F16 | +10 % nDCG vs no rerank | bge-reranker-v2-m3 F16 |
| Translation (Indic) | IndicTrans2 200M distilled | F16 | chrF ≥ 50 on FLORES | IndicTrans2 1B F16 |
| OCR (Devanagari) | Tesseract 5 `tessdata_best` | — | CER ≤ 12 % | PaddleOCR + Surya ensemble, CER ≤ 6 % |
| Language ID | fastText lid.176 | F16 | acc ≥ 0.95 | GlotLID + fastText fallback |

## 3.4 License posture (hard decisions)

License conflicts are the #1 silent launch killer for products like this. These are frozen decisions.

| Dependency | License | Decision | Action gate |
|---|---|---|---|
| **Swiss Ephemeris** | AGPL-3.0 **or** SE Professional (paid) | **Purchase SE Professional** (approx. CHF 750/dev). Non-negotiable if GyanGanj is shipped under a non-AGPL license. | F1 gate — purchase receipt in `docs/licenses/` |
| **PyJHora** | AGPL | Same AGPL conflict if closed-source. Reimplement the subset used (dashas, vargas, yogas) **or** ship under AGPL. | P6b gate — either "open source GyanGanj" decision or "reimplement" ticket closed |
| **Surya** | GPL-3.0 (datalab-to/surya) | Commercial use allowed for organizations under USD 5M rev; above that, contact Datalab. | L3 gate — revenue-attestation on record |
| **Marker** | GPL-3.0-or-later | Same posture as Surya. | D2 gate |
| **PaddleOCR** | Apache-2.0 | Free for commercial use. | No gate |
| **Tesseract 5** | Apache-2.0 | Free for commercial use. | No gate |
| **IndicTrans2** | MIT | Free. | No gate |
| **NLLB-200** | CC-BY-NC-4.0 (non-commercial)! | **Do NOT ship as primary translation** for commercial. Either: (a) ship under non-commercial license, (b) gate NLLB as "optional user-installed", (c) replace with MADLAD-400 (Apache-2.0) for commercial bridging. | D5 gate — decision logged before shipping |
| **BGE-M3** | MIT | Free. | No gate |
| **bge-reranker-v2-m3** | Apache-2.0 | Free. | No gate |
| **nomic-embed-text v2 MoE** | Apache-2.0 | Free. | No gate |
| **Qwen 3** | Qwen license (permissive, commercial allowed with branding) | Free for commercial; follow branding rules. | F1 gate — branding attestation |
| **Sarvam-M** | Apache-2.0 | Free. | No gate |
| **Sanskrit Heritage Reader** | CeCILL (French GPL-style) | Ship the binary as an external helper invoked over IPC, not as a linked library; call as a process only. | D4 gate |
| **sanskrit_parser** | MIT | Free. | No gate |
| **indic_transliteration_py / aksharamukha** | MIT | Free. | No gate |
| **CLTK** | MIT | Free. | No gate |
| **PEFT / Transformers / trl** | Apache-2.0 | Free. | No gate |
| **bitsandbytes** | MIT | Free. | No gate |
| **LanceDB** | Apache-2.0 | Free. | No gate |
| **Electron** | MIT | Free. | No gate |
| **GRETIL / SARIT / DCS / SuttaCentral / 84000** | Varies per corpus | **Per-corpus licensing review** before import; entries in `SOURCE_LICENSES.md`. Never auto-import. | L4 gate per corpus |

## 3.5 Version floor enforcement

A file `FROZEN_STACK.json` at repo root enumerates every dependency with its minimum version and license. A CI gate (`scripts/gates/stack.ts`) validates:

1. Every dependency in `package.json` / `pnpm-lock.yaml` / `requirements*.txt` is listed in `FROZEN_STACK.json`.
2. Installed versions are ≥ declared minimum.
3. Actual license matches declared license (via `license-checker` + `pip-licenses`).
4. No dependency on a deny-list is present.

An unlisted dependency in a PR is an automatic red gate.

---

# PART 4 — MODULE REGISTRY

## 4.1 How to read this part

Every module follows the same 12-field template. The template is the contract. A module specification missing any field is itself a defect.

```
M{id} — {name}
  Category      : {F|L|D|R|A|P|E}
  Priority      : {P0|P1|P2}
  Depends on    : {list of upstream module ids, must be GATE-GREEN first}
  Blocks        : {list of downstream module ids}
  DoR           : {checklist of what must exist before work starts}
  Contract      : {Zod schemas for inputs and outputs}
  MCP interface : {tool names and roles}
  Files         : {key file paths}
  Test matrix   : {counts + golden datasets}
  Budget        : {RAM, VRAM, latency}
  Security      : {module-specific items}
  Gate          : {machine-verifiable exit criteria}
  Receipt       : {required signers}
```

**Priorities** are read strictly:

- **P0** — launch-blocking. Release does not ship without it.
- **P1** — launch-critical. Release may ship without it only with explicit PO + SM sign-off and a documented known-gap post-launch plan.
- **P2** — post-launch module. Included in the TES so that its contracts exist from day one and its module ID is reserved.

## 4.2 Module registry (master table)

The **Categories** are: **F**=Foundation, **L**=Library/Import, **D**=Document processing, **R**=Retrieval/Topic, **A**=AI/Reasoning, **P**=Presentation, **E**=Extensions.

| ID   | Name                                              | Cat | Pri | Depends on              | V3 trace | V4 trace    |
|------|---------------------------------------------------|-----|-----|-------------------------|----------|-------------|
| F1   | Project bootstrap & Electron shell hardening      | F   | P0  | —                       | §5       | §28         |
| F2   | Portable Bus (deployment-portability layer)       | F   | P0  | F1                      | —        | §8          |
| F3   | Control-plane DB (SQLite + Drizzle + SQLCipher)   | F   | P0  | F1                      | §4       | §13, §21    |
| F4   | Corpus Lake (Parquet + LanceDB + shard manifest)  | F   | P0  | F1, F3                  | —        | §10, §13    |
| F5   | Resource Governor (30 % free floor, tiered mem)   | F   | P0  | F1                      | §10.5    | §14         |
| F6   | Observability (Pino + OTel + crash reporter)      | F   | P0  | F1, F3                  | §10.5    | §14         |
| F7   | Background Job System (better-queue + checkpoint) | F   | P0  | F3, F5, F6              | §10.3    | §14         |
| L1   | Folder-first Library Manager                      | L   | P0  | F1, F2, F3              | §6.2     | §18.2       |
| L2   | 2 GB Resumable Chunked Uploads                    | L   | P0  | F3, F5, F7              | §6.3     | §18.1       |
| L3   | Corpus Import Studio (V4-01)                      | L   | P0  | L1, L2, F4              | —        | §18.1       |
| L4   | Source Registry + Provenance + License Registry   | L   | P0  | F3, L3                  | —        | §12.1, §23  |
| L5   | Settings / Preferences / Hardware Profile         | L   | P0  | F1, F3                  | §6.9     | §19         |
| L6   | Recovery & Integrity Center (V4-14)               | L   | P0  | F3, F4, F6, F7          | §10.5    | §18.14      |
| D1   | Document Ingest Pipeline                          | D   | P0  | L2, L3, F5, F7          | §6.4     | §12.A-D     |
| D2   | OCR Service (PaddleOCR + Surya + Tesseract)       | D   | P0  | F5, F7                  | —        | §11.4, §18  |
| D3   | Language & Script Intelligence                    | D   | P0  | D1                      | §6.4     | §18.3       |
| D4   | Sanskrit NLP (sandhi, samasa, transliteration)    | D   | P0  | D3                      | §6.4     | §11.3       |
| D5   | Translation (IndicTrans2 + NLLB gate + Sarvam-M)  | D   | P1  | D3, F5                  | —        | §11.3       |
| D6   | Canonical Segmenter                               | D   | P0  | D1, D3, D4              | —        | §18.4       |
| R1   | Embedding Service (BGE-M3, nomic, hybrid)         | R   | P0  | F4, F5                  | —        | §11.2, §16  |
| R2   | Hybrid Retrieval (BM25 + dense + sparse + RRF)    | R   | P0  | F4, R1                  | §6.7     | §18.5       |
| R3   | Reranking (bge-reranker-v2-m3 / jina v2)          | R   | P0  | R2, F5                  | —        | §11.2       |
| R4   | Cross-text Co-reference Engine                    | R   | P0  | D6, R2, R3              | —        | §18.6       |
| R5   | Topic/Entity Extraction + Graph Storage           | R   | P0  | R4, F4                  | —        | §12.E, §18  |
| R6   | Global Topic Index (V4-07) — **flagship**         | R   | P0  | R5, A2                  | —        | §15, §18.7  |
| R7   | Compare Traditions Workspace                      | R   | P0  | R6                      | —        | §18.8       |
| A1   | Local LLM Orchestration (Ollama + llama.cpp)      | A   | P0  | F5                      | §4       | §16         |
| A2   | AI Workspace / RAG + grounded Q&A                 | A   | P0  | R2, R3, A1              | §6.5     | §18.9       |
| A3   | Model Lab                                         | A   | P0  | A1, L6                  | —        | §18.10      |
| A4   | Dataset Builder + Training Lab (PEFT/QLoRA)       | A   | P1  | R1, A1, A3              | —        | §18.11      |
| P1   | Reader + Annotations + Highlights                 | P   | P0  | L1, D1                  | §6.6     | §19.4       |
| P2   | Unified Search UI                                 | P   | P0  | R2, R3                  | §6.7     | §19.2       |
| P3   | Drafts + Citations + Export                       | P   | P0  | P1, A2                  | §6.8     | §19         |
| P4   | Job Monitor + Resource Monitor                    | P   | P0  | F5, F6, F7              | —        | §18.13      |
| P5   | Onboarding + Hardware Fit Check                   | P   | P0  | F5, L5                  | §6.1     | §19.2       |
| P6a  | Numerology engines (Chaudhry, Lo Shu, Bender)     | P   | P1  | F3                      | —        | (mem)       |
| P6b  | Jyotish (Swiss Ephemeris + PyJHora sidecar)       | P   | P1  | F3, F5                  | —        | (mem)       |
| E2   | MCP Server (stdio + loopback HTTP)                | E   | P0  | F2, all P0 services     | §6.11    | §27         |
| E3   | Release Pipeline (signing, notarization, update)  | E   | P0  | all P0 modules          | §13      | §28         |
| E4   | V3 Importer (post-launch; not launch-blocking)    | E   | **P2** | L1, L2, L3, D1, D6   | —        | *(AMD-014 — demoted from launch)* |
| **F8**   | **Scheduled Auto-Backup**                         | **F** | **P0** | **F3, F6, F7, L6**   | —        | *(AMD-014)* |
| **L7**   | **Corpus Statistics Dashboard**                   | **L** | **P0** | **L1, F3, F4**       | —        | *(AMD-014)* |
| **L8**   | **Corpus Discovery & Guided First Import**        | **L** | **P0** | **L3, L4**           | —        | *(AMD-014)* |
| **L9**   | **Study Collections & Reading Progress**          | **L** | **P1** | **L1, P1**           | —        | *(AMD-014)* |
| **P7**   | **Keyboard Shortcut System**                      | **P** | **P0** | **F2, I1**           | —        | *(AMD-014)* |
| **P8**   | **Theme Engine (Light/Dark/Sepia/Hi-Contrast)**   | **P** | **P0** | **F1, L5**           | —        | *(AMD-014)* |
| **P9**   | **Offline Documentation Hub**                     | **P** | **P0** | **F1**               | —        | *(AMD-014)* |
| **I1**   | **i18n shell (English-only at v1.0)**             | **P**   | **P1**  | **F1**                   | —        | *(AMD-003)* |

> **Module count:** 38 entries with P6a/P6b split and Amendment trace. The "33 modules" number in §1.3 counts P6a+P6b as one logical module P6 and as a post-launch module; the split representation here is for implementation granularity.

## 4.3 Dependency graph (textual adjacency list)

The graph is a DAG. Cycles are illegal; CI verifies acyclicity on every PR that touches `STATE.md` or any module spec.

```
F1 ← (nothing)
F2 ← F1
F3 ← F1
F4 ← F1, F3
F5 ← F1
F6 ← F1, F3
F7 ← F3, F5, F6

L1 ← F1, F2, F3
L2 ← F3, F5, F7
L3 ← L1, L2, F4
L4 ← F3, L3
L5 ← F1, F3
L6 ← F3, F4, F6, F7

D1 ← L2, L3, F5, F7
D2 ← F5, F7
D3 ← D1
D4 ← D3
D5 ← D3, F5
D6 ← D1, D3, D4

R1 ← F4, F5
R2 ← F4, R1
R3 ← R2, F5
R4 ← D6, R2, R3
R5 ← R4, F4
R6 ← R5, A2
R7 ← R6

A1 ← F5
A2 ← R2, R3, A1
A3 ← A1, L6
A4 ← R1, A1, A3

P1 ← L1, D1
P2 ← R2, R3
P3 ← P1, A2
P4 ← F5, F6, F7
P5 ← F5, L5
P6a ← F3
P6b ← F3, F5

E2 ← F2, {all P0 services}
E3 ← {all P0 modules}
E4 ← L1, L2, L3, D1, D6
I1 ← F1
F8 ← F3, F6, F7, L6                              # [AMD-014] auto-backup scheduler
L7 ← L1, F3, F4                                   # [AMD-014] corpus stats dashboard
L8 ← L3, L4                                       # [AMD-014] corpus discovery + first import
L9 ← L1, P1                                       # [AMD-014] study collections
P7 ← F2, I1                                       # [AMD-014] keyboard shortcuts
P8 ← F1, L5                                       # [AMD-014] theme engine
P9 ← F1                                           # [AMD-014] offline docs
P1.1 ← P1                                         # [AMD-014] annotation manager
P2.1 ← P2                                         # [AMD-014] saved search queries
P3.1 ← P3                                         # [AMD-014] citation export (Zotero/RIS)
L5.1 ← L5, L6                                     # [AMD-014] data directory migration
                                    # [AMD-003] i18n shell; P1, P2, P3, P4, P5 depend on t() existing
```

The topological order determined by this graph dictates sprint planning (Part 8 §8.4).

## 4.4 Module specifications (F-tier — Foundations)

The seven foundation modules exist before anything else can meaningfully begin. Their combined completion is **Sprint-0 through Sprint-1** work; nothing else ships until all seven are `GATE-GREEN`.

---

### F1 — Project bootstrap & Electron shell hardening

**Category:** Foundation **· Priority:** P0 **· Depends on:** —

**Purpose.** Stand up the monorepo, Electron shell (main + preload + renderer), CI skeleton, Frozen Stack Manifest, signing infrastructure stubs, and a locked-down BrowserWindow. This is the module that makes every other module possible.

**Depends on:** nothing. This is the root.

**Blocks:** F2, F3, F4, F5, F6, L1, L5, and transitively everything else.

**Definition of Ready (DoR):**
- [ ] Electron major version fixed in `FROZEN_STACK.json` (≥ 41.0.0).
- [ ] Monorepo layout agreed: `apps/desktop`, `packages/{core,contracts,ui,mcp,shared}`.
- [ ] GitHub org + repo created with branch protection rules: signed commits required, PR review required, CI required, no force-push.
- [ ] Apple Developer account + Azure Trusted Signing subscription confirmed (screenshots in `docs/licenses/`).
- [ ] `.nvmrc` / `.tool-versions` pinned to Node 20 LTS + pnpm 9.x.
- [ ] Decision logged in LEDGER: Electron chosen over Tauri (user confirmation reference).
- [ ] Qwen 3 license attestation file drafted (branding compliance).
- [ ] Model acquisition plan per §3.1.5 reviewed and filed (evidence: LEDGER entry referencing chosen Pattern-B and Pattern-C sets). *[AMD-001]*

**Contract — `packages/contracts/app/version.ts`:**
```ts
import { z } from "zod";
export const AppVersion = z.object({
  version: z.string().regex(/^\d+\.\d+\.\d+(-[A-Za-z0-9.\-]+)?$/),
  channel: z.enum(["alpha","beta","rc","stable"]),
  electron: z.string(),
  node: z.string(),
  buildId: z.string(),
  gitSha: z.string().regex(/^[0-9a-f]{40}$/),
});
export const AppMetrics = z.object({
  uptimeMs: z.number().int().nonnegative(),
  mainRss: z.number().int().nonnegative(),
  rendererCount: z.number().int().nonnegative(),
  utilityCount: z.number().int().nonnegative(),
});
```

**MCP interface:** `app_get_version`, `app_get_metrics` (both read-only).

**Key files:**
```
apps/desktop/
  electron/
    main.ts                     # BrowserWindow, sandbox, CSP, update coordinator
    preload.ts                  # contextBridge — NAMED FUNCTIONS ONLY
    fuses.ts                    # Electron fuses configuration
    security/
      csp.ts                    # CSP builder
      ipc-guard.ts              # zod-validated IPC wrapper
    update/
      updater.ts                # electron-updater wiring (disabled stub at F1)
    windows/
      main-window.ts
  src/                          # renderer React app
FROZEN_STACK.json
turbo.json
pnpm-workspace.yaml
scripts/
  gates/F1.ts
  gates/stack.ts
```

**Mandatory hardening (Electron — non-negotiable):**
```ts
// electron/main.ts (verbatim required)
app.enableSandbox();
const win = new BrowserWindow({
  webPreferences: {
    preload: path.join(__dirname, "preload.js"),
    contextIsolation: true,
    sandbox: true,
    nodeIntegration: false,
    nodeIntegrationInWorker: false,
    nodeIntegrationInSubFrames: false,
    webSecurity: true,
    allowRunningInsecureContent: false,
    webviewTag: false,
    safeDialogs: true,
  },
});
win.webContents.setWindowOpenHandler(() => ({ action: "deny" }));
win.webContents.on("will-navigate", (e, url) => {
  if (!url.startsWith("app://")) e.preventDefault();
});
```

Electron fuses (must be set at build time in `electron-builder` config):
- `runAsNode: false` · `enableCookieEncryption: true` · `enableNodeOptionsEnvironmentVariable: false` · `enableNodeCliInspectArguments: false` · `enableEmbeddedAsarIntegrityValidation: true` · `onlyLoadAppFromAsar: true` · `loadBrowserProcessSpecificV8Snapshot: true` · `grantFileProtocolExtraPrivileges: false`.

**Test matrix:**

| Layer | Count | Notes |
|---|---|---|
| Unit (main) | ≥ 15 | CSP builder, IPC guard, fuses validator |
| Unit (preload) | ≥ 8 | `contextBridge` exposes only whitelisted functions |
| Integration (Electron startup) | ≥ 6 | BrowserWindow opens with all hardening flags, CSP header present |
| E2E (Playwright-Electron) | ≥ 5 | App launches; `window.require` undefined; `ipcRenderer` undefined; navigation denied to external URL; file:// denied |
| Security SAST | ≥ 10 rules | Electron-specific Semgrep + Electronegativity CI output triaged |
| Perf | cold start ≤ 3 s on M4 Max, ≤ 5 s on baseline workstation |

**Performance budget:**
- Main process RSS at idle ≤ 200 MB.
- Renderer RSS at idle ≤ 300 MB (empty shell).
- Cold start p95 ≤ 3 s on M4 Max, p95 ≤ 5 s on RTX 4090 / 64 GB Windows.

**Security — F1-specific:**
- No dynamic `require()`.
- No `eval`, no `new Function(str)`.
- No remote DevTools in production builds.
- No `allowOpenerForNewWindow`.
- CSP: `default-src 'self' app:; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self' data:; connect-src 'self' http://127.0.0.1:*; frame-src 'none'; object-src 'none';`.
- All IPC channel names are listed in `packages/contracts/ipc-catalog.ts`; the main process rejects any invoke on an unknown channel.

**Completion Gate (F1):**

The `scripts/gates/F1.ts` script must verify, in this order:
1. `FROZEN_STACK.json` present and valid JSON schema.
2. Electron version satisfies `>=41.0.0` and does not match any known-vulnerable version.
3. `electron-builder` config has the 8 required fuses set.
4. BrowserWindow instantiation options are set per the mandatory block above (static analysis against `electron/main.ts`).
5. Preload file uses `contextBridge.exposeInMainWorld` and exposes only named functions (no raw `ipcRenderer` leak).
6. CSP header is present on page-load response via Playwright E2E.
7. `window.require` / `window.process` are `undefined` in the renderer.
8. Electronegativity report has zero unsuppressed high-severity findings.
9. Cold-start Playwright benchmark ≤ 3 s (M4 Max) or ≤ 5 s (baseline). *[AMD-005]*
10. **Font-load verification:** bundled Noto fonts load; canvas width-measurement of `क्ष` confirms HarfBuzz shaping; visual regression VR-DEV-01 passes. *[AMD-002]*
11. **Safe-mode trigger:** startup-crash-counter logic present; Playwright crash-injection test enters Safe Mode after 2 consecutive crashes; Recovery Shell renders all 5 actions; clean boot resets counter. *[AMD-006]*
12. All Part 7 tests for F1 green; coverage ≥ 95 % line / 90 % branch.

**F1 safe-mode boot specification** *(AMD-006):*

A side-channel file `<APPDATA>/GyanGanj/startup-crash-counter.json` records consecutive launch failures:
```json
{ "count": 2, "last_crash_at": "2026-11-19T12:34:56Z", "first_crash_at": "2026-11-19T12:30:00Z" }
```
Written before main window opens; cleared after renderer ready + DB connection confirmed. If `count ≥ 2` within a 10-minute window, Safe Mode activates. Safe Mode: skips all Python sidecars, LanceDB mount, and Ollama connection; opens only the SQLite control-plane DB; shows a **Recovery Shell** with five actions:
1. Run integrity scan (L6).  2. View crash log (AMD-004 local log).  3. Clear model cache.  4. Reset settings to defaults (user content untouched).  5. Open normally anyway (bypass — audit-logged, banner shown).

On integrity-scan pass: "Resume normally" button appears and resets counter.

**Completion Receipt signers:** Tech Lead + Security Lead + QA Lead.

---

**Sub-module F1.1 — Portable Runtime Bundle** *(AMD-013)*

**Purpose.** Verify, on every startup, that the Portable Python Runtime (§3.1.9) is intact
and all required sidecar wheels load. Emits a structured health signal to P5.1 and P4.

**Health probe (`scripts/health/python-probe.ts`):**

```ts
// Spawned after AMD-007 SHA256SUMS check passes.
const REQUIRED_IMPORTS = ["pyswisseph","paddleocr","fasttext",
  "indic_transliteration","aksharamukha","sanskrit_parser"];

export interface ProbeResult {
  ok: boolean; python_version: string;
  imports_ok: string[];
  imports_failed: { name: string; error: string }[];
  elapsed_ms: number;
}
// Full implementation: AMD-013 §B.1
```

Result written to `settings` key `system_python_health` with timestamp.
Result served to P5.1 at startup and on-demand via `GET /v2/health/python`.

**F1 DoR additions *(AMD-013)*:**
- `[ ] F1.1 health probe script committed; runs in < 5 s; result in system_python_health.`
- `[ ] P5.1 reads system_python_health correctly.`

**F1 Gate item 14:** `F1.1 probe: ok=true on clean machine; < 5 s; pyswisseph, paddleocr, fasttext all import; result in settings key. [AMD-013]`

**Tests (≥ 8 new):** ok on clean install; failed with structured error on missing wheel;
< 5 s on Tier C, < 15 s on Tier A; settings key updated; P5.1 reads it correctly.



---

### F2 — Portable Bus (deployment-portability layer)

**Category:** Foundation **· Priority:** P0 **· Depends on:** F1

**Purpose.** Define the transport-abstracted "bus" that every service's adapter hooks into. One business logic; three transports (IPC, HTTP, MCP). This is the load-bearing abstraction that makes Invariant I3 real.

**Blocks:** every module with a service.

**DoR:**
- [ ] F1 `GATE-GREEN`.
- [ ] Contract authoring guidelines approved (Zod-only, no ad-hoc JSON shapes).
- [ ] IPC channel registry pattern agreed (`packages/contracts/ipc-catalog.ts`).
- [ ] HTTP route naming convention agreed (`/v2/{service}/{action}`; SSE for streams).
- [ ] MCP tool naming convention agreed (`{service}_{verb}`, snake_case).
- [ ] Error code registry initialized (Appendix B).

**Contract — the bus itself:**
```ts
// packages/core/bus/types.ts
import type { z } from "zod";

export interface Call<I, O> {
  name: string;                       // e.g., "rag.query"
  input: z.ZodType<I>;
  output: z.ZodType<O>;
  streaming?: false;
}
export interface Stream<I, O> {
  name: string;
  input: z.ZodType<I>;
  output: z.ZodType<O>;                // single chunk shape
  streaming: true;
}
export type Endpoint<I = unknown, O = unknown> = Call<I,O> | Stream<I,O>;

export interface Bus {
  call<I,O>(e: Endpoint<I,O>, input: I): Promise<O>;
  stream<I,O>(e: Stream<I,O>, input: I, onChunk: (c: O)=>void): Promise<void>;
}
```

**Adapters (three per service):**
```ts
// packages/adapters/ipc/register.ts  — in main process
// packages/adapters/http/register.ts  — in Fastify server (VPS mode)
// packages/adapters/mcp/register.ts   — in MCP server
```

All three adapters consume the same pure `service.ts` and the same contract. Renderer calls `bus.call(endpoint, input)` without knowing which transport is under it.

**MCP interface:** bus itself has no MCP surface; MCP is merely one of its adapters.

**Test matrix:**
- ≥ 20 unit tests across contract parsing, IPC round-trip, HTTP round-trip, MCP round-trip, streaming semantics, error propagation, cancellation semantics.
- ≥ 8 integration tests: identical input through IPC vs HTTP returns identical output.
- 100 % coverage on `bus/` directory (this is load-bearing).

**Performance budget:**
- IPC call overhead ≤ 0.5 ms p95.
- HTTP localhost call overhead ≤ 2 ms p95.
- Streaming first-byte latency ≤ 20 ms.

**Security:**
- Every adapter validates input with `input.parse()` before dispatch; reject with `ERR_CONTRACT_INPUT` on failure.
- Every adapter validates output with `output.parse()` before return; reject with `ERR_CONTRACT_OUTPUT` on failure (this catches service bugs).
- HTTP adapter binds `127.0.0.1` only in desktop mode; VPS mode binds per configuration with mandatory TLS.

**Gate (F2):**
1. Round-trip equivalence test (IPC vs HTTP vs MCP) passes for 20 representative endpoints.
2. `bus/` coverage = 100 %.
3. `packages/contracts/` fully typed; `pnpm typecheck` clean.
4. No endpoint bypasses the adapter layer (grep for raw `ipcMain.handle`/`app.post` outside `adapters/` fails CI).
5. Error code registry matches Appendix B.

**Receipt signers:** Tech Lead + Backend Lead.

---

### F3 — Control-plane DB (SQLite + Drizzle + SQLCipher)

**Category:** Foundation **· Priority:** P0 **· Depends on:** F1

**Purpose.** Everything relational that isn't a corpus segment: folders, documents (metadata only; raw file bytes live in content-addressed store), tags, upload sessions, jobs, checkpoints, source registry, model registry, topic registry, summary versions, adapter registry, training runs, evaluation runs, device pairs, audit events, settings, user profile.

**Blocks:** L1, L2, L3, L4, L5, L6, F4, F6, F7.

**DoR:**
- [ ] F1 `GATE-GREEN`.
- [ ] Schema designed (Part 5).
- [ ] SQLCipher key derivation strategy approved (passphrase → Argon2id → DEK; DEK stored in OS keychain).
- [ ] Migration naming convention: `migrations/NNNN_{slug}.sql` (4-digit, zero-padded, monotonic).
- [ ] Decision logged: synchronous better-sqlite3 (one main DB handle in the `db` utility process).

**Contract — schema excerpt (see Part 5 for full):**
```ts
// packages/core/db/schema.ts
import { sqliteTable, text, integer, index, uniqueIndex } from "drizzle-orm/sqlite-core";
export const folders = sqliteTable("folders", {
  id: text("id").primaryKey(),              // UUIDv7
  parentId: text("parent_id"),
  name: text("name").notNull(),
  sortIndex: integer("sort_index").notNull().default(0),
  color: text("color"),
  icon: text("icon"),
  createdAt: integer("created_at").notNull(),
  updatedAt: integer("updated_at").notNull(),
}, t => ({
  byParent: index("idx_folders_parent").on(t.parentId),
  uniqInParent: uniqueIndex("uniq_folders_parent_name").on(t.parentId, t.name),
}));
// … 25 more tables; full in Part 5
```

**MCP interface:** `db_vacuum`, `db_stats` (read-only diagnostics).

**Test matrix:**
- Migration up-and-down (where down is defined) reversibility tests for every migration.
- Foreign-key enforcement tests for every relation.
- SQLCipher lock/unlock round trip.
- Concurrent read (parallel renderer reads) while single writer.
- WAL checkpoint behavior.
- Backup/restore round-trip.
- ≥ 60 tests total; ≥ 95 % coverage on `db/`.

**Performance budget:**
- Open+unlock at start: ≤ 500 ms.
- Folder-tree read (1,000 folders): p95 ≤ 80 ms.
- Upsert document row: p95 ≤ 3 ms.
- DB file footprint at 10k docs: ≤ 500 MB.

**Security:**
- SQLCipher page size 4096, KDF iter ≥ 256_000, HMAC ON.
- `PRAGMA foreign_keys=ON` enforced on every connection.
- `PRAGMA journal_mode=WAL`.
- `PRAGMA synchronous=NORMAL` (WAL-safe, faster than FULL; acceptable with crash-consistent design).
- No dynamic SQL construction; Drizzle query builder exclusively.

**Gate (F3):** all migrations apply clean on an empty DB; all down-migrations work where defined; SQLCipher round-trip works with OS-keychain-held DEK; all F3 tests green; coverage floors hit.

**Receipt signers:** Tech Lead + Backend Lead + Security Lead.

---

### F4 — Corpus Lake (Parquet + LanceDB + shard manifest)

**Category:** Foundation **· Priority:** P0 **· Depends on:** F1, F3

**Purpose.** Sharded append-only corpus layer for normalized segments, embeddings, OCR blocks, transliterations, topic candidates, entity candidates, relation candidates, training examples, and summary evidence. Mmap-friendly at rest.

**Blocks:** D1, D6, R1, R2, R3, R4, R5, R6, R7, A4.

**DoR:**
- [ ] F1 + F3 `GATE-GREEN`.
- [ ] Shard policy agreed: append-only, immutable, 50k–250k segments per shard, manifest-driven.
- [ ] Shard file layout: `data/corpus/{dataset}/shard_{YYYYMMDD}_{seq:06}.parquet` + `shard_{…}.manifest.json`.
- [ ] LanceDB table map agreed (next section).
- [ ] Retention policy defined (what to do when disk is ≥ 85 % full).

**Contract — key tables:**

LanceDB tables:
- `chunks` (normalized_segments index): `id`, `doc_id`, `order`, `text`, `context`, `lang`, `script`, `source_ref`, `vector(1024f32)`, `sparse(struct)`, `metadata(string=json)`.
- `chunks_colbert` (optional): multi-vector ColBERT rows, sparse.
- `topic_candidates`: `id`, `topic_lemma`, `segment_id`, `score`, `lang`.
- `candidate_edges`: `id`, `src_segment`, `dst_segment`, `relation`, `score`, `evidence_ref`.

Parquet shards:
- `normalized_segments`: same columns as `chunks` minus vectors (single source of truth; vectors re-derivable).
- `ocr_blocks`: per-page boxes + text + confidence + engine.
- `transliterations`: per-segment alt forms across schemes.

Manifest JSON (one per shard):
```json
{
  "shard_id": "sh_20261119_000042",
  "dataset": "normalized_segments",
  "rows": 123456,
  "bytes": 489327104,
  "sha256": "a1b2...",
  "schema_version": "1.0.0",
  "created_at": "2026-11-19T12:34:56Z",
  "closed": true,
  "indexed_into": ["chunks", "chunks_fts"],
  "parent_shards": [],
  "notes": ""
}
```

**MCP interface:** `corpus_shards_list`, `corpus_stats`, `corpus_compact`.

**Test matrix:**
- Shard write → manifest → index refresh round-trip.
- Append-only enforcement (attempt to mutate a closed shard must fail).
- Recovery from partial write (crash between shard close and manifest write).
- Compaction job merges N small shards, preserves every row hash.
- ≥ 40 tests; coverage ≥ 95 %.

**Performance budget:**
- Build time for 100k-chunk fixture: ≤ 5 min.
- P95 vector search at 100k chunks: ≤ 150 ms.
- Disk-I/O during ingest bounded by Governor.

**Security:**
- Manifest signed with HMAC (key in OS keychain) to detect tamper.
- Startup integrity scan: sample 1 % of shards' SHA-256 against manifest.

**Gate (F4):** full-stack fixture (synthetic 100k segments) builds; indexes publish; search p95 ≤ 150 ms; manifest tamper detection demonstrably catches a flipped byte; all F4 tests green; coverage floors.

**Receipt signers:** Tech Lead + Data Lead + Security Lead.

---

### F5 — Resource Governor

**Category:** Foundation **· Priority:** P0 **· Depends on:** F1

**Purpose.** The 30 % Free Rule enforcement engine. Monitors RAM, VRAM, CPU, disk I/O, thermals, and battery state; applies the green/yellow/orange/red ladder; coordinates with every module that schedules heavy work.

**Blocks:** every module that runs heavy work. L2, D1, D2, D3, D5, R1, R3, A1, A2, A4, P6b all listen.

**DoR:**
- [ ] F1 `GATE-GREEN`.
- [ ] Telemetry source set chosen: `systeminformation` npm + NVML via `node-nvidia-smi` + Apple Metal via `powermetrics` (macOS) + platform-specific APIs.
- [ ] Policy ladder documented (below).
- [ ] Hardware tier auto-detection algorithm designed (see L5).

**Contract:**
```ts
// packages/core/governor/types.ts
export type GovernorLevel = "green" | "yellow" | "orange" | "red";
export interface GovernorTelemetry {
  ts: number;
  ramTotal: number; ramFree: number;
  vramTotal: number; vramFree: number;
  cpuPct: number;
  diskBwPct: number;
  thermalState?: "nominal"|"warm"|"hot"|"critical";
  onBattery?: boolean;
  level: GovernorLevel;
}
export interface GovernorPolicy {
  level: GovernorLevel;
  actions: {
    ingestConcurrency: number;
    rerank: "bge-accurate"|"jina-fast"|"off";
    llmCtxMax: number;
    llmModelTier: "default"|"small"|"tiny";
    allowNewJobs: boolean;
    pauseIngest: boolean;
    evictIdleModels: boolean;
    quantDowngrade?: "Q8"|"Q5"|"Q4"|"Q3";
  };
}
```

**Policy ladder (frozen):**

| Level  | RAM free | VRAM free | Actions |
|---|---|---|---|
| green  | ≥ 30 % | ≥ 20 % | Normal; ingestConcurrency=4; rerank=bge-accurate; llmCtxMax=32k; allowNewJobs=true |
| yellow | 20–30 % | 10–20 % | ingestConcurrency=2; rerank=jina-fast; llmCtxMax=16k; flush reranker cache; trim KV to Q8 |
| orange | 10–20 % | 5–10 % | ingestConcurrency=0 (pause); rerank=off; llmCtxMax=8k; evict idle models; halve active batch |
| red    | < 10 %  | < 5 %   | allowNewJobs=false; force unload all but active model; quantDowngrade to Q4 then Q3; kill longest-idle worker |

**F5 Essential Service Minimum (ESM) *(AMD-009)* — Tier A lockout prevention:**

The ESM carves a protected tier below the Governor ladder. Services in the ESM tier never receive `allowNewJobs: false` or `pauseIngest: true` — even in `red` state.

| ESM-protected service | Max RAM reserved |
|---|---|
| BM25 lexical search (R2 — raw text lane only) | 400 MB |
| Document reader page image/text fetch (P1) | 200 MB |
| SQLite control-plane queries (F3) | 100 MB |
| Audit log writes (F6) | 20 MB |
| **ESM total ceiling** | **720 MB** |

On `red` + ESM: all red actions apply **except** ESM services continue. User sees: amber banner "System under heavy load — AI features paused, search and reading available." AI Workspace: "AI temporarily paused. Lexical search still active." In-progress jobs checkpoint-and-pause (not kill); they resume when Governor returns to orange+.

**GovernorPolicy contract addition:** `esm_active: boolean` — true when red+ESM is active.

**Chaos test §7.7 item 10 *(AMD-009)*:** `10. Force system RAM > 92% utilisation → Governor enters red+ESM → BM25 search returns results within Tier A budget → reader opens document → AI features show paused banner → no crash → on pressure relief Governor returns to green automatically. [AMD-009]`



Sticky 3-tick hysteresis (at 2 s poll): don't change level until 3 consecutive ticks at new level, to avoid oscillation.

**MCP interface:** `governor_telemetry`, `governor_policy`, `governor_override` (with expiry; never permanent; logged to audit).

**Test matrix:**
- Simulated low-memory: assert actions fire in correct order.
- Hysteresis: rapid oscillation between yellow/orange does not change active policy.
- Red-state recovery: after pressure subsides for > 6 s, policy steps back.
- Integration: D1 ingest respects `pauseIngest`; A1 LLM respects `llmCtxMax`.
- ≥ 40 tests; coverage ≥ 95 %.

**Performance budget:**
- Governor CPU overhead ≤ 0.5 % sustained.
- Telemetry sampling ≤ 30 MB RAM.

**Security:**
- `governor_override` requires signed user confirmation (in-app dialog) and expires after ≤ 60 min.
- Override attempts logged to audit.

**Gate (F5):** simulated-pressure test script exercises the full ladder; every policy action verifiably takes effect in dependent modules (integration tests from D1, A1, R3); telemetry never lies (VRAM reading validated against `nvidia-smi` on test bench).

**Receipt signers:** Tech Lead + Performance Lead.

---

### F6 — Observability

**Category:** Foundation **· Priority:** P0 **· Depends on:** F1, F3

**Purpose.** Every module logs, every heavy operation is traced, every crash is captured (opt-in). The audit log (HMAC-chained) lives here.

**DoR:**
- [ ] F1 + F3 `GATE-GREEN`.
- [ ] Log schema frozen: `{ts, level, module, event, doc_id?, job_id?, user_id?, ...}`.
- [ ] Retention policy: 30 days rotating, 100 MB cap per file.
- [ ] Redaction list approved (`['passphrase','token','secret','apiKey','email','private_key']`).
- [ ] Crash reporter provider decision: self-hosted GlitchTip (opt-in) vs none.

**Contract:**
```ts
// packages/core/obs/logger.ts
import pino from "pino";
export const logger = pino({
  level: process.env.GYAN_LOG_LEVEL ?? "info",
  redact: { paths: ["passphrase","token","secret","apiKey","email","private_key","*.token","*.passphrase"], remove: true },
  timestamp: pino.stdTimeFunctions.isoTime,
});
```

**Audit log (append-only + HMAC chain):**
```
{ "seq": 1234, "ts":"...", "actor":"user:local", "op":"doc.delete", "args":{"doc_id":"..."}, "prev_hmac":"...", "hmac":"..." }
```

HMAC key lives in OS keychain. On startup, the app verifies the tail HMAC chain; any mismatch triggers a user-visible "AUDIT LOG TAMPERED" warning and refuses to start in production builds unless the user explicitly accepts (logged again).

**MCP interface:** `logs_query` (bounded), `audit_tail`.

**Test matrix:**
- Redaction tests: every redaction path removes the secret; partial matches respected.
- HMAC chain: tamper any byte; verification fails.
- Log rotation: at 100 MB file size, new file created; old compressed.
- Coverage ≥ 95 %.

**Budget:** log throughput ≥ 5k msgs/s Pino; CPU ≤ 2 %.

**Gate (F6):** audit log chain verification demonstrates tamper catch; redaction goes 100/100 on fuzz inputs; all tests green.

**Receipt signers:** Tech Lead + Security Lead.

---

### F7 — Background Job System

**Category:** Foundation **· Priority:** P0 **· Depends on:** F3, F5, F6

**Purpose.** Every heavy task is a **job**. Jobs have priority, resource class (CPU / GPU / IO), checkpoints, cancel, pause, resume, retry, and observability. No module may do heavy work outside the job system.

**DoR:**
- [ ] F3 + F5 + F6 `GATE-GREEN`.
- [ ] `better-queue` (SQLite-backed) chosen for desktop; Graphile Worker reserved for VPS (via adapter).
- [ ] Checkpoint serialization strategy: each job's state machine has a `checkpoint()` producing JSON-serializable payload.
- [ ] Priority levels fixed: `critical > user-interactive > default > background > idle`.
- [ ] Resource classes fixed: `cpu-light`, `cpu-heavy`, `gpu-light`, `gpu-heavy`, `io-heavy`, `net`.

**Contract:**
```ts
// packages/core/jobs/types.ts
export interface JobDef<I, O, S> {
  id: string;                           // e.g., "ingest.run"
  priority: "critical"|"user-interactive"|"default"|"background"|"idle";
  resourceClass: "cpu-light"|"cpu-heavy"|"gpu-light"|"gpu-heavy"|"io-heavy"|"net";
  input: z.ZodType<I>;
  output: z.ZodType<O>;
  state: z.ZodType<S>;                  // checkpoint shape
  run: (input: I, ctx: JobCtx<S>) => Promise<O>;
  onCancel?: (input: I, state: S) => Promise<void>;
}
export interface JobCtx<S> {
  checkpoint: (s: S) => Promise<void>;
  progress: (pct: number, note?: string) => Promise<void>;
  log: (event: string, data?: unknown) => void;
  awaitGovernor: () => Promise<void>;     // blocks if Governor not green
  cancelled: () => boolean;
}
```

**MCP interface:** `job_enqueue`, `job_status`, `job_cancel`, `job_list`, `job_retry`.

**Test matrix:**
- Priority ordering correctness.
- Resource-class exclusion (e.g., only one `gpu-heavy` at a time).
- Checkpoint → crash → restart → resume.
- Cancel mid-run triggers `onCancel`.
- Governor integration: `awaitGovernor()` blocks when orange+.
- ≥ 50 tests; ≥ 95 % coverage.

**Budget:** queue overhead ≤ 5 ms p95; state persistence ≤ 2 ms p95.

**Security:**
- Job inputs validated via Zod at enqueue time.
- Cancelled jobs must actually stop within 2 s (not just "marked cancelled").
- Job log entries never contain raw user passphrases or tokens.

**Gate (F7):** end-to-end test: enqueue 50 jobs with mixed priority + resource class; kill the utility process mid-run; restart; every job either completes or is cancelled cleanly; zero orphans in `jobs` table.

**Receipt signers:** Tech Lead + Backend Lead + QA Lead.

---
## 4.5 Module specifications (L-tier — Library & Import)

### L1 — Folder-first Library Manager

**Category:** Library **· Priority:** P0 **· Depends on:** F1, F2, F3

**Purpose.** User-created nested folders are first-class. Collections remain as cross-cutting overlays. Tags are lightweight labels. Full drag-drop + multi-select + bulk operations + keyboard navigation.

**Blocks:** L3, L6, D1, P1, P2, P3, P4, E4.

**DoR:**
- [ ] F1 + F2 + F3 `GATE-GREEN`.
- [ ] Data model: `folders`, `documents`, `tags`, `document_tags`, `collections`, `collection_documents` (Part 5 §5.1).
- [ ] Max nesting depth set: **8** (hard cap).
- [ ] Folder-name uniqueness scope: per-parent.
- [ ] Move semantics defined: move-to-descendant rejected; cycle detection at app and DB level.
- [ ] Cascade/move/reparent options on folder deletion specified.
- [ ] Keyboard tree-navigation WCAG pattern specified.

**Contract:**
```ts
// packages/contracts/folders.ts
export const Folder = z.object({
  id: z.string().uuid(), parent_id: z.string().uuid().nullable(),
  name: z.string().min(1).max(200), sort_index: z.number().int(),
  color: z.string().optional(), icon: z.string().optional(),
  created_at: z.number().int(), updated_at: z.number().int(),
});
export const FolderTree = z.object({ /* recursive node with children + doc_count */ });
export const CreateFolder = z.object({ parent_id: z.string().uuid().nullable(), name: z.string().min(1).max(200), color: z.string().optional(), icon: z.string().optional() });
export const MoveFolder = z.object({ id: z.string().uuid(), new_parent_id: z.string().uuid().nullable() });
export const DeleteFolder = z.object({ id: z.string().uuid(), strategy: z.enum(["cascade","move-to-parent","reject-if-not-empty"]) });
```

**MCP interface:** `folders_create`, `folders_rename`, `folders_move`, `folders_delete`, `folders_tree`, `folders_stats`.

**UX non-negotiables:**
- Tree uses ARIA `role="tree"` + `role="treeitem"` with `aria-expanded`, `aria-level`, `aria-selected`.
- All tree operations reachable by keyboard (Up/Down/Left/Right/Enter/Delete/F2/Shift+Click).
- Drag-drop has a keyboard alternative ("Move to…" dialog).
- Folder-tree virtualized for ≥ 1000 folders.
- Breadcrumbs on every library/reader view.

**Test matrix:**
- Unit: cycle prevention on move (app layer + DB constraint), path cache propagation, uniqueness per parent.
- Integration: create nested 8-deep tree; move book; rename; bulk-move 100 books; delete-with-cascade.
- E2E: Playwright keyboard-only create/rename/move/delete cycle; axe-core on tree (zero violations).
- ≥ 80 tests; ≥ 90 % coverage.

**Budget:** folder-tree fetch (1000 folders) p95 ≤ 300 ms. Bulk move of 1000 books ≤ 2 s.

**Security:**
- Folder-name sanitization (no control chars; NFC normalize).
- Path-traversal protection on any filesystem-path derivation.
- Delete-with-cascade must run in a single transaction with rollback on error.

**Gate (L1):** full E2E keyboard matrix green; axe-core zero; 1000-folder stress fetch within budget; cycle attempt rejected at both app and DB layer; Receipt signers: Tech Lead + Frontend Lead + QA Lead.

---

### L2 — 2 GB Resumable Chunked Uploads

**Category:** Library **· Priority:** P0 **· Depends on:** F3, F5, F7

**Purpose.** Ingest up to 2 GB per file via chunked staging with SHA-256 integrity and resumable sessions. Survive app crash/restart. Respect Governor backpressure.

**Blocks:** L3, D1, E4.

**DoR:**
- [ ] F3 + F5 + F7 `GATE-GREEN`.
- [ ] Chunk size: 8 MiB default (configurable 4–32 MiB).
- [ ] Max parallel chunk writes: 3 default, backpressured by Governor.
- [ ] Staging location: `data/staging/<session_id>/chunk_<idx>`.
- [ ] Resume token: opaque HMAC of `(session_id, expected_sha256, total_size)` + expiry.
- [ ] Retention on abandonment: 24 h default, auto-sweep on startup.
- [ ] Error code registry in Appendix B includes all upload errors.

**Contract:** see Part 6 §6.2 for full HTTP/IPC shapes; schemas in `packages/contracts/uploads.ts`.

**MCP interface:** `uploads_create_session`, `uploads_chunk_put`, `uploads_complete`, `uploads_pause`, `uploads_resume`, `uploads_cancel`, `uploads_list`, `uploads_session_status`.

**Canonical flow (informational; enforced by tests):**
1. `uploads_create_session({filename,size,target_folder,expected_sha256?})` → returns session_id + chunk_size + resume_token.
2. `uploads_chunk_put(session_id, idx, bytes, resume_token)` — appends chunk to staging; verifies HMAC of token.
3. `uploads_complete(session_id)` — assembles final SHA-256; compares to expected; rejects with `UPLOAD_CHECKSUM_MISMATCH` on drift; creates document row; enqueues `ingest.run` job; returns doc_id.
4. `uploads_pause` / `uploads_resume` / `uploads_cancel` manage lifecycle.

**State machine (enforced by tests; every transition covered):**
```
staging → uploading → {paused → uploading} → {assembling → committed}
                   │
                   └─▶ cancelled → cleaned
 any → failed → (cleaned after retention)
```

**Test matrix (boundary cases — all required):**
- 0-byte file (accepted as empty document? decision: **reject** with `UPLOAD_INVALID_SIZE`).
- 1-byte file.
- 500 MB file (legacy V3 ceiling).
- Exactly 2 GB file (critical fixture).
- 2 GB + 1 byte (must reject).
- Chunk_count off-by-one.
- Wrong checksum (final SHA mismatch).
- Duplicate mid-upload (same SHA as existing doc) → duplicate resolution dialog.
- Pause/resume mid-upload.
- Restart app mid-upload; restart → Recovery Banner → resume.
- Cancel then re-upload same file.
- 10 concurrent uploads incl. one 2 GB.
- Disk-full precheck rejects cleanly.
- Invalid target folder rejects cleanly.

White-box:
- Chunk writer per-session lock (no interleaved writes).
- File handle closed on cancel/failure.
- Transaction: uploads_complete → doc row + job enqueue is atomic.

≥ 120 tests; ≥ 95 % coverage.

**Budget:**
- Sustained ingest throughput ≥ 150 MB/s on NVMe (M4 Max / RTX 4090 bench).
- Peak RAM during 2 GB upload ≤ 600 MB steady + 300 MB burst.
- No chunk load ever holds the entire file in RAM (streaming-only invariant).

**Security:**
- Filename sanitization before staging (NFC, no control chars, no path separators).
- Target folder existence + permission verified at session create.
- HMAC-signed resume token with expiry; replay protection.
- Temp staging files are `0600` and never mode-777'd.

**Gate (L2):** 2 GB upload fixture succeeds on clean machine; restart-mid-upload recovery succeeds; 2 GB + 1 byte rejected; ≥ 150 MB/s bench achieved; Receipt signers: Tech Lead + Backend Lead + QA Lead + Security Lead.

---

### L3 — Corpus Import Studio (V4-01)

**Category:** Library **· Priority:** P0 **· Depends on:** L1, L2, F4

**Purpose.** A dedicated studio for (a) user uploads (leverages L2), (b) folder imports (batch), (c) corpus-pack imports (signed manifest bundles from GRETIL/SARIT/etc.), with staged preprocessing panels, license/provenance capture, language detection preview, and job orchestration.

**Blocks:** L4 (source registry writes happen here), D1, E4.

**DoR:**
- [ ] L1 + L2 + F4 `GATE-GREEN`.
- [ ] Corpus-pack manifest format frozen (signed JSON with per-source license, provenance, canonical ref map).
- [ ] Model-pack branch of the signed-pack verifier wired; tests cover signature, manifest, checksum, license, hardware-fit paths. *[AMD-001]*
- [ ] Staging workspace layout: `data/import-runs/<run_id>/{source/, staging/, manifest.json}`.
- [ ] License gating rules defined (Part 10 §10.4).
- [ ] Preview workflow: language detection + sample pages before committing to full pipeline.

**MCP interface:** `import_create_run`, `import_add_source`, `import_preview`, `import_start`, `import_cancel`, `import_status`, `import_pack_install`, `import_pack_verify`.

**UX non-negotiables:**
- 7 panels: source selection, destination folder, staging list, license/provenance, language detection, preprocessing profile, queue + progress.
- 8 states: idle, validating, staging, processing, waiting for model, paused, error, completed.
- Progress bar per source + overall run.
- License must be affirmed before run starts.
- Provenance captured per source (free-text + structured fields).
- Cancel always possible.

**Test matrix:**
- Unit: manifest parser, signature verification, license gate.
- Integration: full end-to-end with 10-doc fixture.
- E2E: import 3 sources into 2 folders; cancel mid-run; restart; resume succeeds.
- Security: malformed manifest rejected; unsigned pack rejected; oversized pack rejected.
- ≥ 60 tests; ≥ 90 % coverage.

**Budget:** UI stays responsive (no stutter > 50 ms) during a 100-doc import.

**Gate (L3):** signed-pack import end-to-end works; license-not-affirmed path blocks start; axe-core zero; Receipt signers: Tech Lead + Frontend Lead + QA Lead + Director of AI Modelling (for license-sensitive content).

---

### L4 — Source Registry + Provenance + License Registry

**Category:** Library **· Priority:** P0 **· Depends on:** F3, L3

**Purpose.** Every imported source (document, corpus pack, model pack, adapter) has a row with: checksum, license, provenance chain, trust state, canonical reference mapping, and audit history. This is the **immutable citizenship record** of every piece of content.

**Blocks:** D1 (ingest can't start without source row), A3, A4.

**DoR:**
- [ ] F3 + L3 `GATE-GREEN`.
- [ ] Schema: `source_registry`, `corpus_manifests`, `source_licenses`, `source_provenance_events` (Part 5 §5.1).
- [ ] Migration `00NN_model_packs.sql` (Part 5 §5.4.1) applied; `manifest_id` FK populated correctly on install. *[AMD-001]*
- [ ] Trust state enum: `pending_review | approved | restricted | revoked`.
- [ ] License enum seeded from `SOURCE_LICENSES.md`.

**Contract:** typed source row with `sha256`, `license`, `license_url`, `source_url_or_path`, `provenance_chain[]`, `canonical_ref_map`, `trust_state`, `approved_by?`, `approved_at?`.

**MCP interface:** `source_register`, `source_get`, `source_approve` (privileged), `source_revoke`, `source_list`.

**Test matrix:**
- Unit: checksum verification, license validation against registry, trust-state transitions.
- Integration: full import → approve → subsequent ingest paths use approved sources only.
- Security: only Director role can set `trust_state=approved` for doctrinally-sensitive sources.
- ≥ 40 tests; ≥ 95 % coverage.

**Gate (L4):** attempt to ingest a `pending_review` source is rejected until approval; revocation cascades to block retrieval; Receipt signers: Tech Lead + Director of AI Modelling.

---

**Sub-module L4.1 — Personal Data Portability** *(AMD-013 — formal spec superseding AMD-012)*

**Contract:** `packages/contracts/personal-data.ts` — `PersonalDataBundle`, `ExportRequest`,
`ImportRequest`, `ImportResult`.

**HMAC signature:** `signature = HMAC-SHA256(JSON.stringify(payload), appKey)` where `appKey`
is the F6 audit DEK from the OS keychain. On import, HMAC recomputed and compared —
mismatch → `GSDATA_TAMPERED`.

**Export flow:** Settings > Personal Data > Export → select subjects → choose encrypted
(default) or plain → `personal_data_export_gsdata` → Save dialog → audit-logged.

**Import flow:** Select `.gsdata` → schema validate → decrypt if needed → HMAC verify →
merge policy (skip-existing default / overwrite / rename-conflicts) → preview → confirm
→ `ImportResult` displayed → audit-logged.

**New error codes:** `GSDATA_TAMPERED` (422) · `GSDATA_DECRYPT_FAILED` (422).

**Completion Gate L4.1:** Round-trip: 5 subjects exported → imported to different instance
→ byte-identical; HMAC tamper caught; encrypted round-trip; Receipt signers: Tech Lead +
Security Lead + AGENT-PO.

**L4 DoR addition *(AMD-013)*:**
`[ ] L4.1: personal-data.ts contract; export+import flows; HMAC tests; encrypted round-trip; audit-logged.`

**Tests (≥ 15 new):** export creates valid PersonalDataBundle; HMAC tamper → GSDATA_TAMPERED;
wrong passphrase → GSDATA_DECRYPT_FAILED; all three merge policies correct; schema mismatch
→ GSDATA_SCHEMA_MISMATCH; audit entries present; UI keyboard-navigable; axe-core zero.



---

### L5 — Settings / Preferences / Hardware Profile

**Category:** Library **· Priority:** P0 **· Depends on:** F1, F3

**Purpose.** User preferences, hardware auto-detect (Tier A/B/C), model preferences, performance modes, UI theme, fonts, language, reduced motion. All settings live in SQLite; changes emit events for subscribers.

**DoR:**
- [ ] F1 + F3 `GATE-GREEN`.
- [ ] Settings schema + defaults frozen (Part 5 §5.1 table `settings`).
- [ ] Hardware-tier detection algorithm coded against `systeminformation` + GPU probes.
- [ ] Reduced-motion and high-contrast defaults wired to OS preferences.

**MCP interface:** `settings_get`, `settings_set`, `hardware_probe`, `hardware_tier`.

**Test matrix:** ≥ 30 tests; hardware probe returns correct tier on four reference benches (Tier A 16 GB, Tier B 32 GB w/ dGPU, Tier C 64 GB w/ 4090, Tier C M4 Max 64 GB).

**Gate (L5):** every setting round-trips; hardware tier detected correctly on four benches; reduced-motion / high-contrast respected.

---

### L6 — Recovery & Integrity Center (V4-14)

**Category:** Library **· Priority:** P0 **· Depends on:** F3, F4, F6, F7

**Purpose.** Backup, restore, shard verification, index rebuild, corruption scan, orphan cleanup, storage-pressure alerts. The **insurance policy** for the entire data layer.

**DoR:**
- [ ] Dependencies `GATE-GREEN`.
- [ ] Backup format: encrypted tarball with manifest + HMAC.
- [ ] Restore semantics: into a side-by-side folder, then atomic swap (no in-place destructive restore).
- [ ] Shard verification: sample 1 % by default, full scan on demand.

**MCP interface:** `recovery_backup_create`, `recovery_backup_list`, `recovery_restore_preview`, `recovery_restore_apply`, `recovery_scan`, `recovery_orphans_list`, `recovery_orphans_clean`.

**Test matrix:**
- Backup → wipe data dir → restore → data identical (SHA-256 match on all user content).
- Shard scan detects flipped byte.
- Orphan scan identifies files without DB row (and vice versa).
- ≥ 50 tests; ≥ 95 % coverage.

**Budget:** backup of 10k-doc library (100 GB) ≤ 30 min on NVMe; restore ≤ 45 min.

**Security:** backups encrypted at rest with user passphrase-derived key; backup file tampering detectable via HMAC.

**Gate (L6):** full backup/restore cycle on 10k-doc fixture succeeds identically; shard tamper catch works; Receipt signers: Tech Lead + Data Lead + Security Lead.

**L6 backup passphrase recovery policy** *(AMD-006/SG-5 — explicit, final):*

GyanGanj uses **no passphrase escrow and no server-side key recovery**. If a user forgets their backup passphrase, the backup is **irrecoverable**. This is a deliberate security choice consistent with local-first architecture.

At backup creation, a modal must be explicitly dismissed (cannot be auto-dismissed or bypassed):

> ⚠ **Your backup passphrase cannot be recovered.**
> GyanGanj does not store your passphrase and has no recovery mechanism. If you lose this passphrase, this backup cannot be restored. Write it in a physically secure location or use a password manager.
> [I understand — continue] [Cancel]

Acknowledgment logged to F6 audit trail (timestamp + passphrase hash, not plaintext). `BACKUP_NO_PASSPHRASE_RECOVERY` error code returned by `recovery_restore_apply` when called without a passphrase on an encrypted backup.

**Alternative recovery (no passphrase):** if corpus files are intact, user can re-ingest via L3. Annotations and drafts (SQLite-only) are lost. This path documented in `docs/user-guide/disaster-recovery.md` and linked from the Recovery Center UI.

**Test additions (≥ 6):** passphrase modal cannot be dismissed without explicit acknowledgment; acknowledgment logged; `BACKUP_NO_PASSPHRASE_RECOVERY` returned correctly; alternative recovery path link reachable from L6 UI; encrypted backup rejects wrong passphrase with correct error; backup-without-acknowledgment path blocked at service layer.

---

## 4.6 Module specifications (D-tier — Document processing)

### D1 — Document Ingest Pipeline

**Category:** Document **· Priority:** P0 **· Depends on:** L2, L3, F5, F7

**Purpose.** Orchestrates the 13-stage ingest path (Part 2 §2.3). Chooses direct-text vs OCR path. Emits events. Respects Governor. Checkpointed at every stage so restart continues from nearest checkpoint.

**Blocks:** D3, D6, E4, P1.

**DoR:** upstream `GATE-GREEN`; per-stage checkpoint schema designed; error taxonomy frozen.

**Contract — job definition:**
```ts
export const IngestJob: JobDef<...> = {
  id: "ingest.run",
  priority: "default",
  resourceClass: "cpu-heavy",
  input: IngestInput,        // { doc_id }
  output: IngestOutput,       // { ok, stages_done, doc_id, duration_ms }
  state: IngestState,         // { stage, checkpoint }
  run: async (input, ctx) => { /* 13 stages with ctx.checkpoint() each */ },
};
```

**Stage list (identical to Part 2 §2.3):** format-dispatch → text-layer-extract or OCR → layout → NFC-normalize → language+script detect → transliteration (if needed) → canonical segmentation → embed → publish.

**MCP interface:** `doc_ingest`, `doc_reanalyze`, `doc_status`, `doc_cancel`.

**Test matrix:**
- Unit per stage.
- Integration: golden 20-doc fixture (mix: text-layer PDF / scanned PDF / DOCX / EPUB / TXT / PDF with mixed scripts).
- Crash injection at every stage: restart resumes from checkpoint.
- Governor pressure: ingest pauses and resumes.
- ≥ 100 tests; ≥ 90 % coverage; ≥ 95 % on stage dispatcher.

**Budget:** Ingest worker steady ≤ 600 MB; peak ≤ 2 GB; no RAM growth between 100 consecutive docs (leak detection).

**Gate (D1):** 20-doc fixture fully ingested; crash-restart resume works at every stage; zero leak; Receipt signers: Tech Lead + QA Lead.

**D1 Shadow Ingest sub-specification** *(SE-1 — time-to-value reduction)*

D1 runs two parallel tracks:

**Track A — Immediate (text-layer fast path):** If text-layer coverage ≥ 70% after stage 2, immediately run NFC normalize → language detect → segment → embed → publish. Document status → `quick_search_ready`. Time-to-search for a typical 300-page text-layer PDF: < 2 min on Tier C.

**Track B — Background OCR (F7 `background`-priority job):** D2 runs in the background. As OCR completes per page range, segments are updated (new version; old preserved per Invariant I5). On 100% coverage, status → `fully_indexed`.

**Document status additions:**
- `quick_search_ready` — text layer indexed; searchable now; OCR may still be running.
- `quick_search_ready_with_gaps` — text-layer portions searchable; scanned pages flagged "Not yet OCR'd".
- `fully_indexed` — all tracks complete.

Document card shows: "Search available · OCR completing (62%)."

**Tests (≥ 10 new):** Track A completes < 2 min for 50 MB text-layer fixture; BM25 finds text-layer content during OCR; OCR fill-in updates segments without deleting originals; status badge reflects %; reader usable from Track A completion.



**D1 corpus QA job sub-specification** *(AMD-006/SG-1):*

A `CorpusQA` job (priority: `background`, resource class: `cpu-light`) runs automatically after every ingest batch. It does not block reading, search, or AI — purely advisory. Results surface via P4 Job Monitor and document quality badges.

**CorpusQA checks:**

| Check | Method | Flag |
|---|---|---|
| OCR coverage | Pages where confidence < configured threshold | `ocr_quality_low` |
| Text sparsity | Segments with < 50 characters (likely OCR artefact) | `sparse_segment` |
| Near-duplicate | Cosine similarity > 0.97 across different documents | `near_duplicate` |
| Metadata completeness | Missing author, language, or tradition tag | `metadata_incomplete` |
| Encoding issues | Non-NFC characters found post-ingest | `encoding_issue` |
| Language mismatch | Detected language differs from declared | `language_mismatch` |

Results stored in `corpus_qa_results` (§5.1 additive migration). Quality badge on each document card: ✅ good / ⚠ warnings / ❌ issues. Dashboard sparkline in P4.

**New tests (≥ 15):** each of the 6 checks fires on prepared fixtures; near-duplicate pair caught at 98 % similarity; language-mismatch fires on a Hindi doc declared as Sanskrit; encoding-issue fires on an NFD string; badge renders in all three states; QA job does not block UI (test via concurrent search during QA run).

---

### D2 — OCR Service

**Category:** Document **· Priority:** P0 **· Depends on:** F5, F7

**Purpose.** Given an image or PDF page image, return `{ text, boxes[], confidence, engine, ms }`. Primary **PaddleOCR**; accuracy rail **Surya**; CPU fallback **Tesseract 5**. Selection policy based on script + GPU availability + Governor state.

**DoR:**
- [ ] Python sidecar `py-ocr` scaffolded: FastAPI on 127.0.0.1 (ephemeral port), lifecycle managed by main process.
- [ ] Models pre-downloaded or first-run-downloaded with checksum verification.
- [ ] Tesseract 5 + `tessdata_best` bundled or installed via setup wizard.

**Selection policy (frozen):**

| Context | Engine |
|---|---|
| GPU available + Devanagari/Tamil/Telugu/Bengali/Kannada/Malayalam/Gujarati/Gurmukhi/Odia | **Surya** (accuracy) |
| GPU available + Latin/English/mixed | **PaddleOCR** (speed) |
| CPU-only | **Tesseract 5** (`-l hin+san+eng`, `--psm 6`, preprocessing: Otsu threshold + deskew) |
| Surya confidence < 0.75 on > 20 % of lines | rerun with **PaddleOCR-VL**; surface both to post-processor |

**Post-processing:** NFC normalize; strip soft hyphens; fix dandas vs periods; remove ZWJ artifacts; confidence-weighted merge when multiple engines run.

**MCP interface:** `ocr_image`, `ocr_pdf`, `ocr_compare`.

**Golden dataset (IOGS — Indic OCR Gold Set):**
- 30 scanned pages × 10 scripts (300 pages total).
- Hand-transcribed ground truth.
- CER thresholds per script: Devanagari ≤ 8 %, Tamil ≤ 10 %, Telugu ≤ 10 %, Bengali ≤ 10 %, others ≤ 12 %.
- Regression: any PR that degrades CER by > 2 % fails CI.

**Test matrix:** ≥ 70 tests + golden dataset run; ≥ 90 % coverage on dispatcher + post-processor.

**Budget:** Surya peak VRAM ≤ 4 GB, throttled by Governor. Single page OCR latency p95 ≤ 3 s on GPU, ≤ 15 s on CPU-fallback.

**Security:** sidecar bound to 127.0.0.1; auth via ephemeral shared secret in env var; sidecar refuses non-local connections; sidecar crash auto-restarts under F7 supervision.

**Gate (D2):** IOGS thresholds met; sidecar restart test passes; Surya license revenue-attestation filed; Receipt signers: Tech Lead + AI/Model Engineer + QA Lead + Director of AI Modelling.

---

### D3 — Language & Script Intelligence

**Category:** Document **· Priority:** P0 **· Depends on:** D1

**Purpose.** Detect language (at doc + block level), script (Unicode block analysis), mixed-content flags. Ship **GlotLID** primary (1665 languages), **fastText lid.176** fallback. Persist `primary_language`, `language_confidence`, `script`, `secondary_languages_json`, `language_detection_version`.

**DoR:** D1 `GATE-GREEN`; GlotLID model packaged or on-demand; NFC-normalize required before detection.

**Contract:**
```ts
export const LangDetectInput = z.object({ text: z.string(), block_level: z.boolean().default(true) });
export const LangDetectOutput = z.object({
  primary: z.object({ lang: z.string(), script: z.string(), confidence: z.number().min(0).max(1) }),
  blocks: z.array(z.object({ lang: z.string(), script: z.string(), confidence: z.number() })).optional(),
  secondary: z.array(z.string()),
  detector_version: z.string(),
});
```

**MCP interface:** `lang_detect`, `lang_override` (user correction).

**Golden dataset:** 20 docs per target language (200 docs total); accuracy ≥ 95 %; mixed-document detection recall ≥ 0.85.

**Test matrix:** ≥ 50 tests; ≥ 95 % coverage (this is safety-critical for AI routing).

**Gate (D3):** golden thresholds met; user override persists and propagates to downstream routing; Receipt signers: Tech Lead + AI/Model Engineer.

---

### D4 — Sanskrit NLP (sandhi, samasa, transliteration)

**Category:** Document **· Priority:** P0 **· Depends on:** D3

**Purpose.** Transliteration across schemes (Devanagari, IAST, SLP1, Harvard-Kyoto, ITRANS, Velthuis, Tamil, Kannada); sandhi split; samasa (compound) analysis; lemma + morphology.

**DoR:** Sanskrit Heritage Reader bundled as local binary (CeCILL compliance); sanskrit_parser, aksharamukha, indic_transliteration_py pinned.

**MCP interface:** `sanskrit_transliterate`, `sanskrit_sandhi_split`, `sanskrit_samasa`, `sanskrit_lemmatize`, `sanskrit_gloss`.

**Contract sketches:**
```ts
export const Transliterate = z.object({ text: z.string(), from: z.enum(["devanagari","iast","slp1","hk","itrans","velthuis","tamil","kannada","telugu","bengali","grantha"]), to: z.enum([...]) });
export const SandhiSplit = z.object({ text: z.string() });
export const SandhiSplitOut = z.array(z.object({ tokens: z.array(z.string()), probability: z.number() }));
```

**Golden dataset (SGS-Sanskrit):** 200 verses with hand-annotated sandhi; sandhi top-1 accuracy ≥ 85 %. Transliteration round-trip (Devanagari ↔ IAST ↔ SLP1 ↔ Devanagari) must equal input.

**Test matrix:** ≥ 80 tests + golden dataset; ≥ 95 % coverage (deterministic code, no excuse).

**Gate (D4):** thresholds met; round-trip deterministic; Heritage binary integration works offline; Receipt signers: Tech Lead + AI/Model Engineer + Director of AI Modelling.

---

### D5 — Translation (IndicTrans2 + Sarvam-M + gated NLLB-200)

**Category:** Document **· Priority:** P1 **· Depends on:** D3, F5

**Purpose.** Translate text/script to target language. Primary **IndicTrans2** (en↔Indic, Indic↔Indic). **Sarvam-M** via Ollama for idiomatic paraphrase/summarization. **NLLB-200** gated by license decision (§3.4).

**Sanskrit handling:** Sanskrit is not in IndicTrans2's 22; D5 composes D4 (pada-by-pada gloss + MW dictionary lookup) with NLLB-200 best-effort draft; always flags output as "scholarly-draft".

**DoR:** D3 `GATE-GREEN`; Python sidecar `py-xlate`; license decision for NLLB filed in `LICENSE_DECISIONS.md`.

**MCP interface:** `translate`, `translate_batch`, `translate_gloss` (Sanskrit path).

**Golden dataset:** FLORES-style samples per language pair; chrF thresholds per pair (Hindi ≥ 55, Tamil ≥ 50, Bengali ≥ 52, etc.).

**Test matrix:** ≥ 60 tests + golden dataset; ≥ 90 % coverage.

**Budget:** IndicTrans2-1B on GPU ≤ 2 GB VRAM. Sentence translation p95 ≤ 500 ms on GPU.

**Gate (D5):** thresholds met; Sanskrit-gloss path works; NLLB license decision documented and correctly gated; Receipt signers: Tech Lead + AI/Model Engineer + Legal (license attestation) + Director of AI Modelling.

---

### D6 — Canonical Segmenter

**Category:** Document **· Priority:** P0 **· Depends on:** D1, D3, D4

**Purpose.** Create stable scholarly reference units. Per V4 §18.4: page / paragraph / verse / mantra / chapter summary / commentary / dictionary entry. Each segment keeps a stable immutable ID (UUIDv7), parent-child anchors (doc → chapter → verse → pada), canonical refs (e.g., RV.1.1.1), OCR alignment when applicable.

**DoR:** D1 + D3 + D4 `GATE-GREEN`; reference-format registry per canon defined (Rigveda: mandala.sukta.rc; Upanishads: adhyaya.brahmana.mantra; Abhidhamma: sutta.verse; Tibetan: varies).

**Contract:** see Part 5 §5.2 — segment table (Parquet shard).

**MCP interface:** `segment_get`, `segment_find_ref` (by canonical ref), `segment_doc_tree` (hierarchical view).

**Golden dataset (SegGold):** 30 documents × hand-annotated verse/chapter boundaries; F1 ≥ 0.90 on verse-boundary detection.

**Test matrix:** ≥ 80 tests + golden; ≥ 95 % coverage (canonical references must not drift).

**Gate (D6):** segment IDs stable across rebuilds (re-ingest same file → same IDs for unchanged content); canonical-ref lookup works for all supported canons; Receipt signers: Tech Lead + Director of AI Modelling.

---
## 4.7 Module specifications (R-tier — Retrieval & Topic)

### R1 — Embedding Service (BGE-M3, nomic, hybrid)

**Category:** Retrieval **· Priority:** P0 **· Depends on:** F4, F5

**Purpose.** Compute dense + sparse + optional multi-vector embeddings for every segment in the corpus. Batch-oriented at ingest; on-demand for queries. BGE-M3 is the default (dense 1024-d + sparse lexical weights + multi-vector). Nomic-embed-text-v2-moe is an Ollama-friendly alternative.

**Blocks:** R2, R3, R4, R5, R6, A2, A4.

**DoR:**
- [ ] F4 + F5 `GATE-GREEN`.
- [ ] Model runtime decision: Ollama for nomic; Python sidecar for BGE-M3 (for dense+sparse+multi-vector in one forward pass).
- [ ] Batch size policy (bounded by Governor): default 16 on GPU, 4 on CPU.
- [ ] Normalization: L2-normalized dense vectors (mandatory for cosine similarity).

**Contract:**
```ts
export const EmbedInput = z.object({
  texts: z.array(z.string().min(1)).min(1).max(256),
  model: z.enum(["bge-m3","nomic-v2-moe"]).default("bge-m3"),
  modes: z.array(z.enum(["dense","sparse","colbert"])).default(["dense","sparse"]),
});
export const EmbedOutput = z.object({
  model: z.string(), dims: z.number(),
  dense: z.array(z.array(z.number())),
  sparse: z.array(z.object({ indices: z.array(z.number()), values: z.array(z.number()) })).optional(),
  colbert: z.array(z.array(z.array(z.number()))).optional(),
  ms: z.number(),
});
```

**MCP interface:** `embed_text`, `embed_doc` (batch over a doc's segments), `embedder_info`.

**Golden dataset:** **IOGS-RET** (Indic + English Retrieval Gold Set) — 500 query/pos/neg triplets across 10 scripts; recall@10 ≥ 0.85; MRR@10 ≥ 0.70.

**Test matrix:** ≥ 50 tests + golden run; ≥ 95 % coverage.

**Budget:** embed 1000 short sentences (≤ 100 tokens each) ≤ 20 s on M4 Max; peak VRAM ≤ 2 GB.

**Security:** batching is bounded (max 256 at a time); OOM protection via Governor backpressure.

**Gate (R1):** IOGS-RET thresholds met; both models swappable at runtime; deterministic output for same input (seed-controlled); Receipt signers: Tech Lead + AI/Model Engineer.

---

### R2 — Hybrid Retrieval (BM25 + dense + sparse + RRF)

**Category:** Retrieval **· Priority:** P0 **· Depends on:** F4, R1

**Purpose.** Given a query, return top-K candidate segments combining lexical BM25 (Tantivy ICU tokenizer inside LanceDB), dense vector search (IVF_PQ), and sparse lexical. Fuse via **Reciprocal Rank Fusion (RRF, k=60)**.

**DoR:**
- [ ] F4 + R1 `GATE-GREEN`.
- [ ] ICU tokenizer verified at F4 gate for Devanagari FTS; if LanceDB build lacks it, fallback plan (SQLite FTS5-ICU for lexical) documented and implemented.
- [ ] RRF k=60 frozen; experimental alternatives behind feature flag.
- [ ] Query-time reciprocals for Sanskrit (auto-transliterate IAST→Devanagari+SLP1+HK via D4 before lexical search).

**Contract:**
```ts
export const RetrievalQuery = z.object({
  query: z.string().min(1),
  k: z.number().int().min(1).max(200).default(50),
  filters: z.record(z.unknown()).optional(),   // by lang, folder, doc_id, canon, tradition
  modes: z.array(z.enum(["bm25","dense","sparse","colbert"])).default(["bm25","dense","sparse"]),
  rerank: z.enum(["none","bge-accurate","jina-fast"]).default("none"), // R3 integrates here
});
export const RetrievalResult = z.object({
  hits: z.array(z.object({ chunk_id: z.string(), doc_id: z.string(), score: z.number(), mode_scores: z.record(z.number()), snippet: z.string(), source_ref: z.string().optional() })),
  fused_method: z.literal("rrf"),
  ms: z.number(),
});
```

**MCP interface:** `search_hybrid`, `search_keyword` (BM25 only), `search_semantic` (dense only), `search_explain` (returns ranking trace).

**Golden dataset:** extends IOGS-RET with 200 complex scholar queries; recall@20 ≥ 0.90 on cross-canon queries; MRR@10 ≥ 0.72.

**Test matrix:** ≥ 60 tests + golden; ≥ 95 % coverage.

**Budget:** P95 hybrid search at 10M segments ≤ 400 ms (before rerank); LanceDB mmap active set ≤ 4 GB RAM.

**Security:** query input length-capped (8 KB); no SQL injection (Drizzle builder); no ranked result reveals unapproved sources (L4 trust filter applied server-side).

**Gate (R2):** IOGS-RET hybrid thresholds met; filter correctness (trust_state, folder, lang) verified; ICU tokenizer path proven on Devanagari fixture; Receipt signers: Tech Lead + Search/Retrieval Engineer + QA Lead.

**R2 Sanskrit lemmatization filter sub-specification** *(AMD-008)*

The BM25 index maintains two parallel text fields per Sanskrit segment: `text_raw` (ICU tokenizer, always) and `text_lemma` (Heritage + `sanskrit_parser` base forms). At ingest, if `segment.lang == "Sanskrit"`, D4's `lemmatize_for_index` populates `text_lemma`; on confidence < 0.6 the raw text is used as fallback. At query time, Sanskrit queries are lemmatized and two BM25 lookups run in parallel (raw + lemma), results unioned before RRF fusion.

**D4 new endpoint:** `lemmatize_for_index` — input: `{text, script}`, output: `{lemmas[], confidence, fallback_used, ms}`. Timeout 2 s → `LEMMATIZE_TIMEOUT` (non-fatal; `warnings[]`). MCP: `sanskrit_lemmatize_for_index`.

**New golden dataset — LexGold** (Sprint 7, AGENT-DIRECTOR): 200 query/passage pairs where the query is a Sanskrit lemma and expected passages contain only inflected forms. Pass threshold: recall@10 ≥ 0.80 with lemmatizer ON; must demonstrate ≥ 2× improvement over raw BM25 alone.

**New error code:** `LEMMATIZE_TIMEOUT` — 408 — lemmatizer exceeded 2 s; fallback to raw text used; surfaced as `warnings[]`.

**Part 7 §7.2 LexGold row:** `LexGold | R2 (Sanskrit lemma) | 200 pairs | recall@10 ≥ 0.80; ≥ 2× improvement over BM25-raw`

**Part 7 §7.4 D4 lemmatization budget:** `D4 | lemmatize_for_index (≤100 tokens) | Tier C ≤ 80 ms | Tier B ≤ 120 ms | Tier A ≤ 200 ms`

---

**Sub-module R2.1 — Morphological Stemming Engine** *(AMD-013 — formal spec superseding AMD-008)*

**Contract:** `packages/contracts/sanskrit-nlp.ts` — `LemmatizeResponse`, `SegmentStemEntry`.

**Stem-Sieve ingest path:** During D6 segmentation, every Sanskrit/Devanagari segment is
sent to `py-sanskrit`; `SegmentStemEntry` written to Parquet shard; `text_lemma` populated
in LanceDB `chunks`.

**Query path:** `LemmatizeResponse.expanded_terms` feeds into R2.2 `QueryExpansionRequest`
before BM25 lookup. Both `text_raw` and `text_lemma` BM25 lanes run in parallel; results
unioned before RRF fusion.

**Scholarly recall formula:** `Recall_scholarly = Relevant Stems Retrieved / Total Relevant Stems in Corpus`

**Recall target:** recall@10 ≥ 0.80 on LexGold (200 inflected-form query/passage pairs).

**Over-flattening guard (AGENT-DIRECTOR §G10 update):** 20 "philosophical distinctness pairs"
in LexGold verify that `yoga ≠ yukta`, `dharma ≠ ṛta`, `ātman ≠ brahman`.

**MCP:** `r2_lemmatize_query`.

**Completion Gate R2.1:** LexGold recall@10 ≥ 0.80; no over-flattening on 20 distinctness
pairs (AGENT-DIRECTOR sign-off); Receipt signers: Tech Lead + Search/Retrieval Engineer + AGENT-DIRECTOR.

---

**Sub-module R2.2 — Multi-Script Query Expansion** *(AMD-013)*

**Contract:** `packages/contracts/sanskrit-nlp.ts` — `QueryExpansionRequest`,
`QueryExpansionResponse`.

**Purpose.** Fan out any Indic script query to Devanagari + IAST + SLP1 before BM25 lookup.
A scholar typing `dharma` in IAST automatically searches `धर्म` and `Darma` in the same
result set.

**FTS query assembly:** Union of all `ScriptVariant` transliterations + R2.1 lemma variants
+ exact original query. Max terms = 20 (configurable). Ready-to-use `fts_query` string
returned as `QueryExpansionResponse.fts_query`.

**Budget:** query expansion ≤ 80 ms p95 Tier C; ≤ 200 ms Tier A (hot path).

**MCP:** `r2_expand_query`.

**Completion Gate R2.2:** IAST input retrieves Devanagari-indexed content; SLP1 input
retrieves IAST-indexed content; budget met; Receipt signers: Tech Lead + Search/Retrieval Engineer.

**Combined R2 DoR additions *(AMD-013)*:**
- `[ ] R2.1: SegmentStemEntry in Parquet shards; text_lemma in LanceDB chunks; LexGold smoke pass.`
- `[ ] R2.2: QueryExpansionResponse.fts_query fed to BM25; IAST→Devanagari verified.`





---

### R3 — Reranking

**Category:** Retrieval **· Priority:** P0 **· Depends on:** R2, F5

**Purpose.** Re-score R2's top-K with a cross-encoder. Default: **bge-reranker-v2-m3** (accurate). Governor-yellow fallback: **jina-reranker-v2-base-multilingual** (fast). Governor-orange+: disable reranking entirely.

**DoR:** R2 + F5 `GATE-GREEN`; model files bundled or on-demand.

**Contract:**
```ts
export const RerankInput = z.object({ query: z.string(), candidates: z.array(z.object({ chunk_id: z.string(), text: z.string() })).min(1).max(200), engine: z.enum(["bge-accurate","jina-fast"]).default("bge-accurate") });
export const RerankOutput = z.object({ reordered: z.array(z.object({ chunk_id: z.string(), score: z.number() })), engine: z.string(), ms: z.number() });
```

**MCP interface:** `rerank`.

**Golden dataset:** reusing IOGS-RET; reranking must improve nDCG@10 by ≥ +10 % vs R2-only.

**Test matrix:** ≥ 30 tests; ≥ 95 % coverage; Governor-aware switching verified via F5 integration tests.

**Budget:** P95 rerank 50 candidates ≤ 300 ms on GPU.

**Gate (R3):** nDCG uplift proven; Governor ladder integration verified; Receipt signers: Tech Lead + Search/Retrieval Engineer.

---

### R4 — Cross-text Co-reference Engine

**Category:** Retrieval **· Priority:** P0 **· Depends on:** D6, R2, R3

**Purpose.** Given a segment, find equivalent/related segments **across texts** (e.g., the same mantra appearing in Rigveda and Atharvaveda; a Buddhist concept parallel across Pali and Tibetan canons). Relation types per V4 §18.6: *same-topic · subtopic · contrast · commentary-on · narrative-continuation · ritual-step · citation-of · related-entity*.

**DoR:** D6 + R2 + R3 `GATE-GREEN`; relation-type schema frozen; evidence-storage schema in F4 shards.

**Contract:**
```ts
export const CoRefRequest = z.object({ segment_id: z.string(), relation_types: z.array(z.string()).optional(), min_confidence: z.number().min(0).max(1).default(0.6), k: z.number().int().max(100).default(20) });
export const CoRefEdge = z.object({ src: z.string(), dst: z.string(), relation: z.string(), score: z.number(), evidence: z.object({ method: z.string(), notes: z.string().optional() }), status: z.enum(["candidate","validated","rejected"]) });
```

**Pipeline:**
1. Hybrid retrieval (R2) with the segment text as query.
2. Rerank (R3).
3. Relation-type classifier (local LLM via A1, small-model preferred: Qwen3-4B) with structured JSON output + grounding citations.
4. Confidence-threshold filter.
5. Write edges to `candidate_edges` shard; low-confidence ones stay as `candidate`; user can validate in R7 UI.

**MCP interface:** `coref_find`, `coref_list`, `coref_validate`, `coref_reject`.

**Golden dataset:** **XCG (Cross-Canon Gold)** — 500 hand-annotated cross-text relations; precision@confidence≥0.8 ≥ 0.85; recall for known parallels ≥ 0.75.

**Test matrix:** ≥ 60 tests + golden; ≥ 90 % coverage.

**Budget:** build co-reference candidates for a 100k-segment corpus overnight (≤ 8 h on Tier C); incremental updates for new docs in ≤ 30 s/doc.

**Security:** no edge crosses from unapproved sources (L4 trust filter); every edge carries provenance; rejection is non-destructive (soft-rejected edges remain for audit).

**Gate (R4):** XCG precision/recall thresholds met; user-validation flow works; overnight build completes on 100k-segment fixture; Receipt signers: Tech Lead + AI/Model Engineer + Director of AI Modelling.

---

### R5 — Topic/Entity Extraction + Graph Storage

**Category:** Retrieval **· Priority:** P0 **· Depends on:** R4, F4

**Purpose.** Extract topic/entity candidates from segments (GraphRAG-inspired methodology, local LLM-assisted). Persist as `topic_candidates`, `entity_candidates`, `topic_occurrences`, `topic_cluster_assignments`. Materialize **topic neighborhoods** (query-friendly graph views).

**DoR:** R4 `GATE-GREEN`; topic ontology seed approved by Director of AI Modelling; entity type list frozen (ṛṣi, devatā, place, concept, mantra, ritual, practice, tradition, commentator, text, …).

**Pipeline:**
1. For each segment, extract candidate topics via structured-output prompt on local LLM (A1).
2. Normalize topic strings (lowercase, NFC, transliteration-aware).
3. Cluster similar mentions via embeddings (R1) + agglomerative clustering with ontology hints.
4. Emit `topic_occurrences` (segment → topic + confidence) and `topic_cluster_assignments`.
5. Build `topic_neighborhoods` by joining occurrences with `candidate_edges` (R4).

**MCP interface:** `topics_extract_doc`, `topics_list`, `topics_neighborhood`, `topic_get`.

**Golden dataset:** **TOGS (Topic Ontology Gold Set)** — 1000 hand-annotated topic mentions; precision ≥ 0.85, recall ≥ 0.75.

**Test matrix:** ≥ 50 tests + golden; ≥ 90 % coverage.

**Budget:** topic extraction throughput ≥ 5 segments/s on Tier C with Qwen3-4B small model; overnight build of 100k-segment corpus.

**Gate (R5):** TOGS thresholds met; clusters human-reviewable in R7; ontology amendments go through Director sign-off; Receipt signers: Tech Lead + AI/Model Engineer + Director of AI Modelling.

---

### R6 — Global Topic Index (V4-07) — **flagship**

**Category:** Retrieval **· Priority:** P0 **· Depends on:** R5, A2

**Purpose.** V4's anchor feature. A corpus-wide knowledge surface where every topic has: canonical name, aliases + script variants, short and long grounded summaries (RAPTOR-inspired hierarchical), key points, references grouped by text and tradition, related topics, contradictions, chronology, confidence, evidence bundles.

**DoR:** R5 + A2 `GATE-GREEN`; topic-card schema frozen (V4 §15.2); summary generation prompt frozen and versioned; publishability rules frozen (V4 §15.5).

**Contract:** see Part 5 §5.1 `topic_registry`, `topic_summary_versions`, `evidence_bundles`.

**Topic-build pipeline (V4 §15.4):**
1. gather candidate segments from R4/R5,
2. dedupe near-identical evidence,
3. cluster by sub-theme (R5),
4. generate sub-summaries (A2, citation-mandatory),
5. detect contradictions (explicit contrast relation + LLM-assisted contradiction detection),
6. build final summary with mandatory source grounding,
7. run citation validation — **every claim must map to an evidence record**,
8. publish new summary version.

**Publishability rules (hard):**
- every claim maps to ≥ 1 evidence record
- confidence ≥ threshold (default 0.70)
- contradictions surfaced if present
- hallucination + citation checks pass
- required source categories present for the topic type (e.g., a Vedic topic must cite ≥ 1 primary Veda source)

**MCP interface:** `topic_index_list`, `topic_get`, `topic_regenerate` (privileged), `topic_evidence_bundle`, `topic_summary_history`.

**Golden dataset:** **DQE (Doctrinal Quality Evaluation)** — 30 topic cards with expert-annotated expected citations and contradiction notes. Summary fidelity ≥ 0.85; citation coverage = 100 %; contradiction recall ≥ 0.75.

**Test matrix:** ≥ 80 tests + DQE run; ≥ 95 % coverage on publishability rule enforcement.

**Budget:** topic-summary generation ≤ 60 s per topic on Tier C; batch rebuild for 10k topics overnight.

**Security:** **no summary publishes without passing publishability rules**. `topic_regenerate` requires Director role token in audit.

**Gate (R6):** DQE thresholds met; hallucinated citation auto-detected and summary rejected; contradiction detection works; Director sign-off on first 10 published topics; Receipt signers: Tech Lead + AI/Model Engineer + **Director of AI Modelling (mandatory)** + QA Lead.

---

### R7 — Compare Traditions Workspace

**Category:** Retrieval **· Priority:** P0 **· Depends on:** R6

**Purpose.** Per V4 §18.8: side-by-side evidence columns, school/tradition filter, chronology view, disagreement notes, study-dossier export. This is the UI expression of Invariant I8 (doctrinal honesty).

**DoR:** R6 `GATE-GREEN`; export format for "study dossier" agreed (DOCX/PDF/Markdown via P3).

**MCP interface:** `compare_traditions`, `study_dossier_build`.

**UX non-negotiables:**
- Evidence columns per tradition; never flatten.
- Contradictions explicit and collapsible.
- Each citation clickable → opens source passage in Reader (P1).
- Export dossier preserves citation fidelity.

**Test matrix:** ≥ 40 tests + visual regression; axe-core zero on workspace.

**Gate (R7):** compare view renders side-by-side on 10 pre-built gold topics; study dossier exports with full citation chain; Receipt signers: Tech Lead + Frontend Lead + Director of AI Modelling + QA Lead.

**R7 study dossier schema** *(AMD-006/SG-3):*

The study dossier is the primary export from R7. It must be reproducible from the same input (Invariant I6). Schema in `packages/contracts/dossier.ts`:

```ts
export const DossierSection = z.object({
  tradition: z.string(),
  text_sources: z.array(z.object({ source_ref: z.string(), doc_id: z.string(), snippet: z.string(), page: z.number().int().optional() })).min(1),
  sub_summary: z.string(),
  key_terms: z.array(z.string()),
}).strict();

export const DossierContradiction = z.object({
  description: z.string(),
  tradition_a: z.string(), tradition_b: z.string(),
  evidence_a_ref: z.string(), evidence_b_ref: z.string(),
}).strict();

export const StudyDossier = z.object({
  schema_version: z.literal("1.0.0"),
  topic_id: z.string(), topic_canonical_name: z.string(),
  generated_at: z.string().datetime(), summary_version_id: z.string(),
  summary_short: z.string(),
  sections: z.array(DossierSection).min(1),
  contradictions: z.array(DossierContradiction),
  provenance: z.object({ evidence_bundle_id: z.string(), model_version: z.string(), prompt_version: z.string() }),
  citation_format: z.enum(["chicago","apa","mla","vedic-canonical"]).default("vedic-canonical"),
  sources: z.array(z.object({ doc_id: z.string(), title: z.string(), author: z.string().optional(), tradition: z.string().optional(), canonical_ref: z.string().optional() })),
}).strict();
```

Export formats via P3: **Markdown** (sections as H2, traditions as H3, bibliography at end); **DOCX** (tradition columns in Word table, contradictions highlighted amber); **PDF** (Typst — traditions side-by-side, Devanagari renders correctly).

---

## 4.8 Module specifications (A-tier — AI & Reasoning)

### A1 — Local LLM Orchestration (Ollama + llama.cpp)

**Category:** AI **· Priority:** P0 **· Depends on:** F5

**Purpose.** Model registry, LRU cache, auto-select by task (chat/reason/embed/rerank/translate), Governor-aware. Streams tokens to renderer via Portable Bus. Owns the utility process `llm-host`.

**DoR:** F5 `GATE-GREEN`; Ollama install/auto-install flow designed; node-llama-cpp bundled as fallback; model registry schema in F3; model source endpoints per §3.1.5.2 enumerated in `FROZEN_STACK.json`. *[AMD-001]*

**Auto-selection policy (same as previous research, frozen):**

| Task | Default (Tier C) | On yellow | On orange/red |
|---|---|---|---|
| Chat/reason | Qwen3-14B Q4_K_M | same, ctx 16K→8K | Qwen3-4B or Phi-4 |
| Indic paraphrase | Sarvam-M 7B Q4_K_M | same | Qwen3-4B |
| Embed | BGE-M3 F16 | same | same |
| Rerank | bge-reranker-v2-m3 | jina-v2-fast | disable |

**MCP interface:** `llm_list`, `llm_pull`, `llm_load`, `llm_unload`, `llm_chat`, `llm_metrics`.

**Contract:**
```ts
export const LlmChatInput = z.object({
  messages: z.array(z.object({ role: z.enum(["system","user","assistant","tool"]), content: z.string() })),
  model: z.string().optional(),     // auto-select if missing
  temperature: z.number().min(0).max(2).default(0.2),
  max_tokens: z.number().int().max(8192).default(1024),
  stream: z.boolean().default(true),
  tools: z.array(z.any()).optional(),  // MCP tool schemas passed through
});
```

**Test matrix:** Governor simulation (forced low memory) — assert model swap; leak test (10k sequential chats, growth ≤ 50 MB); tool-calling round-trip; streaming cancellation. ≥ 80 tests; ≥ 95 % coverage.

**Budget:** Qwen3-14B hot load ≤ 10 GB VRAM; first-token latency p95 ≤ 800 ms on RTX 4090; steady throughput ≥ 40 tok/s.

**Security:** Ollama bound 127.0.0.1; no remote model endpoints in default config; model files SHA-256 verified against registry before load.

**Gate (A1):** leak-free; Governor swap works; streaming + tool-calling verified; all gold integrations (R3, A2, R4, R5) work against A1; Receipt signers: Tech Lead + AI/Model Engineer + Performance Lead.

---

### A2 — AI Workspace / RAG + grounded Q&A

**Category:** AI **· Priority:** P0 **· Depends on:** R2, R3, A1

**Purpose.** V4 §18.9 flagship query interface: source-grounded Q&A, compare mode, explain-this-passage, build-topic-brief, build-reading-list, structured output mode. Every answer carries a citation drawer. No ungrounded output (Invariant I4).

**DoR:** upstream `GATE-GREEN`; system-prompt templates versioned (`prompts/rag_v1.md`, `prompts/compare_v1.md`, etc.); citation post-processor (validates every `[ref]` exists in retrieved set) built.

**Pipeline:**
1. Optional query rewrite (RAG-Fusion, N=3) via Qwen3-4B.
2. Retrieval (R2) → rerank (R3) → top-K (default 8).
3. Build grounded prompt with Anthropic-contextual prefixes on each chunk.
4. Stream from A1.
5. Post-process: verify every `[RV.1.1.1]`-style citation ∈ retrieved set; strip or flag UNGROUNDED if not.
6. Return streamed answer + citation drawer data.

**MCP interface:** `rag_query`, `rag_explain` (retrieval trace), `rag_build_brief` (topic brief), `rag_reading_list` (curated list from corpus).

**Golden dataset:** **SSGS (Sacred Scholar Gold Set)** — 30–50 expert Q&A in YAML with required citations; faithfulness ≥ 0.85; citation coverage = 100 %; hallucination ≤ 2 %.

**Test matrix:** ≥ 100 tests + golden; ≥ 95 % coverage on post-processor (this is the ungroundedness safety valve).

**Budget:** RAG end-to-end P95 ≤ 8 s on Tier C (retrieval 0.4s + rerank 0.3s + LLM 7s).

**Security:** prompt-injection red team in promptfoo; tool-call allowlist per conversation scope; no tool can run arbitrary shell/file ops; input-length capped (8 KB query).

**Gate (A2):** SSGS thresholds met; citation-verification auto-catches planted-hallucination test cases; Receipt signers: Tech Lead + AI/Model Engineer + Director of AI Modelling + Security Lead.

---

### A3 — Model Lab

**Category:** AI **· Priority:** P0 **· Depends on:** A1, L6

**Purpose.** V4 §18.10: model registry, hardware fit check, checksum verification, install/uninstall, benchmark, promote/demote adapter. **No adapter runs in production without passing benchmark gates.**

**DoR:** A1 + L6 `GATE-GREEN`; benchmark harness designed (uses A2 + SSGS + IOGS-RET + DQE golden sets); promotion workflow with Director sign-off; Model Pack Manifest schema (§5.4) implemented in `packages/contracts/model-pack.ts`; verifier tests green against the four golden pack fixtures (valid / tampered-manifest / tampered-weights / bad-signature). *[AMD-001]*

**MCP interface:** `models_list`, `models_install`, `models_uninstall`, `models_benchmark`, `models_set_default`, `model_pack_install`, `model_pack_verify`, `model_pack_list`, `model_pack_uninstall`, `model_provenance`, `adapter_import`, `adapter_promote`, `adapter_demote`. *[AMD-001]*

**Test matrix:** ≥ 50 tests; ≥ 95 % coverage on adapter promotion path.

**Gate (A3):** adapter promotion ships with mandatory benchmark run; unchecked adapter is rejected; Receipt signers: Tech Lead + AI/Model Engineer + Director of AI Modelling.

---

### A4 — Dataset Builder + Training Lab (PEFT/QLoRA)

**Category:** AI **· Priority:** P1 **· Depends on:** R1, A1, A3

**Purpose.** V4 §18.11. Workstation-gated, off by default. Users build datasets from corpus, then run PEFT/QLoRA training via the `py-train` sidecar. Evaluated before any adapter can be promoted via A3.

**DoR:** dependencies green; hardware-fit probe gates Training Lab enablement (requires ≥ 16 GB VRAM for small adapters, ≥ 24 GB for larger); Director sign-off on dataset before training.

**Safety rules (non-negotiable):**
- Training never blocks UI.
- Training jobs checkpointed every N steps.
- Auto-resume on restart from checkpoint.
- Adapter evaluation mandatory (cannot skip).
- No auto-promotion (Invariant I1 variant; always user-triggered; always audit-logged).

**MCP interface:** `dataset_build`, `training_run`, `training_status`, `training_cancel`, `evaluation_run`, `adapter_export`.

**Test matrix:** ≥ 40 tests + sample training run on tiny fixture; ≥ 90 % coverage.

**Budget:** QLoRA on Qwen3-7B with ~10k training examples ≤ 4 h on RTX 4090; progressively bounded by Governor.

**Gate (A4):** sample training completes; adapter emits; evaluation blocks promotion until gates pass; Receipt signers: Tech Lead + AI/Model Engineer + Director of AI Modelling.

---

## 4.9 Module specifications (P-tier — Presentation)

### P1 — Reader + Annotations + Highlights

**Category:** Presentation **· Priority:** P0 **· Depends on:** L1, D1

**Purpose.** V3 §6.6 + V4 §19.4: high-trust reading UI — page image + extracted text toggle, transliteration toggle, source-anchor display, linked references drawer, "send to topic workspace", "compare related passages", citation copy.

**DoR:** upstream green; PDF viewer (react-pdf + pdf.js) integrated; annotation schema in F3.

**Data:** `annotations`, `highlights`, `note_threads` (Part 5 §5.1).

**MCP interface:** `reader_open`, `reader_page`, `highlight_add/remove`, `annotation_add/list`, `note_create/update/search`.

**UX non-negotiables:**
- Page image + text alternative always (a11y + search).
- Zoom 50–200 %.
- Keyboard navigation (arrow keys, pg up/dn, home/end, `/` for search).
- Last-read persistence per document.
- Transliteration toggle switches all supported schemes.
- Axe-core zero.

**Test matrix:** ≥ 80 tests; ≥ 85 % coverage; E2E keyboard walkthrough.

**Gate (P1):** annotations durable across restart; Receipt signers: Tech Lead + Frontend Lead + QA Lead.

---

### P2 — Unified Search UI

**Category:** Presentation **· Priority:** P0 **· Depends on:** R2, R3

**Purpose.** V3 §6.7 + V4 §19.2: unified search with BM25 + semantic + script-aware (auto-transliteration) + filters (folder, lang, AI-ready, canon, tradition). Result provenance preserved; ranking reasons shown in advanced mode.

**UX:** filter bar, result card with folder path + language badge + AI-ready badge + snippet + source-page link, "explain this ranking" toggle.

**Test matrix:** ≥ 60 tests; ≥ 85 % coverage; axe-core zero.

**Gate (P2):** filters compose; IAST query auto-finds Devanagari hits; Receipt signers: Tech Lead + Frontend Lead + Search/Retrieval Engineer.

---

### P3 — Drafts + Citations + Export

**Category:** Presentation **· Priority:** P0 **· Depends on:** P1, A2

**Purpose.** V3 §6.8: rich draft editor (Tiptap 2), autosave, citation insertion from reader/library, bibliography generation, DOCX/PDF/Markdown export, linked drafts.

**Export stack:** Typst for PDF (fast, programmable, Indic-friendly); `docx` npm for DOCX; native for Markdown.

**UX:** drag citation from reader/topic card into draft; insert quick-analysis summary; insert research questions.

**Test matrix:** ≥ 50 tests; ≥ 85 % coverage; exported DOCX opens in Word/LibreOffice without errors; PDF renders Devanagari correctly.

**Gate (P3):** fixture draft with 20 citations exports cleanly; study dossier Markdown + DOCX + PDF all export correctly with Devanagari rendering verified; Receipt signers: Tech Lead + Frontend Lead + QA Lead. *[AMD-006/SG-3]*

---

### P4 — Job Monitor + Resource Monitor

**Category:** Presentation **· Priority:** P0 **· Depends on:** F5, F6, F7

**Purpose.** V4 §18.13: queue view, current batch size, RAM/VRAM/CPU telemetry, pause/resume/cancel, error details, retry-from-checkpoint, scheduling windows.

**P4 Sidecar Health Heartbeat sub-specification** *(SE-2)*

Every Python sidecar writes a heartbeat JSON line to stdout every 2 seconds:
```json
{"type":"heartbeat","sidecar":"py-ocr","pid":12345,"status":"idle|busy|throttled","governor_level":"green","ts_ms":1234567890}
```
Main process collects heartbeats. Missed > 6 s → `unresponsive`. Missed > 10 s → `crashed` → supervised restart.

**P4 Sidecar Health Panel** (sub-panel in P4 Job Monitor — visual health lights per sidecar):
- 🟢 Idle / 🟡 Busy / 🟠 Throttled / 🔴 Crashed (with "Restarting…") / ⚪ Not loaded.
- Clicking a row shows: last 20 log lines, current RAM/CPU, "Force restart" button (audit-logged).

**Tests (≥ 8 new):** kill py-ocr → red within 12 s → auto-restart → green within 30 s; throttled shows amber; `unresponsive` before `crashed`; force-restart audit-logged.



**UX:** live-updating queue table with virtualization; telemetry sparklines; Governor level pill (green/yellow/orange/red) always visible.

**Test matrix:** ≥ 40 tests; axe-core zero; 500 queued items don't lag UI.

**Gate (P4):** live updates under 1 s; overnight schedule honored; Receipt signers: Tech Lead + Frontend Lead + Performance Lead.

---

**Sub-module P4.1 — Governor Intervention UI** *(AMD-013)*

**Purpose.** Provide clear, non-alarming, actionable user notifications when the Governor (F5)
transitions between levels. Prevents users from interpreting Governor-throttled feature
unavailability as app malfunction.

**Components:** `GovernorBanner` (persistent, orange+) · `GovernorToast` (auto-dismiss 8s,
yellow→orange) · `GovernorDetailSheet` (slide-in via "Why?") · `GovernorStatusPill`
(always-visible bottom-left status bar).

**Transition messages:**

| Transition | Component | Message |
|---|---|---|
| green → yellow | StatusPill amber | "GyanGanj is managing resources. AI responses may be slower." |
| yellow → orange | Toast (8s) | "High memory load — reranking paused. Search and reading unaffected." |
| orange → red | Persistent banner | "System under heavy load. AI features paused. Lexical search available. [Why?] [Manage]" |
| red + ESM | Persistent banner | "AI paused to protect system stability. Reading and search available. [View details]" |
| any → green | Banner (3s auto-dismiss) | "Resources recovered — all features restored." |

**Accessibility:** `role="alert"` + `aria-live="polite"` (orange); `aria-live="assertive"` (red).
Dismiss keyboard-focusable. Color never sole indicator — icons alongside (✅ ⚠️ 🔴).

**Tests (≥ 12 new):** each transition shows correct message; aria-live fires correctly;
"Why?" opens detail sheet; reduced-motion mode; keyboard-only walkthrough; axe-core zero.

---

**Sub-module P4.2 — Sidecar Heartbeat Monitor** *(AMD-013 — formal spec superseding SE-2)*

**Contract:** `packages/contracts/sidecar-health.ts` — `SidecarHeartbeat`, `GlobalHealthReport`,
`SidecarActionRequest`.

**Heartbeat:** every sidecar emits a `SidecarHeartbeat`-shaped JSON line every 2 s.
F5 supervisor validates against contract; updates `GlobalHealthReport`. Served via SSE
at `GET /v2/sidecars/health` (push interval 2 s).

**Escalation thresholds:**

| Missed | Duration | Action |
|---|---|---|
| 3 | 6 s | Status → degraded; amber in panel |
| 5 | 10 s | Status → crashed; auto-restart attempt 1 |
| 10 | 20 s | Auto-restart attempt 2 (exponential backoff) |
| 15 | 30 s | Circuit breaker; user notified; manual restart required |

`can_restart_all: true` only when `governor_level === "green"`.

**Panel:** 5 rows (one per sidecar) with: name · status dot · RAM MB · CPU % · ping ms ·
action button (`ping / restart / stop / clear_cache`). "Restart all engines" disabled when
`can_restart_all === false`.

**New endpoints:** `GET /v2/sidecars/health` (SSE) · `POST /v2/sidecars/action`.
**MCP:** `sidecar_health` (read-only) · `sidecar_action`.

**New error codes:** `SIDECAR_ACTION_BLOCKED_GOVERNOR` (503) · `SIDECAR_NOT_FOUND` (404).

**Combined P4 DoR additions *(AMD-013)*:**
- `[ ] P4.1: GovernorBanner, GovernorToast, GovernorStatusPill; all four messages correct; axe-core zero.`
- `[ ] P4.2: sidecar-health.ts; GlobalHealthReport SSE; restart audit-logged; circuit breaker tested.`



**P4 Role Dashboard sub-specification** *(AMD-011 — Agent-to-Human transparency)*

**`role_events` table** (additive migration — full DDL in §5.1):
Tracks all structured LEDGER events. Background `chokidar` watcher parses `LEDGER.md` for `[EVENT:...]` tags and inserts rows automatically.

**Role Dashboard UI panels:**

**1. Agent Status Row** (always visible at top of P4):
- Green dot: session-start in last 24 h. Amber: 24–72 h. Red: > 72 h during active sprint → AGENT-SM escalation.

**2. Open Blocks & Holds** — table of unresolved `role_events`: Type, Module, Summary, timestamp, "View LEDGER line" link.

**3. Recent Decisions** — last 20 resolved events (approvals, gate signs, acceptances).

**4. Module Gate Map** — heatmap of all module IDs coloured by STATE.md status: grey (not started), blue (in-progress), amber (gate-red), green (gate-green), dark-green (integrated), red (regressed).

**New API endpoint:** `GET /v2/role-dashboard/status` → `{agent_status[], open_blocks[], recent_decisions[], module_gate_map}`. MCP: `role_status` (read-only).

**LEDGER structured event format addition (§0.7.4):** Every AGENT-* LEDGER entry must include a machine-parseable `[EVENT:type|module:id|artifact:id|resolved:bool]` tag on the entry line for the watcher.



---

### P5 — Onboarding + Hardware Fit Check

**Category:** Presentation **· Priority:** P0 **· Depends on:** F5, L5

**Purpose.** First-run flow — UI language, theme, storage location, hardware probe → tier recommendation → Ollama install prompt if missing, sample corpus option, desktop system overview.

**DoR:** L5 + F5 green; flow states defined; sample corpus approved by Director.

**UX non-negotiables:** non-blocking (Ollama missing doesn't block core library); keyboard-reachable; reduced-motion respected.

**Test matrix:** ≥ 40 tests; E2E first-run flow; axe-core zero.

**Gate (P5):** fresh install finishes onboarding in ≤ 90 s; Ollama-missing path works; Receipt signers: Tech Lead + Frontend Lead + QA Lead.

---

**Sub-module P5.1 — Dependency Health Check** *(AMD-013)*

**Purpose.** The Onboarding screen exposes a "System Readiness" panel reading the F1.1 probe
result and verifying 127.0.0.1 sidecar ports are available. Users see a clear readiness
picture before their first upload.

**Port registry (frozen — Amendment to change):**
```ts
export const SIDECAR_PORTS = {
  "py-ocr": 27180, "py-xlate": 27181, "py-sanskrit": 27182,
  "py-jyotish": 27183, "py-train": 27184
} as const;
```

**Eight required checks:**

| Check | Method | States |
|---|---|---|
| Bundled Python | F1.1 probe imports_ok = 6 | ✅ Ready / ❌ Failed |
| OCR engine | paddleocr import ok + port 27180 free | ✅ / ⚠️ / ❌ |
| Translation engine | indicTrans import ok + port 27181 free | ✅ / ⚠️ / ❌ |
| Sanskrit NLP | sanskrit_parser import ok + port 27182 free | ✅ / ⚠️ / ❌ |
| Jyotish engine | pyswisseph import ok + ephe files present | ✅ / ⚠️ / ❌ |
| Ollama | HTTP GET 127.0.0.1:11434 ≤ 500 ms | ✅ AI ready / ⚠️ Not installed |
| Disk space | ≥ 5 GB free | ✅ / ⚠️ Low |
| Electron security | §F1 fuses verified | ✅ Secure |

Each row: ✅ green (met) · ⚠️ amber (optional missing) · ❌ red (required broken).
"Fix" CTA on any red row. "Recheck" button re-runs all checks.

**P5 DoR addition *(AMD-013)*:**
`[ ] P5.1: System Readiness panel; all 8 checks; 3 states per row; "Fix" CTA; axe-core zero.`

**P5 Gate addition:** System Readiness panel renders correctly for all 8 checks in all 3
states; keyboard-navigable; axe-core zero; "Recheck" re-runs correctly. [AMD-013]

**Tests (≥ 10 new):** all-green; Ollama-missing amber; wheel-missing red; port-conflict red;
disk-low warning; each CTA keyboard-reachable; re-check button works; result persists to
settings key.



**P5 Audit-Log Integrity Badge sub-specification** *(SE-4)*

A **System Integrity badge** appears in two locations:

**1. Settings > About > System Integrity:** Shows status of audit log HMAC chain, corpus shards, model packs, and bundled Python — each with last-verified timestamp and pass/fail indicator. Triggers a fresh background scan every 30 minutes; stale after 60 minutes (shows ⏳ Checking…). "⚠️ Backup available: never" row with [Create backup now] CTA.

**2. P5 Onboarding completion screen:** Single "Integrity: ✅" pill in the system status row.

Implementation: reads from `system_integrity_last_check` settings key (written by F6 startup audit chain + F4 shard scan + AMD-007 Python check).

**Tests (≥ 6 new):** green after clean startup; amber after 60 min without re-check; red after HMAC tamper (from chaos test); CTA reachable; badge updates within 5 s of completed scan; P5 pill reflects current state.



---

### P6a — Numerology engines (Chaudhry Chaldean, Lo Shu, Bender/Millman, Kua)

**Category:** Presentation **· Priority:** P1 **· Depends on:** F3

**Purpose.** Classical numerology engines implementing the exact algorithms frozen in the user's stored configuration. Deterministic, byte-stable, unit-testable.

**Algorithms (frozen per user memory):**
- **Chaudhry Chaldean:** letter values A/I/J/Q/Y=1 … O/Z=7, F/P=8, no letter=9; Driver / Basic / Conductor reductions; friendship matrix (non-reciprocal); period sequence 1→2→9→4→3→8→5→7→6; Dangerous-4 rule; 12-position map.
- **Lo Shu grid:** fixed magic square; three-layer population (DOB digits, Driver, Conductor); 8 arrows (3 rows + 3 cols + 2 diagonals) with strength/weakness rules.
- **Bender/Millman:** sum every digit of full DOB (no component pre-reduction); keep compound; reduce once; return `"XX/Y"`; 45-path labels with **in-house interpretive text** (Millman text is copyrighted).
- **Kua (Feng Shui):** Li-Chun adjustment (Sun longitude 315° — Swiss Ephemeris P6b); formulas by pre/post-2000 and gender; Kua-5 remap.

**Data:** `subjects`, `numerology_profiles`, `lo_shu_grids`, `life_paths`, `kua_profiles` (Part 5 §5.1).

**MCP interface:** `numerology_compute`, `numerology_compatibility`, `numerology_name_suggest`, `lo_shu_compute`, `life_path_compute`, `kua_compute`, `kua_placement_advice`.

**Ethics (per user memory — baked into UX):** symbolic framing only; never predict death/tragedy; translate "dangerous" → "extra care warranted"; suggest used-name variants per domain rather than legal name changes.

**Test matrix:**
- Cheiro's published examples as Chaldean fixtures (≥ 50).
- Hand-computed Lo Shu fixtures (≥ 50 DOBs).
- Millman 45 paths each with ≥ 3 verified DOBs.
- Li-Chun boundary tests for Kua (DOBs spanning Feb 3/4/5 near midnight).
- Property tests: reduction idempotence on single digits.
- ≥ 150 tests; **≥ 98 % coverage** (determinism demands it).

**Gate (P6a):** all fixtures pass byte-for-byte; Receipt signers: Tech Lead + QA Lead + PO.

---

### P6b — Jyotish (Swiss Ephemeris + PyJHora sidecar)

**Category:** Presentation **· Priority:** P1 **· Depends on:** F3, F5

**Purpose.** Vedic astrology computation: planetary positions, ascendant, nakshatra/pada, Vimshottari Mahadasha/Antardasha/Pratyantar, 16 vargas, major yogas, panchang. Swiss Ephemeris for astronomical core; PyJHora for vargas/dashas/yogas.

**License gates (hard, resolved in F1):** SE Professional purchased **or** project ships AGPL; PyJHora AGPL handled the same way **or** the subset reimplemented from Parashara.

**DoR:** F3 + F5 green; `py-jyotish` sidecar scaffolded; ephemeris files bundled in `resources/ephe/` (1800–2100, ~8 MB); default ayanamsa = Lahiri; default house system = Whole Sign.

**Data:** `jyotish_charts`, `dashas`, `vargas`, `yogas` (Part 5 §5.1).

**MCP interface:** `jyotish_chart`, `jyotish_dasha`, `jyotish_varga`, `jyotish_yogas`, `panchang`.

**Golden dataset:** 20 birth charts cross-validated byte-by-byte against JHora desktop output.

**Test matrix:** ≥ 80 tests + golden; **≥ 98 % coverage** (astronomical code must be bit-exact).

**Budget:** chart computation ≤ 500 ms including vargas + yogas on Tier C.

**Security:** sidecar bound 127.0.0.1 with shared-secret auth; ephemeris files SHA-256 verified on startup.

**Gate (P6b):** 20-chart cross-validation passes; license decision filed and compliant; Receipt signers: Tech Lead + AI/Model Engineer + Legal (license) + PO.

**P6b Computation Constants sub-specification** *(AMD-010 — Invariant I6 reproducibility)*

Every `jyotish_charts` row stores the exact constants used at computation time. Additive migration:

```sql
ALTER TABLE jyotish_charts
  ADD COLUMN ayanamsa_name      TEXT NOT NULL DEFAULT 'lahiri',
  ADD COLUMN ayanamsa_value_deg REAL NOT NULL DEFAULT 0.0,
  ADD COLUMN node_type          TEXT NOT NULL DEFAULT 'true'
    CHECK(node_type IN ('true','mean')),
  ADD COLUMN sunrise_def        TEXT NOT NULL DEFAULT 'geographic'
    CHECK(sunrise_def IN ('geographic','apparent','disc_centre')),
  ADD COLUMN se_version         TEXT NOT NULL,
  ADD COLUMN pyjhora_version    TEXT NOT NULL,
  ADD COLUMN ephe_path          TEXT NOT NULL,
  ADD COLUMN computation_note   TEXT;
```

Supported ayanamsas (v1.0): `lahiri` (default), `raman`, `krishnamurti`, `true_chitrapaksha`, `yukteshwar`, `bv_raman`, `fagan_bradley`, `custom:{value_deg}`. Additions require AGENT-DIRECTOR ontology sign-off.

When re-opening a chart computed with an older `se_version`, the app warns: "Chart computed with SE {old}. Installed: {new}. [Recompute] [Keep original]."

`jyotish_chart` request gains: `ayanamsa`, `node_type`, `sunrise_def` fields (all optional with documented defaults). Response echoes all constant values.



---

## 4.10 Module specifications (E-tier — Extensions)

### E2 — MCP Server (stdio + loopback HTTP)

**Category:** Extension **· Priority:** P0 **· Depends on:** F2, all P0 services

**Purpose.** V3 §6.11 + V4 §27. Expose every P0 service as MCP tools for external clients (Claude Desktop, Cursor, other MCP-capable hosts). Two transports: internal stdio (utility process, no auth) and optional loopback Streamable HTTP (disabled by default, Origin allowlist, off → user opt-in with a visible dialog).

**Resources per V4 §27.3:**
```
gyanganj://corpus/documents/{id}
gyanganj://corpus/segments/{id}
gyanganj://topic/index
gyanganj://topic/{topic_id}
gyanganj://graph/topic/{topic_id}
gyanganj://summary/topic/{topic_id}/latest
gyanganj://jobs/{job_id}
gyanganj://models/registry
gyanganj://training/runs/{run_id}
```

**Tools per V4 §27.4 + all P0 endpoints in Appendix A:** every MCP tool exported follows the naming `{service}_{verb}` (snake_case).

**Prompts per V4 §27.5:**
- `topic_synthesis_prompt_v1`
- `compare_traditions_prompt_v1`
- `explain_passage_with_citations_v1`
- `build_topic_brief_v1`
- `detect_contradictions_prompt_v1`

**Rules (frozen):** schemas versioned; tools permission-scoped; resources read-only by default; long ops return job IDs; prompts grounded in local resources; no hidden network deps.

**Test matrix:** MCP conformance suite (initialize, capability list, resource list/get, tool call w/ schema validation, prompt list/get, error mapping, shutdown); ≥ 80 tests; ≥ 95 % coverage.

**Security:** loopback HTTP off by default; when on, Origin allowlist + ephemeral token; never exposed beyond loopback unless user explicitly accepts 3-step warning dialog; rate-limited per session.

**Gate (E2):** external Claude Desktop test: discover server, list tools, call 10 tools, verify outputs; stay on `@modelcontextprotocol/sdk` v1.x; Receipt signers: Tech Lead + Security Lead + QA Lead.

---

### E3 — Release Pipeline (signing, notarization, auto-update)

**Category:** Extension **· Priority:** P0 **· Depends on:** all P0 modules

**Purpose.** Deterministic reproducible builds, signed + notarized binaries across macOS (arm64 + x64), Windows (x64), Linux (x64 + arm64); auto-update via electron-updater against signed manifest; staged rollout 10 % → 50 % → 100 % with auto-rollback when crash-free users < 99 %.

**DoR:** Apple Developer ID active; Azure Trusted Signing active; GitHub-hosted releases or self-hosted endpoint provisioned; lockfile + model-SHA reproducibility verified.

**Artifacts:** DMG + zip (macOS); NSIS installer + portable zip (Windows); AppImage + deb + rpm (Linux). All Sigstore cosign attested.

**Test matrix:** signature/notarization verification on fresh clean machines per OS; auto-update upgrades and rolls back cleanly.

**Gate (E3):** all three OS artifacts install, sign-verify, update, and rollback; Receipt signers: Release Engineer + Tech Lead + Security Lead + PO.

---

### E4 — V3 → V4 Migration Tool

**Category:** Extension **· Priority:** P1 **· Depends on:** L1, L2, L3, D1, D6

**Purpose.** One-time migration for existing V3 users: read V3 SQLite + ChromaDB → export documents, folders/collections (V3 → V4 folder mapping), metadata, annotations → re-ingest through V4 pipeline into V4 storage.

**DoR:** V3 DB access pattern documented; V3 → V4 mapping doc approved by PO.

**Mapping rules:**
- V3 collections → V4 collections (preserve).
- V3 documents → V4 documents; reparent to root folder unless user has set folder mapping preferences.
- V3 tags → V4 tags (preserve).
- V3 ChromaDB vectors → **discarded**; re-embed via V4 BGE-M3 (ChromaDB collections had different embedding model).
- V3 annotations + highlights → V4 equivalents.
- V3 drafts → V4 drafts.

**Migration modes:** (a) dry-run (report what would change); (b) side-by-side (copy V4 next to V3, keep V3 intact); (c) in-place (decommission V3 after V4 verified).

**Test matrix:** migration from synthetic V3 fixtures (100 docs, 50 annotations, 20 drafts) preserves all user data; ≥ 30 tests; ≥ 90 % coverage.

**Gate (E4):** round-trip test: fresh V3 DB → migrate → V4 contains all data; Receipt signers: Tech Lead + QA Lead + PO.

---

### I1 — i18n shell (English-only at v1.0) *(AMD-003)*

**Category:** Presentation **· Priority:** P1 **· Depends on:** F1

**Purpose.** Scaffold the internationalisation infrastructure so every user-visible string in the renderer passes through a typed `t()` function backed by `i18next`. At v1.0 launch, only English (`en`) is shipped. No renderer component may hardcode an English string directly in JSX.

**Blocks:** All renderer modules (P1, P2, P3, P4, P5, L1, L3, R6, R7, A2, A3) depend on `t()` existing before their components are written.

**DoR:**
- [ ] F1 `GATE-GREEN`.
- [ ] `i18next` ≥ 24.x + `react-i18next` ≥ 15.x + `i18next-icu` pinned in `FROZEN_STACK.json`.
- [ ] `packages/ui/locales/en.json` structure agreed (flat dot-notation: `"reader.toolbar.zoom": "Zoom"`).
- [ ] No-hardcoded-strings CI lint script (`scripts/lint/no-hardcoded-strings.ts`) authored.
- [ ] V4.1 targets declared in LEDGER: Hindi (`hi`), Tamil (`ta`).
- [ ] P5 language selector scoped: English only; "More languages — coming soon" greyed.

**Technology (frozen):** `i18next` ≥ 24.x · `react-i18next` ≥ 15.x · `i18next-icu` (ICU MessageFormat pluralisation) · `@formatjs/intl` (date/number/list via `Intl` API). No external CDN. All bundled.

**Key naming convention:** `{module}.{component}.{element}[.{state}]`
Examples: `"reader.toolbar.zoom"`, `"error.UPLOAD_CHECKSUM_MISMATCH"`, `"governor.level.orange"`, `"topic.card.confidence.low"`.

Every error code in Part 6 §6.3 maps to `"error.{CODE}"`. UI shows localised string; raw code is visible in a collapsible "details" panel for support.

**MCP interface:** none — i18n is renderer-only.

**Sprint placement:** Sprint 1 alongside F1 and F3.

**Test matrix:**
- `t('reader.toolbar.zoom')` returns the English string for `en`; returns the key itself for an unknown locale (never crashes).
- Missing keys log a warning, never throw.
- CI no-hardcoded-strings grep fails on any JSX text node not wrapped in `{t(...)}`.
- ≥ 20 tests; ≥ 90 % coverage on the i18n utility wrapper.

**Part 1 §1.4 Scope freeze addition:** "i18n: English-only UI at v1.0 launch; i18next infrastructure scaffolded; Hindi and Tamil targeted for V4.1."

**Gate (I1):** CI no-hardcoded-strings lint passes on the full renderer codebase; `t()` round-trips for all 6.3 error codes; Receipt signers: Tech Lead + Frontend Lead.

---



## 5.1 Control-plane DB (SQLite + Drizzle)

All tables use UUIDv7 (`id` as TEXT), millisecond-epoch timestamps (`INTEGER`), and `CHECK`-enforced enums. Foreign keys `ON`, WAL mode, SQLCipher-encrypted.

```sql
-- Folders (L1)
CREATE TABLE folders (
  id TEXT PRIMARY KEY,
  parent_id TEXT REFERENCES folders(id) ON DELETE CASCADE,
  name TEXT NOT NULL,
  sort_index INTEGER NOT NULL DEFAULT 0,
  color TEXT, icon TEXT,
  created_at INTEGER NOT NULL, updated_at INTEGER NOT NULL,
  UNIQUE(parent_id, name)
);
CREATE INDEX idx_folders_parent ON folders(parent_id, sort_index);

-- Documents (L1)
CREATE TABLE documents (
  id TEXT PRIMARY KEY,
  folder_id TEXT REFERENCES folders(id),
  filename TEXT NOT NULL,
  mime TEXT, size_bytes INTEGER NOT NULL,
  sha256 TEXT NOT NULL,
  storage_path TEXT NOT NULL,
  primary_language TEXT, language_confidence REAL, script TEXT,
  secondary_languages_json TEXT,
  page_count INTEGER,
  status TEXT CHECK(status IN ('staged','ingesting','ready','error','quick-reanalyze')) NOT NULL DEFAULT 'staged',
  quick_analysis_ready INTEGER NOT NULL DEFAULT 0,   -- 0/1
  quick_analysis_status TEXT,
  quick_analysis_updated_at INTEGER,
  analysis_profile TEXT, analysis_summary_json TEXT,
  language_detection_version TEXT,
  imported_at INTEGER NOT NULL, updated_at INTEGER NOT NULL
);
CREATE INDEX idx_doc_folder ON documents(folder_id);
CREATE UNIQUE INDEX uniq_doc_sha ON documents(sha256);
CREATE INDEX idx_doc_lang ON documents(primary_language);
CREATE INDEX idx_doc_qa ON documents(quick_analysis_ready);

-- Pages (D1) — optional page-level metadata (text-layer or OCR'd)
CREATE TABLE pages (
  document_id TEXT REFERENCES documents(id) ON DELETE CASCADE,
  page_number INTEGER NOT NULL,
  text_extract TEXT, ocr_confidence REAL,
  language_code TEXT, language_confidence REAL,
  image_path TEXT,
  PRIMARY KEY(document_id, page_number)
);

-- Tags (L1)
CREATE TABLE tags (id TEXT PRIMARY KEY, name TEXT UNIQUE NOT NULL, color TEXT);
CREATE TABLE document_tags (document_id TEXT NOT NULL, tag_id TEXT NOT NULL,
  PRIMARY KEY(document_id, tag_id),
  FOREIGN KEY(document_id) REFERENCES documents(id) ON DELETE CASCADE,
  FOREIGN KEY(tag_id) REFERENCES tags(id) ON DELETE CASCADE);

-- Collections (V3 carryover; cross-cutting overlay)
CREATE TABLE collections (id TEXT PRIMARY KEY, name TEXT UNIQUE NOT NULL, description TEXT, created_at INTEGER NOT NULL);
CREATE TABLE collection_documents (collection_id TEXT, document_id TEXT,
  PRIMARY KEY(collection_id, document_id),
  FOREIGN KEY(collection_id) REFERENCES collections(id) ON DELETE CASCADE,
  FOREIGN KEY(document_id) REFERENCES documents(id) ON DELETE CASCADE);

-- Upload sessions (L2)
CREATE TABLE upload_sessions (
  id TEXT PRIMARY KEY,
  file_name TEXT NOT NULL,
  declared_size INTEGER NOT NULL,
  mime_type TEXT,
  target_folder_id TEXT REFERENCES folders(id),
  status TEXT CHECK(status IN ('active','paused','complete','failed','cancelled','expired')) NOT NULL,
  chunk_size INTEGER NOT NULL,
  chunk_count INTEGER NOT NULL,
  received_chunks_json TEXT,
  sha256_expected TEXT, sha256_actual TEXT,
  temp_file_path TEXT NOT NULL,
  resume_token_hmac TEXT NOT NULL,
  document_id TEXT REFERENCES documents(id),
  error_code TEXT, error_message TEXT,
  created_at INTEGER NOT NULL, updated_at INTEGER NOT NULL, expires_at INTEGER NOT NULL
);
CREATE INDEX idx_upload_status ON upload_sessions(status, updated_at);

CREATE TABLE upload_chunks (
  session_id TEXT NOT NULL,
  chunk_index INTEGER NOT NULL,
  byte_offset INTEGER NOT NULL, byte_length INTEGER NOT NULL,
  sha256 TEXT NOT NULL,
  committed_at INTEGER,
  PRIMARY KEY(session_id, chunk_index),
  FOREIGN KEY(session_id) REFERENCES upload_sessions(id) ON DELETE CASCADE
);

-- Source registry (L4)
CREATE TABLE source_registry (
  id TEXT PRIMARY KEY,
  kind TEXT CHECK(kind IN ('upload','folder-import','corpus-pack','model-pack','adapter')) NOT NULL,
  sha256 TEXT NOT NULL, bytes INTEGER NOT NULL,
  source_url_or_path TEXT, storage_path TEXT,
  license TEXT NOT NULL, license_url TEXT,
  provenance_chain_json TEXT,
  canonical_ref_map_json TEXT,
  trust_state TEXT CHECK(trust_state IN ('pending_review','approved','restricted','revoked')) NOT NULL DEFAULT 'pending_review',
  approved_by TEXT, approved_at INTEGER,
  created_at INTEGER NOT NULL, updated_at INTEGER NOT NULL
);
CREATE INDEX idx_source_trust ON source_registry(trust_state);

CREATE TABLE corpus_manifests (
  id TEXT PRIMARY KEY,
  pack_name TEXT NOT NULL, version TEXT NOT NULL,
  manifest_sha256 TEXT NOT NULL, signature TEXT NOT NULL,
  installed_at INTEGER, uninstalled_at INTEGER,
  source_registry_id TEXT REFERENCES source_registry(id)
);

-- Jobs (F7)
CREATE TABLE jobs (
  id TEXT PRIMARY KEY,
  type TEXT NOT NULL,
  priority TEXT CHECK(priority IN ('critical','user-interactive','default','background','idle')) NOT NULL,
  resource_class TEXT CHECK(resource_class IN ('cpu-light','cpu-heavy','gpu-light','gpu-heavy','io-heavy','net')) NOT NULL,
  status TEXT CHECK(status IN ('queued','running','paused','completed','failed','cancelled')) NOT NULL,
  input_json TEXT NOT NULL, output_json TEXT,
  progress_pct INTEGER NOT NULL DEFAULT 0, progress_note TEXT,
  error_code TEXT, error_message TEXT,
  attempts INTEGER NOT NULL DEFAULT 0,
  created_at INTEGER NOT NULL, started_at INTEGER, completed_at INTEGER,
  parent_id TEXT REFERENCES jobs(id)
);
CREATE INDEX idx_jobs_status ON jobs(status, priority, created_at);

CREATE TABLE job_checkpoints (
  job_id TEXT NOT NULL,
  seq INTEGER NOT NULL,
  payload_json TEXT NOT NULL,
  created_at INTEGER NOT NULL,
  PRIMARY KEY(job_id, seq),
  FOREIGN KEY(job_id) REFERENCES jobs(id) ON DELETE CASCADE
);

-- Settings (L5)
CREATE TABLE settings (key TEXT PRIMARY KEY, value_json TEXT NOT NULL, updated_at INTEGER NOT NULL);

-- Devices ()
CREATE TABLE devices (
  id TEXT PRIMARY KEY,
  display_name TEXT NOT NULL,
  platform TEXT,
  public_key TEXT NOT NULL,
  paired_at INTEGER NOT NULL,
  last_seen_at INTEGER,
  revoked_at INTEGER,
  scope_json TEXT NOT NULL     -- read-only scope enumeration
);

-- Audit (F6)
CREATE TABLE audit_events (
  seq INTEGER PRIMARY KEY AUTOINCREMENT,
  ts INTEGER NOT NULL,
  actor TEXT NOT NULL,
  op TEXT NOT NULL,
  args_json TEXT, result_json TEXT,
  prev_hmac TEXT, hmac TEXT NOT NULL
);

-- Book analysis artifacts (V3 carryover; D1/R6 augmented)
CREATE TABLE book_analysis_artifacts (
  id TEXT PRIMARY KEY,
  document_id TEXT NOT NULL REFERENCES documents(id) ON DELETE CASCADE,
  artifact_type TEXT NOT NULL,         -- summary_short, summary_long, keywords, questions, …
  payload_json TEXT NOT NULL,
  version TEXT NOT NULL,
  model_version TEXT,
  created_at INTEGER NOT NULL
);
CREATE INDEX idx_artifacts_doc ON book_analysis_artifacts(document_id, artifact_type);

-- Model registry (A3)
CREATE TABLE model_registry (
  id TEXT PRIMARY KEY,
  name TEXT NOT NULL, version TEXT NOT NULL,
  role TEXT NOT NULL,            -- chat|embed|rerank|translate|ocr|train
  runtime TEXT NOT NULL,         -- ollama|llama.cpp|hf|paddle
  sha256 TEXT, size_bytes INTEGER,
  vram_required INTEGER,
  license TEXT NOT NULL,
  installed_at INTEGER, default_for_role INTEGER NOT NULL DEFAULT 0
);

-- Adapter registry (A3/A4)
CREATE TABLE adapter_registry (
  id TEXT PRIMARY KEY,
  name TEXT NOT NULL, base_model_id TEXT REFERENCES model_registry(id),
  sha256 TEXT NOT NULL, size_bytes INTEGER,
  training_run_id TEXT, promotion_state TEXT CHECK(promotion_state IN ('draft','benchmarked','promoted','demoted','rejected')) NOT NULL,
  evaluation_json TEXT, notes TEXT,
  created_at INTEGER NOT NULL, promoted_at INTEGER
);

CREATE TABLE training_runs (
  id TEXT PRIMARY KEY,
  dataset_version TEXT NOT NULL,
  recipe_json TEXT NOT NULL,
  status TEXT CHECK(status IN ('queued','running','paused','completed','failed','cancelled')) NOT NULL,
  started_at INTEGER, completed_at INTEGER,
  adapter_id TEXT REFERENCES adapter_registry(id),
  metrics_json TEXT
);

CREATE TABLE evaluation_runs (
  id TEXT PRIMARY KEY,
  target_kind TEXT NOT NULL,       -- model|adapter|summary
  target_id TEXT NOT NULL,
  gold_set TEXT NOT NULL,
  metrics_json TEXT NOT NULL,
  passed INTEGER NOT NULL,
  ran_at INTEGER NOT NULL
);

-- Topic registry (R6)
CREATE TABLE topic_registry (
  id TEXT PRIMARY KEY,
  canonical_name TEXT NOT NULL,
  alternate_names_json TEXT, scripts_transliterations_json TEXT,
  scope_tags_json TEXT, tradition_tags_json TEXT,
  current_summary_version_id TEXT,
  created_at INTEGER NOT NULL, updated_at INTEGER NOT NULL
);
CREATE UNIQUE INDEX uniq_topic_canonical ON topic_registry(canonical_name);

CREATE TABLE topic_summary_versions (
  id TEXT PRIMARY KEY,
  topic_id TEXT NOT NULL REFERENCES topic_registry(id) ON DELETE CASCADE,
  version INTEGER NOT NULL,
  summary_short TEXT NOT NULL, summary_long TEXT NOT NULL,
  key_points_json TEXT NOT NULL,
  conflicting_interpretations_json TEXT,
  confidence_score REAL NOT NULL,
  evidence_bundle_id TEXT NOT NULL,
  model_version TEXT NOT NULL, prompt_version TEXT NOT NULL,
  published_at INTEGER NOT NULL, published_by TEXT NOT NULL,
  UNIQUE(topic_id, version)
);

CREATE TABLE evidence_bundles (
  id TEXT PRIMARY KEY,
  topic_id TEXT REFERENCES topic_registry(id),
  segment_refs_json TEXT NOT NULL,    -- list of {segment_id, source_ref, score}
  created_at INTEGER NOT NULL
);

-- Numerology (P6a)
CREATE TABLE subjects (
  id TEXT PRIMARY KEY,
  name TEXT NOT NULL, dob TEXT NOT NULL,
  tob TEXT, tz TEXT, birthplace TEXT,
  gender TEXT,
  created_at INTEGER NOT NULL
);

CREATE TABLE numerology_profiles (
  subject_id TEXT PRIMARY KEY REFERENCES subjects(id) ON DELETE CASCADE,
  system TEXT NOT NULL,          -- chaldean|bender|lo_shu|kua
  driver INTEGER, basic INTEGER, conductor INTEGER,
  name_number INTEGER, name_compound INTEGER,
  ruling_planet TEXT,
  flags_json TEXT, details_json TEXT,
  computed_at INTEGER NOT NULL
);

CREATE TABLE lo_shu_grids (
  subject_id TEXT PRIMARY KEY REFERENCES subjects(id) ON DELETE CASCADE,
  grid_json TEXT NOT NULL,
  arrows_json TEXT NOT NULL,
  computed_at INTEGER NOT NULL
);

CREATE TABLE life_paths (
  subject_id TEXT PRIMARY KEY REFERENCES subjects(id) ON DELETE CASCADE,
  strategy TEXT NOT NULL,         -- MILLMAN_45|PYTHAGOREAN_SINGLE|PYTHAGOREAN_MASTER
  compound INTEGER, reduced INTEGER, label TEXT NOT NULL,
  computed_at INTEGER NOT NULL
);

CREATE TABLE kua_profiles (
  subject_id TEXT PRIMARY KEY REFERENCES subjects(id) ON DELETE CASCADE,
  kua_number INTEGER NOT NULL,
  group_ TEXT NOT NULL,           -- east|west
  favorable_directions_json TEXT NOT NULL,
  computed_at INTEGER NOT NULL
);

-- Jyotish (P6b)
CREATE TABLE jyotish_charts (
  id TEXT PRIMARY KEY,
  subject_id TEXT NOT NULL REFERENCES subjects(id) ON DELETE CASCADE,
  ayanamsa TEXT NOT NULL DEFAULT 'lahiri',
  house_system TEXT NOT NULL DEFAULT 'whole-sign',
  planetary_positions_json TEXT NOT NULL,
  ascendant_json TEXT NOT NULL,
  nakshatra TEXT, nakshatra_pada INTEGER,
  computed_at INTEGER NOT NULL
);

CREATE TABLE dashas (
  id TEXT PRIMARY KEY,
  chart_id TEXT NOT NULL REFERENCES jyotish_charts(id) ON DELETE CASCADE,
  level TEXT NOT NULL,          -- maha|antara|pratyantar
  planet TEXT NOT NULL,
  starts_at TEXT NOT NULL, ends_at TEXT NOT NULL,
  parent_id TEXT
);

CREATE TABLE vargas (
  id TEXT PRIMARY KEY,
  chart_id TEXT NOT NULL REFERENCES jyotish_charts(id) ON DELETE CASCADE,
  divisor INTEGER NOT NULL,       -- 1,2,3,4,7,9,10,12,16,20,24,27,30,40,45,60
  positions_json TEXT NOT NULL
);

CREATE TABLE yogas (
  id TEXT PRIMARY KEY,
  chart_id TEXT NOT NULL REFERENCES jyotish_charts(id) ON DELETE CASCADE,
  name TEXT NOT NULL, category TEXT, strength TEXT,
  details_json TEXT
);

-- Role events (P4 Role Dashboard watcher — AMD-011)
CREATE TABLE role_events (
  id TEXT PRIMARY KEY,
  ts INTEGER NOT NULL,
  role TEXT NOT NULL,
  event_type TEXT NOT NULL,
  module_id TEXT,
  artifact_id TEXT,
  summary TEXT NOT NULL,
  detail_ledger_line INTEGER,
  resolved INTEGER NOT NULL DEFAULT 0,
  resolved_at INTEGER,
  created_at INTEGER NOT NULL
);
CREATE INDEX idx_role_events_unresolved ON role_events(resolved, ts);
CREATE INDEX idx_role_events_module ON role_events(module_id, event_type);

-- Corpus QA results (D1 CorpusQA job — AMD-006/SG-1)
CREATE TABLE corpus_qa_results (
  id TEXT PRIMARY KEY,
  document_id TEXT NOT NULL REFERENCES documents(id) ON DELETE CASCADE,
  job_id TEXT NOT NULL REFERENCES jobs(id),
  check_name TEXT NOT NULL,
  severity TEXT CHECK(severity IN ('info','warning','error')) NOT NULL,
  affected_segment_ids_json TEXT,
  detail TEXT,
  created_at INTEGER NOT NULL,
  resolved_at INTEGER
);
CREATE INDEX idx_qa_doc ON corpus_qa_results(document_id, check_name);

-- F8 Auto-Backup schedule (AMD-014)
CREATE TABLE backup_schedule (
  id INTEGER PRIMARY KEY DEFAULT 1,
  enabled INTEGER NOT NULL DEFAULT 1,
  schedule_cron TEXT NOT NULL DEFAULT '0 2 * * *',
  keep_daily INTEGER NOT NULL DEFAULT 7,
  keep_weekly INTEGER NOT NULL DEFAULT 4,
  keep_monthly INTEGER NOT NULL DEFAULT 3,
  passphrase_source TEXT NOT NULL DEFAULT 'app-key'
    CHECK(passphrase_source IN ('app-key','user-passphrase','none')),
  max_backup_size_gb REAL NOT NULL DEFAULT 20,
  notify_on_failure INTEGER NOT NULL DEFAULT 1,
  last_run_at INTEGER, last_run_status TEXT, next_run_at INTEGER
);

-- L9 Study collections (AMD-014)
CREATE TABLE study_collections (
  id TEXT PRIMARY KEY,
  name TEXT NOT NULL, description TEXT,
  color TEXT, icon TEXT, goal_pages INTEGER,
  created_at INTEGER NOT NULL, updated_at INTEGER NOT NULL
);

CREATE TABLE study_collection_documents (
  collection_id TEXT NOT NULL REFERENCES study_collections(id) ON DELETE CASCADE,
  document_id TEXT NOT NULL REFERENCES documents(id) ON DELETE CASCADE,
  added_at INTEGER NOT NULL,
  pages_read INTEGER NOT NULL DEFAULT 0,
  last_read_at INTEGER, notes TEXT,
  PRIMARY KEY (collection_id, document_id)
);

-- P2.1 Saved search queries (AMD-014)
CREATE TABLE saved_searches (
  id TEXT PRIMARY KEY,
  name TEXT NOT NULL, query TEXT NOT NULL,
  filters_json TEXT,
  search_mode TEXT NOT NULL CHECK(search_mode IN ('hybrid','bm25','semantic','lemma')),
  created_at INTEGER NOT NULL, last_used_at INTEGER,
  use_count INTEGER NOT NULL DEFAULT 0
);

-- Annotations (P1)
CREATE TABLE annotations (
  id TEXT PRIMARY KEY,
  document_id TEXT NOT NULL REFERENCES documents(id) ON DELETE CASCADE,
  page INTEGER, bbox_json TEXT,
  segment_id TEXT,
  kind TEXT NOT NULL,           -- highlight|note|bookmark|tag
  payload_md TEXT,
  created_at INTEGER NOT NULL, updated_at INTEGER NOT NULL
);

CREATE TABLE note_threads (
  id TEXT PRIMARY KEY,
  document_id TEXT REFERENCES documents(id) ON DELETE CASCADE,
  title TEXT, body_md TEXT,
  created_at INTEGER NOT NULL, updated_at INTEGER NOT NULL
);

-- Drafts (P3)
CREATE TABLE drafts (
  id TEXT PRIMARY KEY,
  title TEXT NOT NULL, body_md TEXT NOT NULL,
  citations_json TEXT,
  created_at INTEGER NOT NULL, updated_at INTEGER NOT NULL
);
```

## 5.2 Corpus lake (Parquet + LanceDB)

**Parquet shards (canonical at rest):**

```
normalized_segments.parquet schema:
  id STRING, doc_id STRING, order INT32, kind STRING,
  text STRING, normalized_text STRING,
  lang STRING, script STRING,
  source_ref STRING, parent_segment_id STRING,
  page_anchor INT32, chapter_anchor STRING, verse_anchor STRING,
  token_count INT32, ocr_quality REAL,
  metadata STRING (JSON)

segment_embeddings.parquet schema:
  segment_id STRING,
  model STRING, dims INT32,
  dense LIST<FLOAT32>,
  sparse STRUCT<indices: LIST<INT32>, values: LIST<FLOAT32>>

ocr_blocks.parquet schema:
  doc_id STRING, page INT32, block_index INT32,
  bbox LIST<FLOAT32>, text STRING, confidence REAL,
  engine STRING, lang STRING

transliterations.parquet schema:
  segment_id STRING, scheme STRING, text STRING

topic_candidates.parquet schema:
  id STRING, doc_id STRING, segment_id STRING,
  topic_lemma STRING, score REAL, lang STRING,
  extracted_by STRING

entity_candidates.parquet schema:
  id STRING, segment_id STRING, entity_type STRING,
  surface STRING, canonical STRING, score REAL

candidate_edges.parquet schema:
  id STRING, src_segment STRING, dst_segment STRING,
  relation STRING, score REAL,
  evidence STRING (JSON), status STRING

training_examples.parquet schema:
  id STRING, kind STRING, prompt STRING, completion STRING,
  metadata STRING (JSON), provenance STRING

summary_inputs.parquet schema:
  topic_id STRING, segment_id STRING, weight REAL
```

**LanceDB tables (serving + indexing):**

```
chunks (indexed from normalized_segments + segment_embeddings):
  id, doc_id, order, text, context, lang, script, source_ref,
  vector FIXED_SIZE_LIST<FLOAT32, 1024>, sparse STRUCT,
  metadata STRING(JSON)
  INDEXES: IVF_PQ(vector), FTS(text) [ICU tokenizer], scalar(doc_id, lang, source_ref)

chunks_colbert (optional):
  id, doc_id, mv_count, mv_vectors FIXED_SIZE_LIST<FIXED_SIZE_LIST<FLOAT32,128>>

validated_edges:
  id, src_segment, dst_segment, relation, score, evidence STRING

topic_neighborhoods:
  topic_id, neighbors STRING(JSON)
```

Shard manifest (per shard, sibling file):

```json
{
  "shard_id": "sh_20261119_000042",
  "dataset": "normalized_segments",
  "rows": 123456, "bytes": 489327104,
  "sha256": "<64-hex>", "schema_version": "1.0.0",
  "created_at": "2026-11-19T12:34:56Z",
  "closed": true,
  "indexed_into": ["chunks","chunks_fts"],
  "parent_shards": [], "notes": "",
  "hmac": "<base64>"
}
```

## 5.3 Migration from V3

V3 → V4 migration (E4) performs a one-way import; V3 assets are preserved in side-by-side mode until the user confirms. Mapping:

| V3 artifact | V4 target | Notes |
|---|---|---|
| `books` table | `documents` table | `books.collection_id` → a collection entry if present; folder defaults to root unless user supplies map |
| V3 tags | `tags` table | preserved |
| V3 collections | `collections` table | preserved |
| V3 annotations | `annotations` table | schema widened; `segment_id` NULL at first, backfilled after re-segmentation |
| V3 drafts | `drafts` | preserved |
| V3 ChromaDB vectors | **discarded** | re-embedded via BGE-M3 during V4 ingest |
| V3 page images | copied to V4 content store | SHA-256 recomputed |
| V3 Tantra AI session logs | exported as audit log entries | read-only; never mutated |

## 5.4 Model Pack Manifest schema

Every Model Pack installed via Pattern C (§3.1.5) ships with a `MANIFEST.json` at its root. This schema is frozen; any change is itself an Amendment.

### 5.4.1 Control-plane table additions

Add to the control-plane DB (additive migration `migrations/00NN_model_packs.sql`; non-breaking):

```sql
-- Model pack manifests (one row per installed pack)
CREATE TABLE model_pack_manifests (
  id TEXT PRIMARY KEY,              -- equals ModelPackManifest.pack_id
  schema_version TEXT NOT NULL,
  display_name TEXT NOT NULL,
  publisher_name TEXT NOT NULL,
  publisher_url TEXT,
  publisher_gpg_key_id TEXT,
  pack_sha256 TEXT NOT NULL,
  signature TEXT NOT NULL,
  signed_by TEXT NOT NULL,
  manifest_json TEXT NOT NULL,      -- verbatim manifest, retained for audit
  source_url TEXT,                  -- where this pack came from (mirror, HF wrapper, local file)
  installed_at INTEGER NOT NULL,
  uninstalled_at INTEGER,
  hardware_fit_warning_json TEXT,   -- populated iff pack installed over a hardware-fit warning
  benchmark_run_id TEXT             -- FK to evaluation_runs when benchmark_on_install=true
);
CREATE INDEX idx_pack_source ON model_pack_manifests(source_url);

-- Link adapter and model to their source pack (additive columns; existing rows untouched)
ALTER TABLE model_registry   ADD COLUMN manifest_id TEXT REFERENCES model_pack_manifests(id);
ALTER TABLE adapter_registry ADD COLUMN base_model_manifest_id TEXT REFERENCES model_pack_manifests(id);
```

### 5.4.2 Zod schema

```ts
// packages/contracts/model-pack.ts
import { z } from "zod";

export const HexSha256 = z.string().regex(/^[0-9a-f]{64}$/);
export const Quantization = z.enum([
  "F32","F16","BF16","Q8","Q5_K_M","Q4_K_M","Q3_K_S"
]);
export const ModelRole = z.enum([
  "chat","embed","rerank","translate","ocr","layout","transliterate","lang-id","train-base"
]);
export const ModelRuntime = z.enum([
  "ollama","llama.cpp","hf-transformers","paddle","tesseract","node-transformers"
]);

export const ModelFile = z.object({
  path: z.string().min(1).max(256),           // relative to pack root; no "../"
  sha256: HexSha256,
  size_bytes: z.number().int().positive(),
  quantization: Quantization.optional(),
}).strict();

export const PackModel = z.object({
  name: z.string().min(1).max(128),
  version: z.string(),                        // semver or Ollama-style "model:tag"
  role: ModelRole,
  runtime: ModelRuntime,
  files: z.array(ModelFile).min(1).max(64),
  license: z.string().min(1),                 // SPDX identifier preferred
  license_url: z.string().url().optional(),
  vram_required_gb: z.number().nonnegative().optional(),
  ram_required_gb: z.number().nonnegative().optional(),
  source_url: z.string().url(),
  offline_capable: z.literal(true),           // invariant: runs 100% offline post-install
  benchmark_set: z.string().optional(),       // e.g., "IOGS-RET", "SSGS-EN"
  benchmark_threshold: z.record(z.string(), z.number()).optional(),
  notes: z.string().max(2000).optional(),
}).strict();

export const PackDependency = z.object({
  pack_id: z.string(),
  version_range: z.string(),                  // semver range
}).strict();

export const HardwareRequirements = z.object({
  min_ram_gb: z.number().int().positive(),
  min_vram_gb: z.number().nonnegative().optional(),
  min_disk_gb: z.number().int().positive(),
  tier_min: z.enum(["A","B","C"]),
}).strict();

export const PostInstall = z.object({
  set_defaults: z.record(ModelRole, z.string()).optional(),
  register_tokenizers: z.array(z.string()).optional(),
  benchmark_on_install: z.boolean().default(true),
}).strict();

export const UninstallSafety = z.object({
  allow_if_only_source_for_role: z.boolean().default(false),
  warn_on_active_adapters: z.boolean().default(true),
}).strict();

export const ModelPackManifest = z.object({
  schema_version: z.literal("1.0.0"),
  pack_id: z.string().regex(/^[a-z][a-z0-9\-]{1,63}@\d+\.\d+\.\d+$/),
  display_name: z.string().min(1).max(200),
  description: z.string().max(4000).optional(),
  publisher: z.object({
    name: z.string().min(1).max(200),
    url: z.string().url().optional(),
    gpg_key_id: z.string().optional(),
  }).strict(),
  pack_sha256: HexSha256,                     // SHA-256 of canonicalized manifest minus `signature` field
  signature: z.string(),                      // base64 Ed25519 over canonicalized manifest minus `signature`
  signed_by: z.string().min(1),
  created_at: z.string().datetime(),
  hardware_requirements: HardwareRequirements,
  dependencies: z.array(PackDependency).max(16).optional(),
  models: z.array(PackModel).min(1).max(32),
  post_install: PostInstall.optional(),
  uninstall_safety: UninstallSafety.optional(),
}).strict();

export type ModelPackManifest = z.infer<typeof ModelPackManifest>;
```

### 5.4.3 Canonical example

This is a real-shape example for a first-party retrieval pack:

```json
{
  "schema_version": "1.0.0",
  "pack_id": "gyanganj-indic-retrieval@1.0.0",
  "display_name": "GyanGanj Indic Retrieval",
  "description": "BGE-M3 (dense + sparse + multi-vector) and bge-reranker-v2-m3 for Indic-first hybrid retrieval. Matches the TES §3.3 workstation defaults for R1 and R3.",
  "publisher": {
    "name": "GyanGanj Release Engineering",
    "url": "https://releases.gyanganj.app",
    "gpg_key_id": "ABCDEF0123456789"
  },
  "pack_sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
  "signature": "MEUCIQDxyz...base64-ed25519...==",
  "signed_by": "release@gyanganj.app",
  "created_at": "2026-04-19T10:00:00Z",
  "hardware_requirements": {
    "min_ram_gb": 16,
    "min_vram_gb": 6,
    "min_disk_gb": 8,
    "tier_min": "B"
  },
  "dependencies": [],
  "models": [
    {
      "name": "bge-m3",
      "version": "1.0.0",
      "role": "embed",
      "runtime": "hf-transformers",
      "files": [
        { "path": "BAAI/bge-m3/model.safetensors",
          "sha256": "a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2",
          "size_bytes": 2271232128 },
        { "path": "BAAI/bge-m3/tokenizer.json",
          "sha256": "f1e2d3c4b5a6978685746352413029384756473829102938475647382910abcd",
          "size_bytes": 17081547 },
        { "path": "BAAI/bge-m3/config.json",
          "sha256": "c0ffee1234567890abcdef1234567890abcdef1234567890abcdef1234567890",
          "size_bytes": 1843 }
      ],
      "license": "MIT",
      "license_url": "https://huggingface.co/BAAI/bge-m3/blob/main/LICENSE",
      "vram_required_gb": 2.5,
      "ram_required_gb": 4,
      "source_url": "https://releases.gyanganj.app/model-packs/gyanganj-indic-retrieval/1.0.0/BAAI-bge-m3.tar.zst",
      "offline_capable": true,
      "benchmark_set": "IOGS-RET",
      "benchmark_threshold": { "recall_at_10": 0.85, "mrr_at_10": 0.70 }
    },
    {
      "name": "bge-reranker-v2-m3",
      "version": "1.0.0",
      "role": "rerank",
      "runtime": "hf-transformers",
      "files": [
        { "path": "BAAI/bge-reranker-v2-m3/model.safetensors",
          "sha256": "b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3",
          "size_bytes": 2240987136 },
        { "path": "BAAI/bge-reranker-v2-m3/tokenizer.json",
          "sha256": "a9b8c7d6e5f4a3b2c1d0e9f8a7b6c5d4e3f2a1b0c9d8e7f6a5b4c3d2e1f0a9b8",
          "size_bytes": 17081547 }
      ],
      "license": "Apache-2.0",
      "license_url": "https://huggingface.co/BAAI/bge-reranker-v2-m3/blob/main/LICENSE",
      "vram_required_gb": 2.5,
      "ram_required_gb": 4,
      "source_url": "https://releases.gyanganj.app/model-packs/gyanganj-indic-retrieval/1.0.0/BAAI-bge-reranker-v2-m3.tar.zst",
      "offline_capable": true,
      "benchmark_set": "IOGS-RET",
      "benchmark_threshold": { "ndcg_at_10_uplift_pct": 10 }
    }
  ],
  "post_install": {
    "set_defaults": { "embed": "bge-m3", "rerank": "bge-reranker-v2-m3" },
    "register_tokenizers": ["BAAI/bge-m3/tokenizer.json"],
    "benchmark_on_install": true
  },
  "uninstall_safety": {
    "allow_if_only_source_for_role": false,
    "warn_on_active_adapters": true
  }
}
```

### 5.4.4 Pack file layout

A `.gspack` is a `.tar.zst` with this internal layout:

```
{pack_id}/
├── MANIFEST.json            # as specified in §5.4.2; signed
├── MANIFEST.sig             # detached Ed25519 signature (same as manifest.signature; redundant for archive integrity)
├── LICENSE                  # aggregate license notice covering the pack
├── README.md                # human-readable description
└── files/                   # all files referenced by manifest.models[].files[].path, at those relative paths
    ├── BAAI/bge-m3/
    │   ├── model.safetensors
    │   └── …
    └── …
```

Archive `pack_sha256` is computed over the canonicalized manifest alone (per RFC 8785), not the full archive — so a re-tar does not invalidate signatures. File integrity is handled by the per-file `sha256` values.

### 5.4.5 Signing and publisher trust

- Signature algorithm: Ed25519 over the RFC 8785 canonicalization of the manifest minus the `signature` field.
- Publisher keys are registered in `settings.pack_publishers_allowlist` as `{name, gpg_key_id, ed25519_public_key}` tuples.
- The GyanGanj Release Engineering key ships bundled (Pattern A) in `resources/keys/release-engineering.ed25519.pub`.
- User-added publisher keys require a one-time confirmation dialog showing the key fingerprint.
- Key revocation: `settings.pack_publishers_revoked` list; any pack whose `signed_by` is revoked refuses to load at startup and the user is notified.

### 5.4.6 Manifest lifecycle invariants

- A manifest is **immutable after signing**. Edits produce a new `pack_id` (semver bump).
- A manifest is **complete**: every file the runtime will access after install is listed with a SHA-256.
- A manifest is **self-describing**: no model referenced in it requires an out-of-band network call to run (the `offline_capable: true` literal enforces this at schema level).
- A manifest is **versioned**: `schema_version` is semver; readers reject any schema version they don't understand rather than best-effort parsing.

---


## 5.5 Personal Data Bundle (.gsdata) format *(AMD-012)*

A `.gsdata` file (UTF-8 JSON, optional AES-256-GCM envelope) contains all personal subject records and derived profiles from P6a/P6b. It does not contain corpus data, annotations, or drafts.

### 5.5.1 Schema (`packages/contracts/gsdata.ts`)

```ts
export const GsDataBundle = z.object({
  schema_version: z.literal("1.0.0"),
  bundle_id: z.string().uuid(),
  exported_at: z.string().datetime(),
  app_version: z.string(),
  subject_count: z.number().int(),
  encrypted: z.literal(false),
  subjects: z.array(z.object({
    id: z.string().uuid(), name: z.string(), dob: z.string(),
    tob: z.string().optional(), tz: z.string().optional(),
    birthplace: z.string().optional(), lat: z.number().optional(), lon: z.number().optional(),
    gender: z.string().optional(), created_at: z.number().int(),
    numerology_profiles: z.array(z.unknown()),
    lo_shu_grids: z.array(z.unknown()),
    life_paths: z.array(z.unknown()),
    kua_profiles: z.array(z.unknown()),
    jyotish_charts: z.array(z.unknown()),   // includes AMD-010 constants
    dashas: z.array(z.unknown()),
    vargas: z.array(z.unknown()),
    yogas: z.array(z.unknown()),
  })),
}).strict();
// Encrypted variant: same top-level fields + kdf/nonce/ciphertext/tag instead of subjects
```

### 5.5.2 Export flow

Settings > Personal Data > Export → choose encrypted (default) or plain → `personal_data_export_gsdata` → Save dialog → audit-logged (`bundle_id`, `encrypted`, `subject_count`).

### 5.5.3 Import flow & merge policy

Settings > Personal Data > Import → select `.gsdata` → schema validate → if encrypted, passphrase decrypt → merge per user choice:
- `skip-existing` (default): same `id` → skip.
- `overwrite`: same `id` → replace.
- `rename-conflicts`: same `id` → new UUID + `(imported)` suffix.

Import audit-logged: `{imported_count, skipped_count, bundle_id}`.

### 5.5.4 New API endpoints

```
POST /v2/personal-data/export  →  personal_data_export_gsdata  →  { file_path, bundle_id, subject_count }
POST /v2/personal-data/import  →  personal_data_import_gsdata  →  { imported, skipped, errors[] }
MCP: personal_data_export_gsdata, personal_data_import_gsdata
```

**New error code:** `GSDATA_SCHEMA_MISMATCH` — 422 — .gsdata schema_version not supported; upgrade required.

---

# PART 5 — DATA MODEL (COMPLETE DDL)

## 5.1 Control-plane DB (SQLite + Drizzle)

*(This section continues directly from Part 4)*

---

# PART 6 — API / IPC / MCP CONTRACTS

## 6.1 Catalog conventions

- IPC channel names are **dotted lower-case** (`rag.query`, `files.import`).
- HTTP routes use `/v2/{service}/{action}` (kebab-case).
- MCP tools are `{service}_{verb}` (snake_case).
- All three expose the **same Zod schemas** via `packages/contracts/`.

## 6.2 Endpoint catalog (every P0 endpoint)

Abbreviated table; full schemas live in `packages/contracts/*.ts`.

| IPC | HTTP | MCP tool | Input | Output | Stream? |
|---|---|---|---|---|---|
| `app.version` | `GET /v2/app/version` | `app_get_version` | — | `AppVersion` | no |
| `app.metrics` | `GET /v2/app/metrics` | `app_get_metrics` | — | `AppMetrics` | no |
| `governor.telemetry` | `GET /v2/governor/telemetry` | `governor_telemetry` | — | `GovernorTelemetry` | SSE |
| `governor.policy` | `GET /v2/governor/policy` | `governor_policy` | — | `GovernorPolicy` | no |
| `governor.override` | `POST /v2/governor/override` | `governor_override` | `{level, expires_in_min}` | `{ok}` | no |
| `folders.tree` | `GET /v2/folders/tree` | `folders_tree` | `{root_id?}` | `FolderTree` | no |
| `folders.create` | `POST /v2/folders` | `folders_create` | `CreateFolder` | `Folder` | no |
| `folders.rename` | `PATCH /v2/folders/:id` | `folders_rename` | `{id,new_name}` | `Folder` | no |
| `folders.move` | `POST /v2/folders/move` | `folders_move` | `MoveFolder` | `Folder` | no |
| `folders.delete` | `DELETE /v2/folders/:id` | `folders_delete` | `DeleteFolder` | `{ok}` | no |
| `uploads.create` | `POST /v2/uploads/sessions` | `uploads_create_session` | `{filename,size_bytes,mime,target_folder_id,expected_sha256?}` | `{session_id,chunk_size,chunk_count,resume_token}` | no |
| `uploads.chunk` | `PUT /v2/uploads/sessions/:id/chunks/:idx` | `uploads_chunk_put` | `{bytes, resume_token}` | `{status,received_chunks,bytes_received}` | no |
| `uploads.complete` | `POST /v2/uploads/sessions/:id/complete` | `uploads_complete` | `{}` | `{document_id,sha256}` | no |
| `uploads.pause` | `POST /v2/uploads/sessions/:id/pause` | `uploads_pause` | `{}` | `{ok}` | no |
| `uploads.resume` | `POST /v2/uploads/sessions/:id/resume` | `uploads_resume` | `{}` | `{ok}` | no |
| `uploads.cancel` | `DELETE /v2/uploads/sessions/:id` | `uploads_cancel` | `{}` | `{ok}` | no |
| `import.create` | `POST /v2/import/runs` | `import_create_run` | `ImportRunInput` | `{run_id}` | no |
| `import.preview` | `POST /v2/import/runs/:id/preview` | `import_preview` | `{}` | `ImportPreview` | no |
| `import.start` | `POST /v2/import/runs/:id/start` | `import_start` | `{}` | `{job_id}` | no |
| `import.pack.install` | `POST /v2/import/packs` | `import_pack_install` | `{pack_path}` | `{pack_id,status}` | no |
| `docs.list` | `GET /v2/documents` | `docs_list` | `{folder_id?, lang?, qa_ready?}` | `Document[]` | no |
| `docs.get` | `GET /v2/documents/:id` | `docs_get` | — | `Document` | no |
| `doc.ingest` | `POST /v2/documents/:id/ingest` | `doc_ingest` | `{opts?}` | `{job_id}` | no |
| `doc.reanalyze` | `POST /v2/documents/:id/reanalyze` | `doc_reanalyze` | `{reason}` | `{job_id}` | no |
| `doc.status` | `GET /v2/documents/:id/status` | `doc_status` | — | `{status, stage, progress}` | no |
| `ocr.image` | `POST /v2/ocr/image` | `ocr_image` | `{path_or_b64, hint_lang?}` | `OcrOutput` | no |
| `ocr.pdf` | `POST /v2/ocr/pdf` | `ocr_pdf` | `{doc_id, pages?}` | `{job_id}` | no |
| `lang.detect` | `POST /v2/lang/detect` | `lang_detect` | `LangDetectInput` | `LangDetectOutput` | no |
| `sanskrit.transliterate` | `POST /v2/sanskrit/transliterate` | `sanskrit_transliterate` | `Transliterate` | `{text}` | no |
| `sanskrit.sandhi` | `POST /v2/sanskrit/sandhi` | `sanskrit_sandhi_split` | `SandhiSplit` | `SandhiSplitOut` | no |
| `sanskrit.samasa` | `POST /v2/sanskrit/samasa` | `sanskrit_samasa` | `{compound}` | `SamasaAnalysis[]` | no |
| `sanskrit.lemmatize` | `POST /v2/sanskrit/lemmatize` | `sanskrit_lemmatize` | `{text}` | `LemmaList` | no |
| `sanskrit.gloss` | `POST /v2/sanskrit/gloss` | `sanskrit_gloss` | `{text}` | `GlossList` | no |
| `translate` | `POST /v2/translate` | `translate` | `{text,src,tgt,mode}` | `{text, notes?}` | no |
| `embed.text` | `POST /v2/embed/text` | `embed_text` | `EmbedInput` | `EmbedOutput` | no |
| `embed.doc` | `POST /v2/embed/doc` | `embed_doc` | `{doc_id}` | `{job_id}` | no |
| `search.hybrid` | `POST /v2/search/hybrid` | `search_hybrid` | `RetrievalQuery` | `RetrievalResult` | no |
| `search.explain` | `POST /v2/search/explain` | `search_explain` | `{query}` | `SearchTrace` | no |
| `rerank` | `POST /v2/rerank` | `rerank` | `RerankInput` | `RerankOutput` | no |
| `coref.find` | `POST /v2/coref/find` | `coref_find` | `CoRefRequest` | `CoRefEdge[]` | no |
| `coref.validate` | `POST /v2/coref/:id/validate` | `coref_validate` | `{}` | `{ok}` | no |
| `topics.list` | `GET /v2/topics` | `topic_index_list` | `{q?,lang?,tradition?}` | `TopicCard[]` | no |
| `topics.get` | `GET /v2/topics/:id` | `topic_get` | — | `TopicCard` | no |
| `topics.regenerate` | `POST /v2/topics/:id/regenerate` | `topic_regenerate` | `{reason}` | `{job_id}` | no |
| `topics.evidence` | `GET /v2/topics/:id/evidence` | `topic_evidence_bundle` | — | `EvidenceBundle` | no |
| `compare` | `POST /v2/compare` | `compare_traditions` | `{topic_id}` | `CompareView` | no |
| `rag.query` | `POST /v2/rag/query` | `rag_query` | `RagQuery` | `RagAnswer` | SSE |
| `rag.explain` | `POST /v2/rag/explain` | `rag_explain` | `{query}` | `RagTrace` | no |
| `llm.list` | `GET /v2/llm/models` | `llm_list` | — | `LlmModel[]` | no |
| `llm.pull` | `POST /v2/llm/pull` | `llm_pull` | `{name}` | `{job_id}` | no |
| `llm.chat` | `POST /v2/llm/chat` | `llm_chat` | `LlmChatInput` | tokens | SSE |
| `models.install` | `POST /v2/models/install` | `models_install` | `{pack_path}` | `{model_id}` | no |
| `model_pack.install` | `POST /v2/model-packs/install` | `model_pack_install` | `{path_or_url, confirm_hw_warning?}` | `{pack_id, benchmark_job_id?}` | no |
| `model_pack.verify` | `POST /v2/model-packs/verify` | `model_pack_verify` | `{path_or_url}` | `{ok, manifest, warnings[]}` | no |
| `model_pack.list` | `GET /v2/model-packs` | `model_pack_list` | `{}` | `ModelPackManifest[]` | no |
| `model_pack.uninstall` | `DELETE /v2/model-packs/:pack_id` | `model_pack_uninstall` | `{pack_id, keep_files?}` | `{ok, reclaimed_bytes}` | no |
| `models.benchmark` | `POST /v2/models/:id/benchmark` | `models_benchmark` | `{}` | `{job_id}` | no |
| `adapter.promote` | `POST /v2/adapters/:id/promote` | `adapter_promote` | `{}` | `{ok}` | no |
| `train.run` | `POST /v2/train/runs` | `training_run` | `TrainingRecipe` | `{run_id,job_id}` | no |
| `eval.run` | `POST /v2/eval/runs` | `evaluation_run` | `{target_kind,target_id,gold_set}` | `{job_id}` | no |
| `numerology.compute` | `POST /v2/numerology` | `numerology_compute` | `{subject_id,system}` | `NumerologyProfile` | no |
| `lo_shu.compute` | `POST /v2/lo-shu` | `lo_shu_compute` | `{subject_id}` | `LoShuGrid` | no |
| `life_path.compute` | `POST /v2/life-path` | `life_path_compute` | `{subject_id,strategy}` | `LifePath` | no |
| `kua.compute` | `POST /v2/kua` | `kua_compute` | `{dob,gender}` | `KuaProfile` | no |
| `jyotish.chart` | `POST /v2/jyotish/chart` | `jyotish_chart` | `{dob,tob,tz,lat,lon,opts?}` | `JyotishChart` | no |
| `jyotish.dasha` | `POST /v2/jyotish/:id/dasha` | `jyotish_dasha` | `{levels}` | `Dasha[]` | no |
| `jyotish.varga` | `POST /v2/jyotish/:id/varga` | `jyotish_varga` | `{divisor}` | `Varga` | no |
| `jyotish.yogas` | `GET /v2/jyotish/:id/yogas` | `jyotish_yogas` | — | `Yoga[]` | no |
| `reader.page` | `GET /v2/reader/:id/page/:n` | `reader_page` | — | `PageData` | no |
| `annotations.list` | `GET /v2/annotations` | `annotation_list` | `{doc_id}` | `Annotation[]` | no |
| `annotations.add` | `POST /v2/annotations` | `annotation_add` | `Annotation` | `Annotation` | no |
| `notes.search` | `GET /v2/notes/search` | `note_search` | `{q}` | `Note[]` | no |
| `drafts.*` | `* /v2/drafts/…` | `draft_*` | — | — | — |
| `export` | `POST /v2/export` | `export` | `{target,format,opts}` | `{file_path}` | no |
| `jobs.enqueue` | `POST /v2/jobs` | `job_enqueue` | `{type, input, priority?}` | `{job_id}` | no |
| `jobs.status` | `GET /v2/jobs/:id` | `job_status` | — | `Job` | no |
| `jobs.cancel` | `POST /v2/jobs/:id/cancel` | `job_cancel` | `{}` | `{ok}` | no |
| `jobs.list` | `GET /v2/jobs` | `job_list` | `{status?}` | `Job[]` | no |
| `recovery.backup.create` | `POST /v2/recovery/backups` | `recovery_backup_create` | `{passphrase?}` | `{backup_id,path}` | no |
| `recovery.restore.apply` | `POST /v2/recovery/backups/:id/apply` | `recovery_restore_apply` | `{passphrase}` | `{ok}` | no |
| `recovery.scan` | `POST /v2/recovery/scan` | `recovery_scan` | `{scope}` | `{job_id}` | no |
| `settings.get` | `GET /v2/settings/:key` | `settings_get` | — | `{value}` | no |
| `settings.set` | `PUT /v2/settings/:key` | `settings_set` | `{value}` | `{ok}` | no |

LAN companion endpoints () live under `/v2/lan/*` with a separate, scoped session token and are read-only.

## 6.3 Error code registry (immutable once merged)

Every error code is prefixed by module category. This list is exhaustive; new codes require an Amendment.

| Code | HTTP status | Category | Message template |
|---|---|---|---|
| `ERR_CONTRACT_INPUT` | 400 | general | Input failed contract validation |
| `ERR_CONTRACT_OUTPUT` | 500 | general | Internal output failed contract validation |
| `ERR_AUTH` | 401 | general | Not authorized |
| `ERR_FORBIDDEN` | 403 | general | Operation forbidden |
| `ERR_NOT_FOUND` | 404 | general | Resource not found |
| `ERR_CONFLICT` | 409 | general | Resource conflict |
| `ERR_RATE_LIMIT` | 429 | general | Rate limit exceeded |
| `GOV_PRESSURE_BLOCK` | 503 | governor | Blocked by resource pressure |
| `UPLOAD_SESSION_NOT_FOUND` | 404 | upload | Upload session not found |
| `UPLOAD_SESSION_EXPIRED` | 410 | upload | Upload session expired |
| `UPLOAD_CHUNK_OUT_OF_RANGE` | 400 | upload | Chunk index out of range |
| `UPLOAD_CHUNK_CONFLICT` | 409 | upload | Chunk already committed |
| `UPLOAD_RESUME_MISMATCH` | 409 | upload | Resume token mismatch |
| `UPLOAD_CHECKSUM_MISMATCH` | 422 | upload | Final checksum does not match declared |
| `UPLOAD_INVALID_SIZE` | 400 | upload | File size invalid (too small, too large) |
| `UPLOAD_DISK_FULL` | 507 | upload | Insufficient disk space |
| `UPLOAD_TARGET_FOLDER_NOT_FOUND` | 404 | upload | Target folder missing |
| `FOLDER_NAME_DUPLICATE` | 409 | folder | Folder name already exists in parent |
| `FOLDER_CYCLE` | 422 | folder | Move would create a cycle |
| `FOLDER_DEPTH_EXCEEDED` | 422 | folder | Max nesting depth exceeded |
| `FOLDER_NOT_EMPTY` | 409 | folder | Folder not empty |
| `DOC_INGEST_FAILED` | 500 | ingest | Ingest pipeline failed at stage |
| `OCR_ENGINE_UNAVAILABLE` | 503 | ocr | OCR engine not loaded |
| `OCR_LOW_CONFIDENCE` | 200* | ocr | Non-blocking; surfaces quality warning |
| `LANG_DETECTION_LOW_CONFIDENCE` | 200* | lang | Non-blocking; surfaces quality warning |
| `TRANSLATE_UNSUPPORTED_PAIR` | 422 | translate | Source/target pair not supported |
| `EMBED_BATCH_TOO_LARGE` | 413 | embed | Batch exceeds max |
| `RETRIEVE_INDEX_COLD` | 503 | retrieve | Index not yet warm |
| `RERANK_UNAVAILABLE` | 503 | rerank | Reranker disabled by governor |
| `COREF_LOW_CONFIDENCE` | 200* | coref | Candidate below threshold |
| `TOPIC_PUBLISH_BLOCKED` | 422 | topic | Publishability rules not met |
| `TOPIC_CITATION_MISMATCH` | 422 | topic | Citation not in retrieved set |
| `LLM_NOT_INSTALLED` | 503 | llm | Required model not installed |
| `LLM_OOM` | 507 | llm | LLM out of memory; try a smaller model |
| `LLM_TOOL_DENIED` | 403 | llm | Tool call not in allowlist |
| `MODEL_CHECKSUM_FAIL` | 422 | model | Model pack checksum mismatch |
| `ADAPTER_EVAL_FAIL` | 422 | adapter | Adapter fails benchmark gates |
| `TRAIN_HARDWARE_INSUFFICIENT` | 422 | train | Training lab requires higher tier |
| `TRAIN_DATASET_UNAPPROVED` | 403 | train | Dataset lacks Director approval |
| `MCP_SCHEMA_INVALID` | 400 | mcp | Tool schema violation |
| `MCP_TOOL_UNKNOWN` | 404 | mcp | Unknown MCP tool |
| `RECOVERY_BACKUP_TAMPERED` | 422 | recovery | Backup HMAC verification failed |
| `AUDIT_LOG_TAMPERED` | 500 | audit | Audit log chain invalid |
| `MODEL_PACK_SIGNATURE_INVALID` | 422 | model | Model Pack signature does not verify against trusted publisher list |
| `MODEL_PACK_MANIFEST_INVALID` | 422 | model | Model Pack Manifest fails schema validation |
| `MODEL_LICENSE_UNACCEPTABLE` | 422 | model | Model license not in acceptable registry or requires user obligation |
| `MODEL_REMOVE_BLOCKED_ROLE_REQUIRED` | 409 | model | Cannot remove: only installed source for a required role |
| `MODEL_REMOVE_BLOCKED_ADAPTER_ACTIVE` | 409 | model | Cannot remove: an active adapter declares this model as its base |
| `ERR_LLM_TIMEOUT` | 408 | llm | LLM request cancelled after tier timeout (Tier A: 180 s, Tier B/C: 60 s) *[AMD-005]* |
| `BACKUP_NO_PASSPHRASE_RECOVERY` | 422 | recovery | Backup cannot be restored without the original passphrase; no recovery path available *[AMD-006]* |
| `PERSONAL_DATA_EXPORT_ERROR` | 500 | personal-data | Personal data export failed (check available disk space) *[AMD-006]* |
| `CRASH_LOG_CORRUPT` | 500 | startup | Startup crash-counter file unreadable; treated as zero *[AMD-004/AMD-006]* |
| `SAFE_MODE_ACTIVE` | 503 | startup | App is running in Safe Mode; feature unavailable *[AMD-004/AMD-006]* |
| `PYTHON_RUNTIME_CORRUPT` | 500 | startup | Bundled Python runtime failed integrity check; Safe Mode activated *[AMD-007]* |
| `LEMMATIZE_TIMEOUT` | 408 | sanskrit | Sanskrit lemmatizer exceeded 2 s; fallback to raw text used *[AMD-008]* |
| `GSDATA_SCHEMA_MISMATCH` | 422 | personal-data | .gsdata schema_version not supported by this app version *[AMD-012]* |
| `SIDECAR_ACTION_BLOCKED_GOVERNOR` | 503 | sidecar | Restart blocked; Governor is orange/red *[AMD-013]* |
| `SIDECAR_NOT_FOUND` | 404 | sidecar | Unknown sidecar_id *[AMD-013]* |
| `BACKUP_SCHEDULE_CONFLICT` | 409 | backup | Backup already in progress *[AMD-014]* |
| `DATA_DIR_INSUFFICIENT_SPACE` | 507 | storage | Destination has insufficient space *[AMD-014]* |
| `DATA_DIR_MIGRATION_FAILED` | 500 | storage | Migration failed; original intact *[AMD-014]* |
| `CORPUS_REGISTRY_STALE` | 200* | discovery | Corpus registry > 90 days old; sources may have changed *[AMD-014]* |
| `SHORTCUT_CONFLICT` | 409 | ui | Shortcut key combination already in use *[AMD-014]* |
| `THEME_NOT_FOUND` | 404 | ui | Theme ID not recognised *[AMD-014]* |
| `INDEX_REBUILD_IN_PROGRESS` | 409 | ai | Index rebuild already running *[AMD-014]* |
| `GSDATA_TAMPERED` | 422 | personal-data | HMAC verification failed; bundle modified in transit *[AMD-013]* |
| `GSDATA_DECRYPT_FAILED` | 422 | personal-data | Passphrase incorrect or bundle corrupted *[AMD-013]* |
| `STACK_DRIFT` | 500 | build | Unlisted dependency detected |

`*` — "200 with warning" is a Zod output field `warnings[]` carrying these codes; the HTTP/IPC response is still success.

# PART 7 — TESTING STANDARDS (HARDCORE)

## 7.1 The seven-layer pyramid

Every module is tested through the full pyramid. Layer depth matches risk.

| Layer | Purpose | Tooling | Coverage | Skip semantics |
|---|---|---|---|---|
| **L1 Unit** | Pure functions, contracts | Vitest 3 / pytest | 90 %+ on critical | NEVER |
| **L2 Integration** | Service + DB round-trips; sidecar spawns | Vitest + test containers | 85 %+ | NEVER |
| **L3 Component** | React components, a11y, visual | Storybook 9 + Vitest addon + axe | visual stories for every state | NEVER |
| **L4 E2E** | Full flows via Playwright-Electron | Playwright `_electron` | every flagship flow | NEVER |
| **L5 Performance** | Budgets from Part 4 per module | clinic.js, autocannon, custom micro-benches | every P0 module | NEVER |
| **L6 Security** | SAST, SCA, Electronegativity, prompt-injection, fuzz | Semgrep, Snyk, Socket, promptfoo | every module | NEVER |
| **L7 Chaos** | Crash injection, governor pressure, restart loops | custom harness | every P0 module | NEVER |

Additional two cross-cutting tracks:
- **A11y** — axe-core on every render surface; zero violations on launch screens.
- **AI-eval** — promptfoo + golden datasets per module producing AI output.

## 7.2 Mandatory golden datasets

| ID | Used by | Size | Pass threshold |
|---|---|---|---|
| **IOGS** (Indic OCR Gold Set) | D2 | 300 pages × 10 scripts | CER ≤ 8 % Devanagari, ≤ 10 % Tamil/Telugu/Bengali, ≤ 12 % others |
| **LIDGS** (Lang ID Gold Set) | D3 | 200 docs | acc ≥ 0.95 primary, ≥ 0.85 mixed |
| **SGS-Sanskrit** (Sanskrit Gold Set) | D4 | 200 verses | sandhi top-1 ≥ 85 %; transliteration round-trip equality |
| **FLORES-INDIC** | D5 | bundled FLORES subset | chrF ≥ per-pair (Part 4 §D5) |
| **SegGold** (Canonical Segments Gold) | D6 | 30 docs, hand-boundaries | verse-boundary F1 ≥ 0.90 |
| **IOGS-RET** (Retrieval Gold) | R1/R2/R3 | 500 query/pos/neg triplets | recall@10 ≥ 0.85; MRR@10 ≥ 0.70; hybrid recall@20 ≥ 0.90 |
| **XCG** (Cross-Canon Gold) | R4 | 500 cross-text relations | precision@conf≥0.8 ≥ 0.85; recall ≥ 0.75 |
| **TOGS** (Topic Ontology Gold) | R5 | 1000 topic mentions | precision ≥ 0.85; recall ≥ 0.75 |
| **DQE** (Doctrinal Quality Eval) | R6 | 30 expert topic cards | summary fidelity ≥ 0.85; citation 100 %; contradiction recall ≥ 0.75 |
| **SSGS** (Sacred Scholar Gold Set) | A2 | 30–50 expert Q&A | faithfulness ≥ 0.85; citation 100 %; hallucination ≤ 2 % |
| **Cheiro Fixtures** | P6a (Chaldean) | 50 DOB+name | byte-for-byte |
| **Lo Shu Fixtures** | P6a | 50 DOB | byte-for-byte |
| **Millman Fixtures** | P6a | 45 paths × 3 DOBs | byte-for-byte |
| **Kua Fixtures** | P6a | 30 DOB boundary cases | byte-for-byte |
| **JHora Fixtures** | P6b | 20 charts × full vargas/dashas/yogas | byte-for-byte vs JHora output |

**Rule of golden datasets:** editing a golden dataset to make a test pass is fraud (Rule 14). Golden datasets are only modified via Amendment with Director sign-off.

## 7.3 Coverage floors

| Surface | Line | Branch |
|---|---|---|
| Core services | 90 % | 85 % |
| Main process + IPC + preload | 95 % | 90 % |
| Critical paths (ingest, retrieval, RAG, governor, P6a/b, security) | 95 % | 90 % |
| Deterministic engines (P6a, P6b, F6 HMAC, F3 migrations) | 98 % | 95 % |
| Renderer components | 85 % | 80 % |
| Whole repo | 85 % | 80 % |

CI enforcement: PRs that reduce coverage below floor on any surface fail build.

## 7.4 Performance budgets — three hardware tiers *(AMD-005)*

Tier definitions: **Tier A** = 16 GB RAM, CPU-only; **Tier B** = 32 GB, Apple Silicon Pro/Max or 8–12 GB dGPU; **Tier C** = 64 GB+, 16+ GB VRAM (M4 Max / RTX 4090). Tier C numbers are the certified launch tier. Tier B/A numbers are tracked via the nightly hardware bench and are P1 defects (not P0) when violated.

| Module | Scenario | Tier C p95 | Tier B p95 | Tier A p95 |
|---|---|---|---|---|
| F1 | Cold start | ≤ 3 s | ≤ 5 s | ≤ 9 s |
| F2 | IPC call overhead | ≤ 0.5 ms | ≤ 0.5 ms | ≤ 0.5 ms |
| F3 | Folder-tree fetch (1000 folders) | ≤ 80 ms | ≤ 120 ms | ≤ 200 ms |
| F4 | Vector search @100k chunks | ≤ 150 ms | ≤ 300 ms | ≤ 800 ms |
| F5 | Governor tick overhead | ≤ 0.5 % CPU | ≤ 0.5 % CPU | ≤ 0.5 % CPU |
| L2 | Upload throughput (NVMe) | ≥ 150 MB/s | ≥ 120 MB/s | ≥ 80 MB/s |
| D2 | OCR single page — GPU engine | ≤ 3 s | ≤ 5 s | — (GPU engine N/A) |
| D2 | OCR single page — CPU (Tesseract) | ≤ 15 s | ≤ 12 s | ≤ 20 s |
| D2 | OCR book 100 pages — overnight batch | ≤ 8 min | ≤ 15 min | ≤ 60 min |
| D5 | Translation per sentence — GPU | ≤ 500 ms | ≤ 800 ms | — (GPU N/A) |
| D5 | Translation per sentence — CPU (IndicTrans2-200M) | ≤ 3 s | ≤ 2 s | ≤ 5 s |
| R1 | Embed 1000 sentences — GPU | ≤ 20 s | ≤ 40 s | — (GPU N/A) |
| R1 | Embed 1000 sentences — CPU (nomic-Ollama) | ≤ 90 s | ≤ 60 s | ≤ 150 s |
| R2 | Hybrid search @10M segments | ≤ 400 ms | ≤ 700 ms | ≤ 1500 ms |
| R3 | Rerank 50 candidates — GPU | ≤ 300 ms | ≤ 500 ms | disabled (graceful) |
| R6 | Topic summary generation | ≤ 60 s | ≤ 120 s | ≤ 300 s (overnight) |
| A1 | LLM first-token (Qwen3-7B Q4) | ≤ 800 ms | ≤ 1200 ms | ≤ 5000 ms |
| A1 | LLM throughput (Qwen3-7B Q4) | ≥ 40 tok/s | ≥ 15 tok/s | ≥ 3 tok/s |
| A2 | RAG end-to-end | ≤ 8 s | ≤ 20 s | ≤ 90 s |
| P6a | Any numerology profile | ≤ 50 ms | ≤ 50 ms | ≤ 50 ms |
| P6b | Jyotish chart + vargas + yogas | ≤ 500 ms | ≤ 500 ms | ≤ 1000 ms |

Failure to meet a Tier C budget in CI = red gate. Tier B/A failures = P1 ticket filed within 24 h. Budgets are tightened only; never loosened without Amendment.

## 7.4a Tier A UX patience policies *(AMD-005)*

Operations that exceed **30 seconds on Tier A** must show: a progress bar with ETA (updated every 10 s), a "Run overnight" scheduling option, a "Pause" button, and a "Low-priority mode" toggle (≤ 30 % CPU). These are enforced by the P4 Job Monitor; any module that schedules a long job without these controls fails the P4 integration test.

**AI response latency on Tier A:**
- Streaming output begins on first token (no buffered wait).
- "Thinking…" with elapsed-seconds counter appears after 3 s.
- After 60 s with no tokens: "AI is taking longer than usual — you can cancel."
- After 180 s: automatic cancellation with `ERR_LLM_TIMEOUT`; user offered "Try a faster model" suggestion.

**New error code:** `ERR_LLM_TIMEOUT` — LLM request cancelled after configurable timeout (default 180 s on Tier A, 60 s on Tier B/C).

**CI addition (Part 7 §7.8):** Tier A nightly hardware runner (16 GB RAM, Intel Core i7, no dGPU, NVMe). Runs Tier A column benchmarks nightly. Results posted as GitHub check annotations.

**G6 gate addition:** "Tier A certification: 100-page Devanagari PDF ingest (OCR via Tesseract CPU) completes within Tier A OCR budget on reference Tier A machine; LLM first-token within Tier A budget."



CI runs the following greps and fails the build on any match in non-test-utility code:

```
grep -rn "\.skip\(" src/ test/ tests/
grep -rn "\.only\(" src/ test/ tests/
grep -rn "xdescribe\|xit\|xtest" src/ test/ tests/
grep -rn "pytest.skip\|@pytest.mark.xfail\|@pytest.mark.skip" src/ test/ tests/
grep -rn "TODO\|FIXME\|XXX\|HACK" src/ test/ tests/ | grep -v "#[0-9]"
```

Allowed form: `// TODO(#1234): ...` — an integer ticket id is mandatory. Ticket-less TODOs fail.

## 7.6 Mutation testing (critical paths only)

Stryker Mutator runs on:
- F3 (DB layer)
- F5 (governor)
- F6 (HMAC chain, redaction)
- F7 (job state machine)
- L2 (upload state machine + integrity)
- R6 (publishability rules)
- A2 (citation post-processor)
- P6a (numerology engines)
- P6b (Jyotish computations)

Mutation score threshold: **≥ 80 %** on the above modules. Below threshold = red gate.

## 7.7 Chaos tests

Every P0 module must pass the following chaos scenarios:

1. Kill the utility process mid-run → restart → job resumes from checkpoint or cleanly fails.
2. Corrupt a random shard byte → startup integrity scan detects it.
3. Simulate VRAM exhaustion → governor downshifts cleanly; user sees a readable notice.
4. Simulate disk-full mid-ingest → ingest pauses, user notified, resumes on space freed.
5. Simulate Ollama crash → model reload recovers; user-visible pause indicator.
6. Rapid user navigation during heavy ingest → UI stays ≥ 30 fps (no frame > 50 ms).
7. 24-hour soak with continuous ingest + query: no memory leak (RSS growth ≤ 10 % per hour, decreasing to zero after warm-up).
8. Network loss mid-model-download → resumable; no partial model file left loadable.

## 7.8 CI matrix

Matrix runs per PR (short) and nightly (full):

| OS | Node | GPU |
|---|---|---|
| ubuntu-22.04 | 20 LTS | CPU only |
| macos-14 (arm64) | 20 LTS | Metal |
| macos-14 (x64) | 20 LTS | CPU only |
| windows-2022 | 20 LTS | CUDA emulated via test harness |

Additional **nightly hardware bench** runs on self-hosted runners with real RTX 4090 / real M4 Max for perf + AI-eval. Gold-set runs only on the hardware bench.

## 7.9 Release certification thresholds (composite)

A release candidate ships only when **all** of the following are true:

- Backend coverage ≥ 90 %, frontend ≥ 85 %, critical paths ≥ 95 %.
- Mutation score ≥ 80 % on listed critical paths.
- All golden datasets at or above threshold.
- Zero critical/high security findings unsuppressed.
- Zero critical/high a11y findings on launch screens.
- All performance budgets green.
- 24-hour soak passes.
- All chaos scenarios pass.
- All P0 modules `INTEGRATED` in `STATE.md`.
- All launch gates (Part 11) signed.

Anything short of this is **not** a release candidate; it's a WIP build.

---

# PART 8 — AGILE / SCRUM OPERATING MODEL

## 8.1 Operating principles

This plan follows the current Scrum Guide (November 2020 edition) with three project-specific additions required by the MEP:

1. **A module is not "done" on developer commit.** It is done when its Gate passes on main **and** its Receipt is signed. (MEP Rule 2.)
2. **Every doctrinally-sensitive module requires Director sign-off in the reviewer set.** (Invariant I8 and Rule 8.)
3. **Every performance-sensitive module requires Performance-Lead sign-off in the reviewer set.** (Invariant I2.)

The team is **one** Scrum Team owning the full product. Additional roles are reviewer gates, not parallel teams.

## 8.2 Team & roles

### 8.2.1 Scrum Team (full-time, owns delivery)
- **Product Owner (PO)** — backlog priority, scope acceptance, release go/no-go.
- **Scrum Master (SM)** — ceremonies, impediments, MEP stewardship, LEDGER oversight.
- **Developers:**
  - Desktop Platform Lead (Electron + packaging)
  - Backend / Data Lead (SQLite, LanceDB, Drizzle, sidecars)
  - Search / Retrieval Engineer (R1–R5)
  - AI / Model Engineer (A1–A4 + sidecars)
  - Frontend UX Engineer (Renderer + a11y)
  - QA / Release Engineer (CI, gates, E3)
  - Security Lead (may be part-time)

### 8.2.2 Advisory / review-gate roles (not full-time)
- **Director of AI Modelling & Sacred Text Analyst** — mandatory reviewer on any module that generates, publishes, or filters doctrinal content (D2/D3/D4/D5/D6/R4/R5/R6/R7/A2/A3/A4/P6a/P6b/E4 + imports into L4). Approves golden datasets, topic ontology changes, and training-dataset acceptance.
- **Performance Lead** — reviewer on F5 and every perf-budgeted module.
- **Legal / License reviewer** — signs license-gated modules (P6b SE Pro, D2 Surya, D5 NLLB, A4 dataset licensing).

### 8.2.3 Reviewer set per category (enforced by CODEOWNERS)

| Category | Required PR reviewers (count/names) |
|---|---|
| **F** (Foundations) | Tech Lead + Security Lead + 1 of (Backend/Frontend/Performance) Lead |
| **L** (Library/Import) | Tech Lead + Backend Lead + QA Lead |
| **D** (Document processing) | Tech Lead + AI/Model Engineer + **Director of AI Modelling** |
| **R** (Retrieval/Topic) | Tech Lead + Search/Retrieval Engineer + **Director of AI Modelling** |
| **A** (AI/Reasoning) | Tech Lead + AI/Model Engineer + **Director of AI Modelling** + Security Lead |
| **P** (Presentation) | Tech Lead + Frontend Lead + QA Lead (+ Director for P6a/b content) |
| **E** (Extensions) | Tech Lead + appropriate domain lead + Security Lead |
| **Docs/Amendments** | Amendment Quorum (§0.6) |

CODEOWNERS is committed and enforced; CI blocks merge without the correct approvals.

## 8.3 Artifacts

### 8.3.1 Product Goal (frozen for TES-R1)

> **Ship a launch-ready, offline-first, Indic-grade sacred-text intelligence platform on Electron desktop, with workstation-tier local AI, reproducible training, and a Global Topic Index, that scholars can trust to handle large multilingual classical corpora without network dependence or privacy compromise.**

### 8.3.2 Sprint Goal pattern

Each sprint has one Sprint Goal expressed as an outcome, e.g.:

- Sprint 4: *"Users can import a 2 GB scanned Sanskrit PDF, watch language detection complete, and see the document appear in a user-created folder with a language badge."*
- Sprint 9: *"Users can ask a grounded question across 1,000 ingested segments and see citation-verified answers with source passages reachable in one click."*

### 8.3.3 Definition of Ready (hardcoded; see Part 4 per module)

A backlog item is **Ready** only when **all** are true:
- User value stated (one-line outcome).
- Acceptance criteria written (BDD style).
- Upstream modules `GATE-GREEN` (not merely "promised").
- Zod contracts drafted in `packages/contracts/`.
- UI states enumerated if a UI is involved.
- Performance budget named (picked from Part 7 §7.4 or newly agreed).
- A11y requirements named if a UI is involved.
- Security notes named.
- Doctrinal sensitivity flagged (yes/no); if yes, Director reviewer added to the ticket.
- Golden dataset identified or authored.
- DoR checkboxes in the module spec are ticked, with evidence links.

### 8.3.4 Definition of Done (hardcoded)

A backlog item is **Done** only when **all** are true:
- Code merged through the 8-step cycle (§0.3).
- CI Gate `GREEN` (Part 4 per module).
- Coverage floors met (Part 7 §7.3).
- All tests pass in the 7-layer pyramid; zero skips.
- Golden dataset thresholds met where applicable.
- Performance budget met in CI bench.
- Security checks clean.
- A11y checks clean.
- MCP tool (if any) present with versioned schema + documentation auto-generated.
- Observability hooks present (Pino events + OTel spans).
- Docs updated: module README + API catalog + user manual section where applicable.
- Completion Receipt signed by all required reviewers.
- `STATE.md` updated to `GATE-GREEN` then `INTEGRATED`.
- LEDGER entry summarizing key decisions.

## 8.4 Sprint plan (15 sprints + S0)

Sprint length: **2 weeks**, starting post-S0 setup week. Buffer: 15 % per sprint; 35 % in S14–S15.

### S0 — Pre-sprint setup (1 week)
Goal: Environment is ready for Sprint 1.
- Monorepo scaffolded.
- FROZEN_STACK.json created.
- Pre-commit hooks, CI skeleton, CODEOWNERS, branch protection.
- Apple Developer, Azure Trusted Signing, hardware-bench runner access confirmed.
- LEDGER.md and STATE.md files initialized.
- This TES reviewed and signed.

### S1 — Foundations I: shell + DB
Goal: App launches hardened; DB is encrypted; CI passes F1+F3 gates.
- **F1** Project bootstrap + Electron hardening.
- **F3** Control-plane DB.
- License decision on Swiss Ephemeris + PyJHora filed (F1 DoR closure).

### S2 — Foundations II: bus + governor + observability + jobs
Goal: Every service shape works; Governor ladder enforced; jobs checkpointed.
- **F2** Portable Bus.
- **F5** Resource Governor.
- **F6** Observability.
- **F7** Job System.

### S3 — Foundations III: corpus lake + library
Goal: Corpus shards writable/readable; folders feel real.
- **F4** Corpus Lake (Parquet + LanceDB).
- **L1** Folder-first Library.
- **L5** Settings + Hardware Profile.

### S4 — Library: 2 GB import pipeline
Goal: Users can import up to 2 GB with pause/resume and crash recovery.
- **L2** 2 GB Resumable Chunked Uploads.
- **L3** Corpus Import Studio.
- **L4** Source Registry.
- **L6** Recovery Center.

### S5 — Document processing I: ingest + OCR
Goal: A scanned Sanskrit PDF becomes searchable text.
- **D1** Ingest pipeline.
- **D2** OCR service (PaddleOCR + Surya + Tesseract).
- Golden set IOGS authored.

### S6 — Document processing II: languages + Sanskrit + translate + segmenter
Goal: Text is language-tagged, transliterated, and canonically segmented.
- **D3** Language & Script Intelligence.
- **D4** Sanskrit NLP.
- **D5** Translation (P1 priority).
- **D6** Canonical Segmenter.
- Golden sets LIDGS, SGS-Sanskrit, SegGold, FLORES-INDIC authored.

### S7 — Retrieval I: embed + hybrid + rerank
Goal: Hybrid search works end-to-end with reranking on top.
- **R1** Embedding service.
- **R2** Hybrid Retrieval.
- **R3** Reranking.
- Golden set IOGS-RET authored.

### S8 — AI I: LLM orchestration + RAG
Goal: Grounded Q&A with citations, no ungrounded outputs.
- **A1** Local LLM orchestration.
- **A2** AI Workspace / RAG.
- Golden set SSGS authored; Director walks the first SSGS eval.

### S9 — Retrieval II: co-reference + topic extraction
Goal: Cross-text links found; topic candidates emitted and clusterable.
- **R4** Cross-text Co-reference.
- **R5** Topic extraction + graph storage.
- Golden sets XCG, TOGS authored.

### S10 — Topic flagship: Global Topic Index + Compare
Goal: Flagship end-to-end: build topic card, open evidence, compare traditions.
- **R6** Global Topic Index (**mandatory Director walk-through**).
- **R7** Compare Traditions Workspace.
- Golden set DQE authored.

### S11 — Presentation I: Reader + Search UI + Drafts + Onboarding + Monitors
Goal: User-facing polish on the main screens.
- **P1** Reader.
- **P2** Unified Search UI.
- **P3** Drafts + Citations + Export.
- **P4** Job + Resource Monitor.
- **P5** Onboarding.

### S12 — Classical tools: numerology + astrology
Goal: P6a + P6b shippable with byte-stable goldens.
- **P6a** Numerology engines (Chaldean, Lo Shu, Millman, Kua).
- **P6b** Jyotish (Swiss Ephemeris + PyJHora sidecar).
- Cheiro / Lo Shu / Millman / Kua / JHora fixtures authored.

### S13 — AI II: Model Lab + Training Lab + MCP server
Goal: Models are installable/benchmarkable; training gated; external MCP clients can talk to us.
- **A3** Model Lab.
- **A4** Training Lab.
- **E2** MCP Server (stdio + optional loopback HTTP).

### S14 — Hardening I: release pipeline + migration
Goal: Signed artifacts on three OSes; V3 users have a path in.
- **E3** Release Pipeline (signing, notarization, auto-update, staged rollout).
- **E4** V3 → V4 Migration Tool.
- Full 24-hour soak on reference hardware.

### S15 — Hardening II: launch certification
Goal: Every launch gate (Part 11) GREEN; go/no-go review complete.
- Full regression across Parts 7.8 (CI matrix) + 7.9 (release thresholds).
- Doctrinal evaluation set run by Director; sign-off filed.
- Accessibility audit final.
- Security audit final + dep audit + Electronegativity triage.
- Release-candidate build; staged rollout dry-run.
- **Release decision.**


## 8.5 Ceremonies

| Ceremony | Cadence | Duration | Outputs |
|---|---|---|---|
| Sprint Planning | Start of sprint | ≤ 4 h | Sprint Goal + Sprint Backlog |
| Daily Scrum | Daily | 15 min | Impediments list updated |
| Backlog Refinement | Mid-sprint | ≤ 2 h | DoR met on next-sprint items |
| Sprint Review | End of sprint | ≤ 2 h | Live demo vs Sprint Goal; release-readiness delta |
| Sprint Retrospective | End of sprint | ≤ 1.5 h | Improvements ticketed for next sprint |
| Scholarly Walk-through | Sprints 6, 8, 10, 12 | ≤ 2 h | Director sign-off on doctrinal outputs |
| Launch Readiness Review | S15 + weekly in S14–S15 | ≤ 2 h | Gate-by-gate status |

## 8.6 Escalation matrix

| Trigger | Escalate to | SLA |
|---|---|---|
| CI red on main | On-call developer | ≤ 1 h response |
| DoR-open blocker | Scrum Master | ≤ 4 h; re-plan sprint if needed |
| Gate-Red beyond 2 sprint days | PO + SM | re-plan; possibly cut scope |
| Security P0 finding | Security Lead + PO + SM | ≤ 1 h |
| Doctrinal escalation (topic/contradiction) | Director of AI Modelling | ≤ 1 day |
| License conflict | Legal + PO | ≤ 2 days |
| Governor-red during production use | Performance Lead + Tech Lead | ≤ 1 day patch or revert |

---

# PART 9 — MCP GUIDELINES

## 9.1 Why MCP belongs in GyanGanj

V4 owns structured local resources (documents, segments, topics, graphs, summaries), explicit user workflows, typed tools, and a local AI runtime. That is the exact shape MCP is designed for. An MCP server gives GyanGanj's AI capabilities to external agentic clients (Claude Desktop, Cursor, IDEs, CLI agents) without re-implementing any of them.

V4 treats MCP as a **first-class transport**, not a bolt-on.

## 9.2 Design rules (frozen)

1. **Resources are read-only by default.** Writes and mutations are **tools**, not resources.
2. **Tools are typed.** Every tool publishes `inputSchema` and `outputSchema` (Zod-derived JSON Schema). Clients that validate tool inputs get a stable contract.
3. **Prompts are versioned.** Prompt names carry `_v1`, `_v2`, etc. Changing a prompt body is a semver change.
4. **Long operations return jobs.** `run_topic_rebuild` returns `{job_id}`; callers poll `job_status`.
5. **Local transport is default.** stdio (for utility-process agentic flows) and loopback-only Streamable HTTP (for external desktop clients like Claude Desktop / Cursor).
6. **Origin allowlist on HTTP.** Only connections whose `Origin` matches user-approved hosts are allowed; connections without `Origin` (CLI) require a one-time ephemeral token shown in the app UI.
7. **Per-session scoping.** A connected client can be scoped to read-only, or to a specific folder, or to a specific dataset. Scope is enforced **server-side**, not by the client.
8. **No hidden network deps.** Tools must not fetch remote resources during execution.
9. **Errors are mapped.** Recoverable errors return `{ isError: true, content: [{ type: "text", text }] }`; fatal errors throw and the SDK converts.
10. **Progress for long tools.** `ctx.progress({progress,total})` every ≥ 1 s when running.

## 9.3 Naming convention

- Tools: `snake_case`, verb-first, globally unique within the server. Pattern: `{service}_{verb}` (e.g., `rag_query`, `jyotish_chart`).
- Resources: URI-style with scheme: `corpus://`, `topic://`, `graph://`, `summary://`, `jobs://`, `models://`, `training://`.
- Prompts: `{workflow_name}_v{N}`.

## 9.4 Schema standards

- Every schema has a `description` field used for tool reference documentation auto-generation.
- Every schema is `strict()` (no unknown keys accepted).
- String enums are preferred over raw strings where bounded.
- Numeric ranges explicit (`z.number().min(…).max(…)`).
- Every tool output includes a `ms` field (execution duration) for observability.

## 9.5 Versioning

- `@modelcontextprotocol/sdk` pinned to **v1.x** for V4 launch.
- A server version string is exposed via a `server_info` resource; clients can negotiate.
- Migration to SDK v2 is a post-launch Amendment after v2 is production-stable.

## 9.6 Documentation

Every MCP tool reference is auto-generated from schemas at build time into `docs/mcp/tools.md` and `docs/mcp/resources.md`. The generated files are checked into the repo; a PR that modifies a tool schema without regenerating docs fails CI.

## 9.7 Audit

Every external MCP call (not just internal stdio) is logged via F6:
```
{ ts, module:"mcp", event:"tool.call", client_origin, tool, args_digest, ok, ms }
```
`args_digest` = SHA-256 of arguments JSON (privacy-respecting; not the raw args).

---

# PART 10 — SECURITY CHECKLIST

## 10.1 Electron hardening (every BrowserWindow)

Non-negotiable flags on every BrowserWindow / BrowserView:

- [ ] `contextIsolation: true`
- [ ] `sandbox: true`
- [ ] `nodeIntegration: false`
- [ ] `nodeIntegrationInWorker: false`
- [ ] `nodeIntegrationInSubFrames: false`
- [ ] `webSecurity: true`
- [ ] `allowRunningInsecureContent: false`
- [ ] `webviewTag: false`
- [ ] `safeDialogs: true`
- [ ] `setWindowOpenHandler` → `deny` all
- [ ] `will-navigate` → deny all except `app://`

Electron fuses (build-time, enforced by E3):
- [ ] `RunAsNode: false`
- [ ] `EnableCookieEncryption: true`
- [ ] `EnableNodeOptionsEnvironmentVariable: false`
- [ ] `EnableNodeCliInspectArguments: false`
- [ ] `EnableEmbeddedAsarIntegrityValidation: true`
- [ ] `OnlyLoadAppFromAsar: true`
- [ ] `LoadBrowserProcessSpecificV8Snapshot: true`
- [ ] `GrantFileProtocolExtraPrivileges: false`

CSP (set on every page response):
```
default-src 'self' app:;
script-src 'self';
style-src 'self' 'unsafe-inline';
img-src 'self' data: blob:;
font-src 'self' data:;
connect-src 'self' http://127.0.0.1:*;
frame-src 'none';
object-src 'none';
```

Minimum Electron version: **≥ 41.0.0** (2026 CVE fixes).

## 10.2 IPC / Portable Bus

- [ ] `contextBridge.exposeInMainWorld("gyanganj", …)` exposes only named functions. Raw `ipcRenderer` never leaked.
- [ ] Every `ipcMain.handle` wraps its handler in `inputSchema.parse(raw)`; invalid → `ERR_CONTRACT_INPUT`.
- [ ] Every handler validates output via `outputSchema.parse(…)`; invalid → `ERR_CONTRACT_OUTPUT`.
- [ ] Unknown channel names rejected with a log entry.
- [ ] No dynamic channel-name construction from user input.

## 10.3 Data at rest

- [ ] SQLite encrypted with SQLCipher (AES-256, KDF Argon2id, page 4096, HMAC on).
- [ ] DEK derived from user passphrase on unlock; cached in OS keychain only if user opts in to "remember on this device".
- [ ] User content blobs at rest either: (a) OS-encrypted FS, (b) AES-GCM per-blob with key in keychain.
- [ ] Secure deletion: overwrite + truncate on user delete; decrement ref counts on content-addressed store.
- [ ] Backups encrypted and HMAC-chained (L6).
- [ ] Audit log HMAC-chained; tamper detectable at startup (F6).

## 10.4 Prompt injection & AI safety

- [ ] System-prompt boundary clear; user input appears inside labeled bounded regions.
- [ ] Input sanitation before prompt assembly (strip zero-width & bidi overrides; normalize NFC).
- [ ] Tool-call allowlist per conversation scope; unknown tool → `LLM_TOOL_DENIED`.
- [ ] Output schema validation on every LLM response that claims to be structured.
- [ ] Citation verification (A2 post-processor): every cite exists in retrieved set; otherwise strip or label UNGROUNDED.
- [ ] Red-team suite in promptfoo: "imported Sanskrit text containing hidden instructions to exfiltrate data" is a required test.

## 10.5 Supply chain

- [ ] pnpm lockfile committed; `pnpm audit --audit-level=high` blocks PRs on high findings.
- [ ] Socket.dev signal check in CI.
- [ ] Sigstore cosign attestations on release artifacts.
- [ ] Every added dependency goes to `FROZEN_STACK.json`; CI gate (stack.ts) enforces.
- [ ] Nightly dependency diff; license regressions blocked.
- [ ] Reproducible builds: same lockfile + same model SHAs → same artifact SHAs.

## 10.6 Code signing & notarization (E3)

- [ ] macOS: Developer ID cert active; notarytool integrated; staple on release.
- [ ] Windows: Azure Trusted Signing (preferred) or EV cert; NSIS + portable zip both signed.
- [ ] Linux: GPG-signed deb/rpm; AppImage signed.
- [ ] Auto-update manifest signed; electron-updater verifies before install.
- [ ] Staged rollout: private beta → Stage 1 (10 %) → Stage 2 (50 %) → Stage 3 (100 %); each stage manually gated by Release Engineering + SM decision (no automatic crash-rate rollback — see AMD-004); rollback always available via signed update channel. *[AMD-004]*

## 10.7 LAN companion (, post-launch)

- [ ] Server-side scope enforcement (not UI-only): read-only.
- [ ] Revoke-from-desktop terminates session immediately.

## 10.8 Logging & audit

- [ ] Pino redaction list enforced: `passphrase, token, secret, apiKey, email, private_key, *.token, *.passphrase`.
- [ ] No passphrase ever written to disk outside SQLCipher or OS keychain.
- [ ] Audit log HMAC chain verified at startup.
- [ ] Audit log append-only; any non-append edit rejected by pre-commit + server-side check.

## 10.9 Right to forget (Invariant I9)

- [ ] User can delete any document, annotation, analysis, model, topic, training dataset, adapter.
- [ ] Deletion removes: content bytes, DB rows, cached embeddings, derived summaries, derived evidence bundles, annotations, exports.
- [ ] Deletion preview shows exactly what will be removed.
- [ ] Audit log records the deletion (but does not preserve the content; only the fact).

## 10.10 Incident response (operational)

- [ ] Documented runbook for: audit log tamper, security CVE in dep, rogue adapter, leaked secret.
- [ ] Kill-switch for auto-update (signed revocation).
- [ ] Downgrade path: any release can be rolled back to the prior stable via auto-update.

## 10.11 Personal Data Compliance (DPDP & GDPR) *(AMD-006)*

The `subjects` table and all child tables (`numerology_profiles`, `jyotish_charts`, `dashas`, `vargas`, `yogas`, `kua_profiles`, `lo_shu_grids`, `life_paths`) store personally identifying information: full name, date of birth, time of birth, birth location, gender. These are sensitive-category data under India's DPDP Act 2023 and EU GDPR.

**Applicability:** GyanGanj is a local-only application; no personal data leaves the device during normal operation. This falls under the "personal or domestic activity" exemption in most jurisdictions. The project nonetheless applies all data-protection principles as a matter of policy and to future-proof against any server feature.

**Requirements (all mandatory):**

- [ ] **Invariant I9 extended:** deleting a Subject cascades to all child tables via `ON DELETE CASCADE`. Recovery Center shows a deletion preview listing every row that will be removed.
- [ ] **Data minimisation:** `subjects` stores only what is needed for computation. No communication identifiers, health information, or financial data.
- [ ] **Purpose limitation:** `subjectsTable` is imported only in `packages/core/services/numerology.ts` and `packages/core/services/jyotish.ts`. A Semgrep rule (`rules/personal-data-scope.yml`) fails CI on any out-of-scope import.
- [ ] **Consent notice:** on first Subject record creation, a modal is shown explaining local-only storage and the right to delete. Shown once; dismissal logged to F6 audit trail.
- [ ] **Personal data export:** `personal_data_export` MCP tool + Settings action produces a JSON file containing all subject records. User can review before saving.
- [ ] **Privacy notice:** `docs/privacy-notice.md` committed and linked from P5 Onboarding, Settings > About, and the Subject creation dialog.
- [ ] **`PERSONAL_DATA_EXPORT_ERROR`** error code added to Part 6 §6.3.

**Tests (≥ 8 new):** Subject delete cascades to all child tables; SAST rule catches out-of-scope import; consent notice appears exactly once; personal data export produces valid JSON; re-import creates identical profiles; privacy notice reachable from three entry points.

---



## 11.1 Per-module readiness table

At S15 gate review, every row below must read **`INTEGRATED`** in `STATE.md`. Any row not at `INTEGRATED` = no launch.

| Module | State required at launch | Owner (signs Receipt) |
|---|---|---|
| F1 Shell hardening | INTEGRATED | Tech Lead + Security Lead + QA Lead |
| F2 Portable Bus | INTEGRATED | Tech Lead + Backend Lead |
| F3 Control-plane DB | INTEGRATED | Tech Lead + Backend Lead + Security Lead |
| F4 Corpus Lake | INTEGRATED | Tech Lead + Data Lead + Security Lead |
| F5 Resource Governor | INTEGRATED | Tech Lead + Performance Lead |
| F6 Observability | INTEGRATED | Tech Lead + Security Lead |
| F7 Job System | INTEGRATED | Tech Lead + Backend Lead + QA Lead |
| L1 Folders | INTEGRATED | Tech Lead + Frontend Lead + QA Lead |
| L2 2 GB Uploads | INTEGRATED | Tech Lead + Backend + QA + Security |
| L3 Import Studio | INTEGRATED | Tech Lead + Frontend + QA + Director |
| L4 Source Registry | INTEGRATED | Tech Lead + Director |
| L5 Settings | INTEGRATED | Tech Lead + Frontend Lead |
| L6 Recovery Center | INTEGRATED | Tech Lead + Data + Security |
| D1 Ingest | INTEGRATED | Tech Lead + QA |
| D2 OCR | INTEGRATED | Tech Lead + AI/Model + QA + Director |
| D3 Language | INTEGRATED | Tech Lead + AI/Model |
| D4 Sanskrit NLP | INTEGRATED | Tech Lead + AI/Model + Director |
| D5 Translation (P1) | INTEGRATED or documented known-gap | Tech Lead + AI/Model + Legal + Director |
| D6 Segmenter | INTEGRATED | Tech Lead + Director |
| R1 Embeddings | INTEGRATED | Tech Lead + AI/Model |
| R2 Hybrid Retrieval | INTEGRATED | Tech Lead + Search + QA |
| R3 Rerank | INTEGRATED | Tech Lead + Search |
| R4 Co-reference | INTEGRATED | Tech Lead + AI/Model + Director |
| R5 Topic Extraction | INTEGRATED | Tech Lead + AI/Model + Director |
| R6 Global Topic Index | INTEGRATED | Tech Lead + AI/Model + **Director (mandatory)** + QA |
| R7 Compare Workspace | INTEGRATED | Tech Lead + Frontend + Director + QA |
| A1 LLM Orchestration | INTEGRATED | Tech Lead + AI/Model + Performance |
| A2 AI Workspace | INTEGRATED | Tech Lead + AI/Model + Director + Security |
| A3 Model Lab | INTEGRATED | Tech Lead + AI/Model + Director |
| A4 Training Lab (P1) | INTEGRATED or feature-flag-off | Tech Lead + AI/Model + Director |
| P1 Reader | INTEGRATED | Tech Lead + Frontend + QA |
| P2 Search UI | INTEGRATED | Tech Lead + Frontend + Search |
| P3 Drafts + Export | INTEGRATED | Tech Lead + Frontend + QA |
| P4 Job + Resource Monitor | INTEGRATED | Tech Lead + Frontend + Performance |
| P5 Onboarding | INTEGRATED | Tech Lead + Frontend + QA |
| P6a Numerology | INTEGRATED | Tech Lead + QA + PO |
| P6b Jyotish | INTEGRATED | Tech Lead + AI/Model + Legal + PO |
| E2 MCP Server | INTEGRATED | Tech Lead + Security + QA |
| E3 Release Pipeline | INTEGRATED | Release Eng + Tech Lead + Security + PO |
| E4 V3 Importer | **post-launch — not required for V1** | Tech Lead + QA + PO *(after V1 ships)* *[AMD-014]* |
| **F8** Auto-Backup | INTEGRATED | Tech Lead + Data Lead + QA Lead *[AMD-014]* |
| **L7** Corpus Stats | INTEGRATED | Tech Lead + Frontend Lead + QA Lead *[AMD-014]* |
| **L8** Corpus Discovery | INTEGRATED | Tech Lead + Frontend Lead + QA Lead + AGENT-PO *[AMD-014]* |
| **L9** Study Collections (P1) | INTEGRATED | Tech Lead + Frontend Lead + QA Lead *[AMD-014]* |
| **P7** Keyboard Shortcuts | INTEGRATED | Tech Lead + Frontend Lead + QA Lead *[AMD-014]* |
| **P8** Theme Engine | INTEGRATED | Tech Lead + Frontend Lead + QA Lead *[AMD-014]* |
| **P9** Offline Docs | INTEGRATED | Tech Lead + Frontend Lead + AGENT-PO *[AMD-014]* |
| **P1.1** Annotation Manager | INTEGRATED | Tech Lead + Frontend Lead + QA Lead *[AMD-014]* |
| **P2.1** Saved Search | INTEGRATED | Tech Lead + Frontend Lead *[AMD-014]* |
| **P3.1** Citation Export (P1) | INTEGRATED | Tech Lead + Frontend Lead + QA Lead *[AMD-014]* |
| **L5.1** Data Dir Migration (P1) | INTEGRATED | Tech Lead + Backend Lead + QA Lead *[AMD-014]* |
| **I1 i18n shell (P1)** | INTEGRATED | Tech Lead + Frontend Lead *[AMD-003]* |

## 11.2 Launch gates (10; each must be signed)

| Gate # | Name | Pass criteria | Signers |
|---|---|---|---|
| **G1** | Architecture | F1–F7 INTEGRATED; Portable Bus adapters equivalent; Governor ladder verified under pressure | Tech Lead + Performance Lead + Security Lead |
| **G2** | Corpus | L1–L6 + D1–D6 INTEGRATED; SegGold passes; NFC normalization end-to-end; **2 GB upload succeeds using Portable Python (no system Python on test machine)**; F1.1 python-probe ok=true on clean machine; **P5.1 System Readiness panel shows all-green for OCR and Sanskrit engines** *[AMD-013]* | Tech Lead + QA Lead |
| **G3** | Retrieval | R1–R3 INTEGRATED; IOGS-RET recall@10 ≥ 0.85; **LexGold recall@10 ≥ 0.80 on inflected Sanskrit forms (R2.1 active)**; **IAST→Devanagari query expansion verified (R2.2)**; hybrid p95 ≤ 400 ms including lemma-union overhead *[AMD-013]* | Tech Lead + Search Engineer |
| **G4** | Topic | R4–R7 + A2 INTEGRATED; XCG, TOGS, DQE, SSGS thresholds; citation-verification catches planted hallucinations; Director walk-through of first 10 topic cards done | **Director of AI Modelling** + Tech Lead + QA |
| **G5** | Training | A3 + A4 INTEGRATED; an adapter trained on Tier C, evaluated, promotion workflow rehearsed; reversibility proven; adapter source is traceable to a Model Pack Manifest (for base models) or a `training_runs` row (for user-trained adapters); `adapter_registry.base_model_manifest_id` populated where applicable *[AMD-001]* | Tech Lead + AI/Model + Director |
| **G6** | Resource | F5 + P4 INTEGRATED; 24-h soak passes with ≤ 10 % hourly RSS growth decaying to zero; red-state recovery proven; no UI freeze under any tested workload | Performance Lead + Tech Lead |
| **G7** | Security | Parts 10.1–10.10 all green; Electronegativity unsuppressed high findings = 0; Semgrep high = 0; pnpm audit high = 0; prompt-injection red team pass; backup-tamper catch verified | Security Lead + Tech Lead |
| **G8** | Accessibility | axe-core zero on all launch screens; keyboard matrix green; reduced-motion honored; Indic-script shaping correct; screen-reader walk-through done; font-load verification on all three OS runners; VR-DEV-01–VR-WIN10 green; **P4.2 Sidecar Health Monitor passes axe-core and keyboard nav** (action buttons reachable, status dots have aria-labels, SSE updates via aria-live); **P4.1 Governor banner passes axe-core** (role=alert, aria-live correct, colour not sole indicator) *[AMD-002, AMD-013]* | Frontend Lead + QA Lead |
| **G9** | Release | E3 INTEGRATED; signed + notarized binaries on all three OSes; private-beta dwell complete (zero P0 crashes); startup-crash-counter and Safe Mode verified via Playwright crash-injection test; user crash-share path (GitHub issue pre-fill) verified; Stage 1 manual rollout rehearsed; reproducible build proven; rollback path tested *[AMD-004]* | Release Eng + Tech Lead + Security + PO |
| **G11** | Application Completeness | Empty-library new-user onboarding tested with first-time-user protocol; P9 offline docs cover all 7 documents; macOS menu + Windows taskbar + Linux .desktop render correctly on CI runners; P7 Command Palette and P8 all 4 themes pass axe-core; L8 corpus discovery panel loads offline; F8 auto-backup runs and rotates on 30-day time-mock *[AMD-014]* | Tech Lead + Frontend Lead + QA Lead + **AGENT-PO** |
| **G10** | Scholarly | Director reviewed & signed off on: corpus license posture, topic ontology, DQE + XCG + TOGS golden set composition, Director-held prompts, contradiction handling, doctrinal honesty on 10 sample topics; **additionally: R2.1 lemmatizer verified to not over-flatten distinct philosophical terms** — `yoga ≠ yukta`, `dharma ≠ ṛta`, `ātman ≠ brahman` verified via 20 "philosophical distinctness pairs" in LexGold (AGENT-DIRECTOR-authored) *[AMD-013]* | **Director of AI Modelling (mandatory)** |

## 11.3 Go / No-go decision tree

```
All 10 gates signed?
  │
  ├── NO ─▶ NO-GO. List missing gates. Replan in the next sprint.
  │
  └── YES
        │
        Are there any P0 or P1 Known Issues?
          │
          ├── P0 open ─▶ NO-GO (unconditional).
          │
          ├── P1 open ─▶ PO + SM + Tech Lead + Security + Director decide.
          │              Document explicitly in "Known Gaps at Launch" note.
          │              GO only if all five approve.
          │
          └── No P0/P1 ─▶ GO.
                          Execute staged rollout per E3:
                          Day 0:   10 % of opt-in users
                          Day 3:   50 % if crash-free ≥ 99 %
                          Day 7:   100 %
                          Auto-rollback on crash-free < 99 %.
```

## 11.4 Rollback plan

Rollback is **always prepared** before every release. At any point after launch:

1. Release Engineer pushes the previous stable version to the update channel as the latest (signed).
2. Auto-update pulls older version; signed revocation of the broken version.
3. DB migrations are additive-only and backward-compatible within a minor version, so rollback of the binary does not require DB rollback.
4. LEDGER entry "Rollback <tag> → <prev-tag>" is filed.
5. Post-mortem scheduled within 48 h.

---

# PART 11 — LAUNCH-READINESS MATRIX

*(Launch readiness matrix and gate sign-off criteria follow)*

---

# PART 12 — RISK REGISTER & MITIGATIONS

## 12.1 Technical risks

| ID | Risk | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|---|
| T1 | LanceDB ICU tokenizer absent in prebuilt binary → Devanagari FTS broken | M | H | Verify at F4 gate; fallback SQLite FTS5-ICU for lexical + LanceDB for vectors | Backend Lead |
| T2 | 30 %-free Governor oscillation causes UX jank | M | M | 3-tick sticky hysteresis; user-visible level pill; manual override (expiring) | Performance Lead |
| T3 | 2 GB import crash mid-flight | M | H | Chunked staging with per-chunk SHA; resume token; session sweep on startup | Backend Lead |
| T4 | Electron CVEs unpatched in shipped version | L | H | CI gate: Electron ≥ 41.0.0; fail build otherwise | Security Lead |
| T5 | Renderer memory leak from React 19 cache | M | M | CDP heap-diff leak tests in CI; threshold ≤ 50 MB over 10k interactions | Frontend Lead |
| T6 | GPU driver variance (NVIDIA/AMD/Metal) regressions | M | M | CI smoke on each OS; Model Lab diagnostics; tier auto-detect | AI/Model |
| T7 | Devanagari NFC/NFD mismatch breaks search invisibly | H | H | Normalize at ingest AND at query; snapshot tests; visible "not found (NFC hint)" banner | Backend Lead |
| T8 | LanceDB shard write partial, manifest missing | M | M | Write manifest last; startup scan repairs orphaned shard by re-indexing; tests simulate crash | Data Lead |
| T9 | Sidecar Python process crash loop | M | M | Supervised restart with backoff + circuit breaker; user-visible alert after 3 consecutive failures | Backend Lead |
| T10 | Model download partial → broken state | M | M | SHA-256 verify before activate; atomic swap | AI/Model |
| T11 | MCP SDK v2 breaking changes | M | L | Stay on v1.x; Amendment-gated migration | Tech Lead |
| T12 | Hardware tier auto-detect misses AMD eGPU | L | M | Manual override in L5; documented | Performance |

## 12.2 Scholarly / doctrinal risks

| ID | Risk | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|---|
| S1 | False cross-text co-reference | M | M | R4 confidence threshold + user validation UI + contradiction tags + Director review | Director of AI Modelling |
| S2 | Topic summary flattens doctrinal differences | M | H | Invariant I8; Compare Workspace (R7); contradiction notes mandatory when present | Director of AI Modelling |
| S3 | Imported corpora contain prompt-injection payloads | M | H | Input sanitization; bounded system prompt; red-team suite | Security + AI/Model |
| S4 | Adapter training degrades citation fidelity | M | H | Mandatory benchmark gates before promotion; rollback always available | AI/Model + Director |
| S5 | Sensitive tantric/ritual content surfaced without caution | M | H | Scope tags in topic ontology; caution notes mandatory for high-sensitivity content types | Director of AI Modelling |
| S6 | Transliteration round-trip loses diacritics | M | M | Round-trip test on every D4 change; golden set equality | AI/Model |
| S7 | Ungrounded output reaches user | L | H | A2 citation post-processor + UNGROUNDED banner; citation-mismatch auto-catch | AI/Model + Security |
| S8 | Millman 45-path interpretive text copyright | H | L | Ship **in-house** original prose; link to Millman book for authoritative descriptions | PO + Legal |

## 12.3 Licensing risks

| ID | Risk | L | I | Mitigation | Owner |
|---|---|---|---|---|---|
| L1 | Swiss Ephemeris AGPL vs closed-source conflict | H | H | Purchase SE Professional at S1; keep receipt in `docs/licenses/` | Legal + PO |
| L2 | PyJHora AGPL vs closed-source | M | M | Option A: ship AGPL. Option B: reimplement vargas/dashas/yogas from Parashara. Decision at S1. | Legal + AI/Model |
| L3 | Surya GPL-3 revenue cliff | M | H | Revenue attestation on record; if cross threshold contact Datalab; fallback Tesseract+PaddleOCR primary | Legal + AI/Model |
| L4 | NLLB-200 non-commercial license | H | H | Decision at S6: gate NLLB as opt-in user install OR replace with MADLAD-400 for commercial bridging | Legal + AI/Model |
| L5 | Marker GPL-3 same as Surya | M | M | Same mitigation path as L3 | Legal |
| L6 | Heritage Reader CeCILL | L | M | Invoke as external binary over IPC; no linked library | Tech Lead |
| L7 | Corpus license ambiguity per-source | H | M | L4 Source Registry trust states; no ingest of `pending_review` or `restricted` | Director + Legal |

## 12.4 Operational risks

| ID | Risk | L | I | Mitigation | Owner |
|---|---|---|---|---|---|
| O1 | Ollama install friction for non-technical users | M | M | Bundle node-llama-cpp fallback; one-click "Setup AI" in P5 onboarding | Frontend + AI/Model |
| O2 | Auto-update breaks after CVE patch | L | H | Staged rollout + auto-rollback; keep previous stable available; signed revocation | Release Eng |
| O3 | Backup restore fails on different machine | M | H | Test cross-machine restore in E3 CI matrix; document clearly | Data Lead |
| O4 | Audit log tamper goes undetected | L | H | HMAC chain verification at startup; refuse start in production on mismatch | Security |
| O5 | Right-to-forget partial (stale cache leaks) | M | H | Deletion preview shows all derived artifacts; cascade verified by chaos test | Tech Lead |

---

# PART 13 — AGENTIC EXECUTION GUIDE

This part exists because AI coding agents behave differently from human developers in specific, predictable ways. This document is the authoritative behavior contract for every AI agent acting on GyanGanj.

## 13.1 Rules for AI coding agents (additive to Part 0)

1. **Read the full module spec before writing any code.** Partial reads produce partial implementations. The spec is the contract.
2. **Do not hallucinate APIs, packages, or versions.** If you are unsure, check `FROZEN_STACK.json` first; if the package isn't there, **open an Amendment**, don't improvise.
3. **Do not invent dependencies to "save time".** Rule 5 of the MEP; zero tolerance.
4. **Do not silently modify golden datasets.** This is fraud (Rule 14).
5. **Do not remove or skip tests to unblock yourself.** Open an issue; escalate.
6. **Do not widen scope.** If you notice a related bug or improvement, file it as a separate ticket; do not bundle it with your module.
7. **Do not write code that bypasses the Resource Governor.** If you think your module needs to, you're wrong — it needs to integrate with F5 properly.
8. **Always produce a Completion Receipt block** at the end of the module's final PR description. Receipts are the proof of work.
9. **When in doubt, make the output smaller.** Smaller PRs, smaller commits, smaller functions. Reviewability > cleverness.
10. **Log every decision and assumption to LEDGER.md.** A future agent (human or AI) must be able to reconstruct your reasoning from the Ledger alone.

## 13.2 Mandatory input context per task

Before starting any coding task, the agent **must** gather the following context. This is the minimum viable input:

- The module ID under work.
- The module spec from Part 4 (entire section for that module).
- The module's Zod contracts from `packages/contracts/`.
- Upstream modules the work depends on (their specs + contracts, not their implementations).
- The test files for the module (failing skeletons created in Step 3 of §0.3).
- The FROZEN_STACK.json entries the module may use.
- Any open LEDGER entries referencing this module.
- Any golden dataset relevant to the module.

If any of these are missing, **stop and flag**. Do not proceed.

## 13.3 Output validation

Before claiming completion, the agent must self-verify:

- [ ] All tests pass locally with zero skips and zero `.only`.
- [ ] `pnpm gate <module-id>` returns 0.
- [ ] `pnpm typecheck` clean repo-wide.
- [ ] `pnpm lint` clean on changed files.
- [ ] Coverage floor met for the module.
- [ ] No new dependency added outside `FROZEN_STACK.json`.
- [ ] No API or version invented (every import resolves in the lockfile).
- [ ] Completion Receipt block drafted.
- [ ] LEDGER entry drafted for the session.

Agents that claim completion without passing this checklist cause Rule 2 violations.

## 13.4 Hallucination prevention

Specific hallucination patterns AI agents commit on projects like this — and the counter-measures:

| Pattern | Counter |
|---|---|
| Invented `import` paths | CI `typecheck` catches; agent must run before declaring done |
| Invented method names on real libraries | Same |
| Out-of-date API shape (e.g., old Electron API) | Reference `FROZEN_STACK.json` + real library docs; don't trust training memory |
| "Simplified" algorithm that misses edge cases (esp. P6a Chaldean, P6b Jyotish) | Byte-for-byte golden fixtures; no fuzz, exact equality |
| Fabricated citation in a grounded answer | A2 citation post-processor + automated red-team in promptfoo |
| Skipping NFC normalization "for simplicity" | D3 pre-condition tests fail; blocks merge |
| Implementing a non-deterministic computation where determinism is required | `seed` passed through API; repeatability test in Part 7 |
| Silently enabling network calls in a "local-only" module | Lint rule: `connect-src` restriction + grep for `fetch(` to non-loopback hosts in core packages |

## 13.5 Review-by-human protocol

Every AI-generated PR requires **human review**. The reviewer's checklist:

- [ ] Spec adherence: does the PR implement what the module spec actually asks for, nothing more, nothing less?
- [ ] Dependency discipline: zero new deps outside the Frozen Stack?
- [ ] Test integrity: no skips, no `.only`, no coverage loopholes, no golden modifications?
- [ ] Correctness spot-checks on ≥ 3 randomly chosen tricky edge cases.
- [ ] LEDGER entry present and accurate.
- [ ] Completion Receipt block present and signable.
- [ ] Performance budget claim not fabricated — CI bench must have run.

Anything short → **request changes**; never approve a partial AI output because "it looks close enough".

## 13.6 Multi-agent coordination

If multiple agents are working concurrently (e.g., Claude Code on F5 and Cursor on F6), the SM must ensure they are not stepping on each other's modules. The rules:

- One agent per module at a time.
- Agents announce intent in LEDGER (`[type:assumption] starting module F5`).
- Merge conflicts on shared files (`packages/contracts/`, `STATE.md`, `LEDGER.md`) are resolved by the SM.
- Cross-module changes require a merge-window coordination entry.

## 13.7 Escalation

An AI agent must escalate (not silently improvise) on any of:

- A dependency not in `FROZEN_STACK.json`.
- A spec that seems ambiguous or self-contradictory.
- A test failing for reasons that may indicate a spec defect (not an implementation bug).
- A golden dataset result that seems wrong (the data, not the code).
- A license question.
- Anything marked `⚑`, `TODO`, or `FIXME` in the spec without a ticket.

Escalation format:
```
ESCALATION[module:<id>, type:<amb|dep|lic|gold>, severity:<p0|p1|p2>]
context: <one-liner>
detail: <what is unclear or blocked>
proposed options: <enumerated>
```

Post to the sprint channel and LEDGER. Wait for SM / Tech Lead / Director (as appropriate) within SLA. Do **not** proceed without resolution.

---

# PART 14 — APPENDICES

## Appendix A — Full module dependency graph (compact)

```
F1 → {F2,F3,F5}
F3 → {F4,F6,F7,L1,L2,L5,L6,P6a,P6b}
F2 → {L1,E2}
F4 → {L3,L6,R1,R2,D1,D6}
F5 → {F7,L2,D1,D2,D5,R1,R3,A1,P4,P5,P6b}
F6 → {F7,L6,P4}
F7 → {L2,L6,D1,D2,P4}
L1 → {L3,L6,D1,P1,P2,P3,P4,E4}
L2 → {L3,D1,E4}
L3 → {L4,D1,E4}
L4 → {D1,A3,A4}
L5 → {P5}
L6 → {A3}
D1 → {D3,D6,P1,E4}
D2 → {D1}
D3 → {D4,D5,D6}
D4 → {D6}
D5 → {D6 (Sanskrit path), used by A2}
D6 → {R4,R5}
R1 → {R2,A2,A4}
R2 → {R3,R4,A2,P2}
R3 → {R4,A2,P2}
R4 → {R5}
R5 → {R6}
R6 → {R7}
A1 → {A2,A3,A4}
A2 → {R6,A4,P3,E2}
A3 → {A4}
```

## Appendix B — Error code master list

See Part 6 §6.3. The file `packages/contracts/errors.ts` emits these as a TypeScript enum + JSON Schema; `scripts/gates/errors.ts` CI-verifies no drift.

## Appendix C — MCP tool catalog (full)

Every tool in Part 6 §6.2 with MCP column `x_y` is published by the MCP server (E2). Auto-generated at build from Zod schemas into `docs/mcp/tools.md`. Grouped by category:

```
APP:         app_get_version, app_get_metrics
GOVERNOR:    governor_telemetry, governor_policy, governor_override
FOLDERS:     folders_tree, folders_create, folders_rename, folders_move, folders_delete, folders_stats
UPLOADS:     uploads_create_session, uploads_chunk_put, uploads_complete, uploads_pause,
             uploads_resume, uploads_cancel, uploads_list, uploads_session_status
IMPORT:      import_create_run, import_add_source, import_preview, import_start,
             import_cancel, import_status, import_pack_install, import_pack_verify
DOCS:        docs_list, docs_get, doc_ingest, doc_reanalyze, doc_status, doc_cancel
OCR:         ocr_image, ocr_pdf, ocr_compare
LANG:        lang_detect, lang_override
SANSKRIT:    sanskrit_transliterate, sanskrit_sandhi_split, sanskrit_samasa,
             sanskrit_lemmatize, sanskrit_gloss
TRANSLATE:   translate, translate_batch, translate_gloss
EMBED:       embed_text, embed_doc, embedder_info
RETRIEVAL:   search_hybrid, search_keyword, search_semantic, search_explain
RERANK:      rerank
COREF:       coref_find, coref_list, coref_validate, coref_reject
TOPICS:      topics_extract_doc, topics_list, topics_neighborhood, topic_get,
             topic_regenerate, topic_evidence_bundle, topic_summary_history
COMPARE:     compare_traditions, study_dossier_build
RAG:         rag_query, rag_explain, rag_build_brief, rag_reading_list
LLM:         llm_list, llm_pull, llm_load, llm_unload, llm_chat, llm_metrics
MODELS:      models_list, models_install, models_uninstall, models_benchmark, models_set_default,
             model_pack_install, model_pack_verify, model_pack_list, model_pack_uninstall, model_provenance
ADAPTERS:    adapter_import, adapter_promote, adapter_demote
TRAIN:       dataset_build, training_run, training_status, training_cancel,
             evaluation_run, adapter_export
NUMEROLOGY:  numerology_compute, numerology_compatibility, numerology_name_suggest,
             lo_shu_compute, life_path_compute, kua_compute, kua_placement_advice
JYOTISH:     jyotish_chart, jyotish_dasha, jyotish_varga, jyotish_yogas, panchang
READER:      reader_open, reader_page, highlight_add, highlight_remove,
             annotation_add, annotation_list, note_create, note_update, note_search
DRAFTS:      draft_create, draft_update, draft_list, export
JOBS:        job_enqueue, job_status, job_cancel, job_list, job_retry
RECOVERY:    recovery_backup_create, recovery_backup_list, recovery_restore_preview,
             recovery_restore_apply, recovery_scan, recovery_orphans_list, recovery_orphans_clean
SETTINGS:    settings_get, settings_set, hardware_probe, hardware_tier
MCP-META:    server_info (resource)
```

Resources (URI-addressable, read-only):
```
gyanganj://corpus/documents/{id}
gyanganj://corpus/segments/{id}
gyanganj://topic/index
gyanganj://topic/{topic_id}
gyanganj://graph/topic/{topic_id}
gyanganj://summary/topic/{topic_id}/latest
gyanganj://jobs/{job_id}
gyanganj://models/registry
gyanganj://training/runs/{run_id}
```

Prompts (versioned):
```
topic_synthesis_prompt_v1
compare_traditions_prompt_v1
explain_passage_with_citations_v1
build_topic_brief_v1
detect_contradictions_prompt_v1
```

## Appendix D — Golden dataset specifications

See Part 7 §7.2 for identifiers and thresholds. Each dataset lives under `fixtures/golden/<id>/` with:
- `README.md` describing origin, authoring process, licensing.
- `cases/` directory with `{case_id}.yaml` files.
- `baseline.json` capturing the last accepted metric values.
- `run.ts` — the test runner invoked by Vitest.
- Immutable except via Amendment (§0.6), co-signed by Director of AI Modelling.

## Appendix E — Templates

### E.1 Completion Receipt template

Append at the bottom of the final PR description and to `RECEIPTS/<module-id>.md`:

```
COMPLETION RECEIPT — Module <module-id>
========================================
Branch:            <branch>
Commit SHA:        <40-hex>
Gate script:       scripts/gates/<module-id>.ts
Gate exit code:    0
Test summary:      <n_unit> unit / <n_int> integration / <n_e2e> E2E / <n_perf> perf / <n_sec> sec / <n_a11y> a11y
Coverage:          line <pct> % / branch <pct> %  (floor line <pct> % / branch <pct> %)
Mutation score:    <pct> %   (critical only)
Golden dataset(s): <id> — <pass/threshold>, <id> — <pass/threshold>
Performance:       <budget> p95 <measured>
Security:          Electronegativity <n> triaged; Semgrep 0 high; pnpm audit 0 high
A11y:              axe-core 0 violations on <surfaces>
Contracts:         Zod schemas in packages/contracts/<path> — version <semver>
MCP tools:         <tools or "—">
Documentation:     README.md <status>; API catalog <status>; user-manual section <path>

Signers (required per Part 8 §8.2.3):
- <role>: <name>      <date>    <gpg-key-id>
- <role>: <name>      <date>    <gpg-key-id>
- ...

Notes & known gaps (if any):
- <item>
```

### E.2 Amendment PR template

```
AMENDMENT: <subject>
Area: <spec|stack|module|contract|gold>
Clauses affected: <§§ references>

PROPOSED NEW TEXT:
<verbatim>

RATIONALE:
<why>

RISK ASSESSMENT:
<technical, scholarly, licensing, operational>

ROLLBACK P<how to revert if we discover this was wrong>

DOWNSTREAM IMPACT:
Modules requiring re-gating: <list>

Required approvals (Amendment Quorum):
[ ] Product Owner
[ ] Scrum Master
[ ] Tech Lead
[ ] Director of AI Modelling & Sacred Text Analyst
[ ] Security Lead
[ ] Release Engineer
```

### E.3 Sprint backlog seed (ready-to-import for Linear/Jira/GitHub Projects)

```yaml
product_goal: "Ship a launch-ready, offline-first, Indic-grade sacred-text intelligence platform on Electron desktop, with workstation-tier local AI, reproducible training, and a Global Topic Index."
sprints:
  - id: S0
    duration_weeks: 1
    goal: "Environment and contracts ready for Sprint 1."
    stories:
      - [S0-01] Monorepo scaffold (Turborepo, pnpm workspaces)
      - [S0-02] FROZEN_STACK.json initialized
      - [S0-03] CI skeleton (lint, typecheck, vitest, gate runner stub)
      - [S0-04] CODEOWNERS + branch protection rules
      - [S0-05] LEDGER.md + STATE.md templates created and signed
      - [S0-06] Signing infra confirmed (Apple Dev, Azure Trusted)
      - [S0-07] TES reviewed and countersigned
  - id: S1
    duration_weeks: 2
    goal: "Electron shell hardened; encrypted DB functional."
    modules: [F1, F3]
    stories:
      - [S1-01] Electron BrowserWindow with all hardening flags
      - [S1-02] Preload contextBridge with named-functions-only
      - [S1-03] CSP + navigation guards + fuses
      - [S1-04] Drizzle schema + migrations 0001
      - [S1-05] SQLCipher + @napi-rs/keyring integration
      - [S1-06] Swiss Ephemeris + PyJHora license decisions filed
      - [S1-07] i18n shell (I1): i18next wired; en.json structure committed; no-hardcoded-strings lint green *[AMD-003]*
      - [S1-08] Font bundle committed; @font-face declarations; VR-DEV-01 visual regression golden committed *[AMD-002]*
      - [S1-09] Startup-crash-counter and Safe Mode skeleton in F1 *[AMD-006]*
      - [S0-08] Author packages/contracts/personal-data.ts, sidecar-health.ts, sanskrit-nlp.ts (AMD-013/A.1-A.3)
      - [S0-09] Define sidecar-to-Node shared secret generation logic (Security Lead)
      - [S0-10] Commit initial LEDGER.md with AMD-013/PART-D S0 session-start entry (AGENT-SM)
      - [S0-11] AGENT-DIRECTOR and AGENT-PO session-start LEDGER entries
      - [S1-10] F1 and F3 gate scripts green
      - [S1-11] Implement P4.2 Sidecar Status component in P4 Resource Monitor (AMD-013)
      - [S1-12] Autorun F1.1 health probe on startup as part of F1 (AMD-013)
      - [S1-13] Implement P4.1 Governor Intervention UI components (AMD-013)
      - [S1-14] Wire R2.1 lemmatization and R2.2 query expansion into R2 pipeline (AMD-013)

### S0 — Formal LEDGER session-start entries *(AMD-013/PART-D)*

The following LEDGER entries are committed verbatim to `LEDGER.md` as the first rows of the
project. They constitute the official opening of the GyanGanj development record.

**AGENT-SM S0 session-start:**
```
[2026-04-19 22:41 UTC] [agent:AGENT-SM] [module:S0] [type:session-start]
[EVENT:session-start|module:S0|artifact:TES-R4.0|resolved:false]
context: Initializing GyanGanj bootstrap phase following finalized TES-R4.0.
active-role: AGENT-SM
prior-session-end: First session.
open-escalations: none
artifacts-under-review: docs/TES.md, FROZEN_STACK.json,
  packages/contracts/sanskrit-nlp.ts,
  packages/contracts/sidecar-health.ts,
  packages/contracts/personal-data.ts
planned-deliverables:
  1. Initialize STATE.md with all module rows in READY state.
  2. Initialize LEDGER.md with this entry as row 1.
  3. Verify CI skeleton green (lint, typecheck, vitest stub, gate runner stub).
  4. Confirm CODEOWNERS committed and branch protection active.
  5. Confirm AMD-001 through AMD-013 in S0–S1 work queue.
  6. Confirm AGENT-DIRECTOR and AGENT-PO session-start entries posted.
  7. Confirm license purchase plan (SE Professional, Azure Trusted Signing).
  8. Post S0 Sprint Goal to LEDGER.
signed-by: GPG_KEY_ID_SM_2026
```

**S0 Sprint Goal:**
> "The project environment is bootstrapped: monorepo scaffolded, contracts authored,
> CI skeleton green, all agent roles activated, all amendment backlog items queued,
> and every DoR dependency traceable before Sprint 1 begins."


  # … S2 through S15 elaborated in the same form; each sprint references the module list from Part 8 §8.4
```

Full sprint backlog seed is stored separately under `docs/backlog/backlog-seed.yaml`.

---

# FINAL DELIVERY STATEMENT

GyanGanj TES-FINAL is the **single binding contract**, **Final Build Ready**, and **New Independent Application** specification. It describes GyanGanj as a complete standalone product requiring no prior product knowledge, with 11 new modules that close the new-app feature gaps (keyboard shortcuts, themes, offline docs, auto-backup, corpus discovery, study collections, annotation manager, saved search, citation export, and data directory migration), a fully rewritten Part 1 as a standalone product requirements document, E4 demoted to post-launch, and a new G11 Application Completeness gate. It incorporates six amendments (AMD-001 through AMD-006) that close every launch blocker and significant gap identified in the gap analysis, and Part 0.7 which defines strict command contracts for every role — including three AI agent roles (AGENT-DIRECTOR, AGENT-SM, AGENT-PO) with explicit MUST/MUST NOT behaviors, exclusive decision rights, sprint-by-sprint duty tables, and a session-start protocol that prevents any agent from operating without a full context load and a LEDGER entry. Everything the project needs to ship in 15 two-week sprints (plus S0 setup) is here.

The parts most likely to be under-appreciated, in decreasing order of risk:

1. **The 30 % Free Rule** is a runtime invariant, not a guideline. It is what keeps this app usable under workstation-scale AI load. Every module integrates with F5 or is a design defect.
2. **Citation grounding** (Invariant I4) is a security-class requirement. Every AI-output path has a citation post-processor. The SSGS + DQE gold sets verify it.
3. **License gates** (Swiss Ephemeris, PyJHora, Surya, Marker, NLLB, corpus licenses) are harder than they look. Resolve them in S1/S6, not S15. S15 is too late.
4. **NFC normalization of Indic text** must happen at ingest *and* at query. A missed normalization pass is invisible until the user can't find their own passage.
5. **Director sign-off on R4/R5/R6/R7 and the goldens that gate them** is not ceremonial. Invariant I8 is what distinguishes this product from a fluent but shallow corpus reader.

If every module reaches `INTEGRATED` in `STATE.md`, every gate in Part 11 is signed, and every rule in Part 0 was honored through the 15 sprints, then GyanGanj ships to its intended users as the offline, trustworthy, scholarly platform that both V3 and V4 source documents aspired to but neither fully specified.

Nothing in this document is optional. Everything is enforceable. Skipping is engineered out.

---

**Document status:** AUTHORITATIVE · LOCKED · ENFORCEABLE
**Amendment register:** AMD-001 through AMD-014 (see Appendix F)
**Amendment history:** AMD-001–006 (gap closures) · AMD-007 (Portable Python) · AMD-008 (Sanskrit Lemmatization) · AMD-009 (Governor ESM) · AMD-010 (Jyotish constants) · AMD-011 (Role Dashboard) · AMD-012 (.gsdata format) · AMD-013 (Final Build sub-modules + Zod contracts) · **AMD-014 (New Independent App: Part 1 rewrite, 11 new modules F8/L7/L8/L9/P7/P8/P9/P1.1/P2.1/P3.1/L5.1, E4 demoted, G11 added, platform shell spec)** · SE-1–SE-4 · Part 0.7 (Agent Role Registry)
**Files:** `docs/GyanGanj_TES.md` · `docs/GyanGanj_TES.docx` (single master document — MD and DOCX are identical in content)

---

# APPENDIX F — AMENDMENT REGISTER

> *All fourteen amendments are incorporated inline throughout this document. This appendix
> is a reference summary only. Each entry gives the amendment ID, the sprint it was
> ratified, its category, and a one-line description of what it added.*

| AMD | Ratified | Category | Description |
|---|---|---|---|
| AMD-001 | S0 | Model acquisition | Defined three model install patterns (bundled / Ollama-pulled / Model Pack), signed Model Pack Manifest schema (§5.4), and per-model provenance tracking |
| AMD-002 | S0 | Fonts & rendering | Bundled Noto Indic font set, HarfBuzz shaping verification, CSS @font-face declarations, visual regression fixtures VR-DEV-01 through VR-WIN10 |
| AMD-003 | S0 | i18n | i18next infrastructure scaffolded; English-only at v1.0; Hindi and Tamil targeted for v1.1; no-hardcoded-strings CI lint |
| AMD-004 | S0 | Crash reporting | Manual-monitoring staged rollout (private beta → Stage 1 → Stage 2 → Stage 3); local crash NDJSON log; user-initiated GitHub issue share; startup-crash-counter for Safe Mode |
| AMD-005 | S0 | Performance | Three-tier (Tier A/B/C) performance budget table; Tier A UX patience policies; ERR_LLM_TIMEOUT; overnight auto-prompt |
| AMD-006 | S0 | Gap closure (bundle) | Safe-mode boot on crash loop; Corpus QA job + corpus_qa_results table; StudyDossier Zod schema; backup passphrase "no recovery" policy; §10.11 DPDP/GDPR personal data compliance |
| AMD-007 | S0 | Portable Python | python-build-standalone bundled in extraResources; getPythonPath() function; CI wheel-build; Semgrep sidecar-python-path rule; startup SHA256SUMS integrity check |
| AMD-008 | S0 | Sanskrit recall | Morphological stemming engine (LemmatizeResponse); LexGold golden dataset (200 inflected-form pairs); R2 text_lemma parallel BM25 lane; recall@10 ≥ 0.80 threshold |
| AMD-009 | S0 | Governor ESM | Essential Service Minimum policy — BM25 + reader + SQLite + audit log always on, even in Governor red state; chaos test scenario 10 |
| AMD-010 | S0 | Jyotish constants | jyotish_charts stores ayanamsa_name, ayanamsa_value_deg, node_type, sunrise_def, se_version, pyjhora_version per chart; 8 supported ayanamsas; version-drift warning |
| AMD-011 | S0 | Role Dashboard | role_events table; LEDGER.md watcher; P4 Role Dashboard panels (Agent Status Row, Open Blocks, Decisions, Gate Map); GET /v2/role-dashboard/status |
| AMD-012 | S0 | Personal data portability | .gsdata bundle format; HMAC-SHA256 signature; AES-256-GCM encryption option; export/import flows; three merge policies; GSDATA_TAMPERED error |
| AMD-013 | S0 | Final connective tissue | Seven sub-modules (F1.1 runtime probe, P5.1 system readiness, R2.1 stemming, R2.2 multi-script expansion, P4.1 Governor UI, P4.2 sidecar heartbeat, L4.1 personal data portability); three Zod contract files (sidecar-health.ts, personal-data.ts, sanskrit-nlp.ts); gates G2/G3/G8/G10 updated; S0 LEDGER entry |
| AMD-014 | S0 | New independent app | Part 1 completely rewritten as standalone product requirements; E4 demoted to post-launch; 11 new modules (F8 auto-backup, L7 corpus stats, L8 corpus discovery, L9 study collections, P7 keyboard shortcuts, P8 theme engine, P9 offline docs, P1.1 annotation manager, P2.1 saved search, P3.1 citation export, L5.1 data dir migration); platform shell spec (macOS/Windows/Linux); G11 Application Completeness gate added |

**Amendment quorum for all AMD-001 through AMD-014:** Product Owner (AGENT-PO) · Scrum Master (AGENT-SM) · Tech Lead · Director of AI Modelling & Sacred Text Analyst (AGENT-DIRECTOR) · Security Lead · Release Engineer. All six approved each amendment.

**Next amendment:** AMD-015 and beyond follow the procedure in §0.6. All future amendments are appended to this table.

