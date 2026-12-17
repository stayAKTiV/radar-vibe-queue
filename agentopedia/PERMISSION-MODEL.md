# Permission model

A profile or skill describes what an agent may **need**. It never grants access. Authorization is supplied by the active runtime, the connector, the repository, the user, or an approval workflow.

## Scope levels

| Scope | Meaning | Approval |
|---|---|---|
| `read` | inspect named sources or workspace paths | runtime |
| `write` | modify named workspace paths | runtime |
| `execute` | run bounded commands or tests | runtime |
| `external-read` | read a named external service | runtime |
| `external-write` | change a named external service | exact target + owner |
| `publish` | create a public artifact | explicit owner approval |

## Rules

- **Fail closed** on an unknown target, a wildcard scope, a missing identity, an expired approval, or a tool that does not match the declared capability.
- **Exact target.** "the database" is not a target; "the `orders` table in the staging database" is.
- **Separate checks.** Tool availability and authorization are checked independently. A connected tool is not a permission.
- **Record the decision.** The evidence report states the requested scope, the granted scope, and any denial with its reason.
- **Credentials stay out.** Never in a registry, a knowledge base, a prompt, a log or an artifact. A record may name where a secret lives, never its value.
- **Least privilege.** Request the narrowest scope that completes the workstream.

## Where permissions come from

| Source | Grants |
|---|---|
| The active platform's system/developer instructions | the outer boundary |
| The user's explicit request | the task scope |
| A connector's OAuth grant | the connector's scopes |
| An approval workflow | the specific action approved |
| This repository | **nothing** |

## Denial handling

When a check fails: stop that action, report which check failed and what would unblock it, and continue with any workstream that is not blocked. Do not retry a denied action through another tool.
