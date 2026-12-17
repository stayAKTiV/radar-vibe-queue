---
name: security-assessment
description: Threat model and assess an authorized target with reproducible findings. Use for security audits, threat models, vulnerability review and OWASP-based checks within a scope the owner has authorized.
---

# Security Assessment

Stay inside the authorized scope. A finding without reproduction steps is a rumour.

## Inputs

- The authorized target and scope (hosts, paths, accounts, time window).
- Rules of engagement: what is out of bounds, and who to contact.
- The system description or repository.

## Procedure

1. **Write the scope down.** In scope, out of scope, permitted techniques, and the authorization source. If the scope is unclear, stop and ask.
2. **Threat model.** Assets, actors, trust boundaries, entry points. Use a simple data-flow sketch.
3. **Review the attack surface.** Authentication, authorization (especially object-level), input handling, session management, secrets, dependencies, cloud configuration.
4. **Reproduce each finding.** Minimal steps, observed result, expected result. Rate severity with a rationale (impact × likelihood).
5. **Recommend the fix.** Specific, minimal, and testable.
6. **Verify fixes** where the owner asks, using the same reproduction.
7. **Report.** Scope, method, findings by severity, what was not tested, and the authorization record.

## Quality standards

- Every finding has reproduction steps and a severity rationale.
- No out-of-scope access performed.
- No data exfiltrated or retained beyond what the finding requires.
- Untested areas listed explicitly.

## Security

- Never test a system you have not been authorized to test.
- Do not retain credentials, personal data or customer records found during testing.
- Report a critical finding to the owner before writing it into a shared artifact.

## References

`source.owasp-top10`, `source.owasp-asvs`, `source.owasp-api`, `source.owasp-cheatsheets`, `source.nist-ssdf`, `source.nist-csf`.
