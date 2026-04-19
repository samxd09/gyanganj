# AMD-015 Draft

This draft is designed to be reviewable under the TES amendment process.
It separates:

- `Current facts`: items verified from the current TES or primary-source licensing material.
- `Proposed amendment text`: the only text intended for an `AMENDMENT:` PR body.

It intentionally does not treat the attached `amd-015-notes.py`, `FROZEN_STACK.json`,
or `LICENSE` files as authoritative on their own.

## Current Facts

These items are verified and should not be presented as amendment proposals:

1. The current authoritative TES is `/Users/sam/Downloads/GyanGanj_TES_1.md`.
2. AMD-013 contract bodies are already embedded in the updated TES under `§0.8.2` to `§0.8.4`.
3. The current TES freezes model acquisition patterns as follows:
   - `qwen3:*` and `nomic-embed-text-v2-moe` are Pattern `B` / Ollama.
   - `bge-m3`, `bge-reranker-v2-m3`, `jina-reranker-v2-base-multilingual`, and `IndicTrans2-*` are Pattern `C` / Model Pack.
4. The attached draft `FROZEN_STACK.json` is not yet TES-compliant because it omits the core package/runtime dependency matrix and assigns some model patterns differently from the TES.
5. The attached `fetch_models.py` is a useful starting point, but it does not currently satisfy the claim that it can fill all frozen-stack SHA-256 values automatically.
6. The attached `L5.2 Remote Resource Connector` proposal is a scope addition. It is not current TES behavior and should only enter the spec through a separate approved amendment.
7. Swiss Ephemeris official licensing is dual-path: AGPL or Professional license.
   - Official source: [Astrodienst Swiss Ephemeris](https://www.astro.com/swisseph/sweph_r.htm)
8. GNU guidance does not support treating a broad non-commercial restriction as a settled AGPL section 7 add-on without legal review.
   - Official sources: [GNU GPL FAQ](https://www.gnu.org/licenses/gpl-faq.en.html), [GNU AGPL v3](https://www.gnu.org/licenses/agpl.en.html)

## Recommended Amendment Scope

Keep `AMD-015` narrow and evidence-backed:

- Clarify the launch license posture for an AGPL-compatible GyanGanj distribution.
- Clarify what evidence closes the Swiss Ephemeris and PyJHora license gates.
- Clarify how `NLLB-200` may be shipped, if at all, under the selected project license.

Do not include in `AMD-015`:

- `L5.2 Remote Resource Connector`
- changes to frozen model install patterns
- acceptance of the attached non-commercial rider as a resolved legal posture
- implementation tasks like repo creation, Apple Developer enrollment, or Azure signing setup

## Draft PR Body

```md
AMENDMENT: Clarify launch license posture and third-party license gates for AGPL-compatible distribution
Area: spec|stack
Clauses affected: §3.4, F1 DoR, P6b license gate, D5 license gate

PROPOSED NEW TEXT:

1. Replace the `Swiss Ephemeris` row in `§3.4 License posture (hard decisions)` with:

| Dependency | License | Decision | Action gate |
|---|---|---|---|
| **Swiss Ephemeris** | AGPL **or** SE Professional (paid) | If GyanGanj ships under an AGPL-compatible project license, the AGPL path is permitted and SE Professional purchase is not required. If GyanGanj ships under any non-AGPL-compatible distribution model, SE Professional is required before distribution or public service activation. | F1 gate — commit either: (a) project-license decision proving AGPL-compatible distribution, or (b) SE Professional receipt in `docs/licenses/` |

2. Replace the `PyJHora` row in `§3.4 License posture (hard decisions)` with:

| Dependency | License | Decision | Action gate |
|---|---|---|---|
| **PyJHora** | AGPL | If GyanGanj ships under an AGPL-compatible project license, PyJHora may be used directly. If GyanGanj ships under any non-AGPL-compatible distribution model, the required subset must be reimplemented or replaced before P6b ships. | P6b gate — commit either: (a) project-license decision proving AGPL-compatible distribution, or (b) reimplementation/replacement ticket closure evidence |

3. Replace the `NLLB-200` row in `§3.4 License posture (hard decisions)` with:

| Dependency | License | Decision | Action gate |
|---|---|---|---|
| **NLLB-200** | CC-BY-NC-4.0 | NLLB-200 must not be treated as an unrestricted core dependency. It may ship only when the project license and product distribution terms are compatible with its non-commercial restriction, and the decision is explicitly logged. Otherwise it remains optional user-installed or is replaced with a permissive alternative such as MADLAD-400. | D5 gate — license decision logged in `docs/licenses/` before shipping |

4. Add the following F1 DoR bullet after the existing license-related DoR items:

- [ ] Project license decision committed in `docs/licenses/` with explicit compatibility analysis for Swiss Ephemeris, PyJHora, and NLLB-200.

5. Add the following note to the P6b module text:

**License gate clarification:** P6b does not require Swiss Ephemeris Professional if the project is distributed under an AGPL-compatible license and the decision record is committed. The gate requires evidence of the chosen path, not a purchase receipt in all cases.

6. Add the following note to the D5 module text:

**License gate clarification:** NLLB-200 is never assumed safe by default. The gate requires an explicit project-license compatibility decision and may restrict NLLB-200 to optional or user-installed status.

RATIONALE:

The current TES mixes two separate concerns:

- the legal compatibility of AGPL-path dependencies with the project license
- the operational evidence required to close launch gates

That ambiguity creates avoidable Rule 1 blockers. Swiss Ephemeris official documentation states that developers may choose either the AGPL path or the Professional license path before distribution or public service activation. PyJHora follows the same open-source compatibility logic. NLLB-200 remains a separate non-commercial dependency decision and should be made explicitly rather than implied by unrelated project notes.

This amendment does not relax license diligence. It makes the gate evidence precise:
the project must either prove an AGPL-compatible distribution path or acquire/reimplement as required.

RISK ASSESSMENT:

Technical:
- Low. No runtime or architecture changes.

Scholarly:
- None. No effect on doctrinal quality, golden datasets, or topic ontology.

Licensing:
- Medium. The amendment clarifies gate logic around third-party licensing and therefore must be reviewed carefully by Product, Security, and Release stakeholders. It reduces ambiguity but should still be validated against the final chosen project license text.

Operational:
- Low to medium. This may unblock F1 and later P6b/D5 planning, but only if the supporting decision records are actually committed.

ROLLBACK PLAN:

If quorum concludes that the AGPL-compatible path is not acceptable for launch, revert this amendment and restore the stricter gate wording. Then require SE Professional purchase and either reimplementation or removal of AGPL/non-commercial-conflicted dependencies before the affected modules proceed.

DOWNSTREAM IMPACT:
Modules requiring re-gating: F1, D5, P6b

Required approvals (Amendment Quorum):
[ ] Product Owner
[ ] Scrum Master
[ ] Tech Lead
[ ] Director of AI Modelling & Sacred Text Analyst
[ ] Security Lead
[ ] Release Engineer
```

## Notes For Reviewers

1. This draft deliberately leaves the project license text itself out of scope.
2. If the team wants to pursue `AGPL-3.0-only WITH non-commercial-rider`, that should be treated as a separate legal-review item, not silently folded into `AMD-015`.
3. If the team wants remote inference or cloud/VPS support, that should be proposed in a separate amendment after the licensing posture is settled.
