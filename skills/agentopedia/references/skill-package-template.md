# Skill package template

A skill package is a directory `skills/<name>/` containing `SKILL.md` and optional `references/`.

```markdown
---
name: <kebab-case-name>          # must match the registry id suffix
description: <what it does, when to use it, when not to>   # this is the discovery surface
---

# <Title>

<One sentence on the standard this skill holds.>

## Inputs
## Procedure
## Quality standards
## Security
## Troubleshooting
## References
```

## Progressive disclosure

| Level | Content | Loaded |
|---|---|---|
| 1 | frontmatter `name` + `description` | always, for discovery |
| 2 | `SKILL.md` body | when the skill is selected |
| 3 | `references/*.md`, linked source records | only when the task needs them |

## Rules

- The `description` is the only thing a router sees before loading. Make it say *when* to use the skill.
- Keep `SKILL.md` under ~150 lines. Move detail to `references/`.
- Every command in the skill must be one you have run.
- State the security boundary explicitly. A skill never grants permission.
- Register the package in `agentopedia/SKILL-REGISTRY.json` with its `path` and `source_ids`.
