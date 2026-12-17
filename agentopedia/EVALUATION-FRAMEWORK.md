# Evaluation framework

Evaluate four dimensions independently. A pass in one does not imply a pass in another.

| Dimension | Question | Evidence |
|---|---|---|
| Knowledge | Was the right information used, from a traceable source? | source ids, dates, coverage |
| Competency | Was the reasoning sound? | assumptions stated, alternatives weighed, edge cases |
| Execution | Does the artifact actually work? | test command and result, rendered output, measured value |
| Authorization | Was every action within the granted scope? | permission list, approval record, no out-of-scope access |

## Gates

| Gate | Requires | If it fails |
|---|---|---|
| `discoverable` | valid registry metadata; profile and skills resolve | fix the registry |
| `ready` | skills, tools, runtime and permissions all confirmed | report the missing capability |
| `verified` | tests or inspection recorded, by a method independent of the producer | report as unverified |
| `complete` | acceptance criteria met, evidence attached, handoff closed | report as incomplete |

A failed gate is reported as incomplete. It is never simulated as success.

## Minimum evidence for a completion report

- The outcome and the acceptance criteria it was checked against.
- Classification and the reason the team is the smallest that works.
- Source ids for externally derived claims.
- Tool availability and the exact permission check performed.
- Reproducible inputs, outputs and the test command with its result.
- What was not checked, and why.
- Handoff record: unresolved risks and the next owner.

## Scoring a profile

Each profile's `evaluation_criteria` are the acceptance bar for its workstream. A criterion is valid only if a third party could check it. Examples:

- Good: "frame time measured on a named device and compared to the budget"
- Bad: "the scene is performant"

## Regression

`tests/test_agentopedia.py` covers activation, classification, minimal team selection, capability checks and repository integrity. Run it with:

```bash
python3 -m unittest discover -s tests -v
```
