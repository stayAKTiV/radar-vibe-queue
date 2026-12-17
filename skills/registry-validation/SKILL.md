---
name: registry-validation
description: Validate structured registries, JSON schemas, cross-references and source metadata. Use when adding or changing entries in a registry, schema or manifest and you need to prove the data is consistent.
---

# Registry and Schema Validation

A registry is only useful if a broken entry fails loudly. Validate structure, references and semantics separately.

## Inputs

- The registry files and their schemas.
- The validator command, if one exists.

## Procedure

1. **Run the existing validator first.** Record the exact command and its output.
2. **Check structure.** Required fields, types, enums, patterns, no unexpected fields.
3. **Check uniqueness.** Duplicate ids are an error, not a warning.
4. **Check references.** Every id referenced by another record must exist; no self-references; no cycles in `requires`.
5. **Check semantics.** Capability declared by a tool must match what the profile asks for; permission targets must be explicit (no wildcards); evaluation criteria must be checkable.
6. **Check the human-readable side.** Generated docs and indexes must mention every record.
7. **Report.** What passed, what failed, and what the validator does not cover.

## Quality standards

- The validator is dependency-free where possible so it runs anywhere.
- Failures name the record id and the field.
- Tests cover both a valid fixture and a deliberately broken one.

## Security

- Validators must not fetch arbitrary URLs by default; network checks are opt-in.

## References

`source.json-schema`, `source.rfc8259`.
