# Permission model

A profile or skill describes what an agent may need; it never grants access. Authorization is supplied by the active runtime, connector, repository, user, or approval workflow.

## Scope levels

- `read`: inspect named sources or workspace paths.
- `write`: modify named workspace paths.
- `execute`: run bounded commands or tests.
- `external-read`: read a named external service.
- `external-write`: change a named external service; requires exact target and user authorization.
- `publish`: create public artifacts; requires explicit approval.

Credentials stay outside registries and knowledge bases. Fail closed on unknown target, wildcard scope, missing identity, expired approval, or tool mismatch. Record requested scope, granted scope, and denial reason in the evidence report.
