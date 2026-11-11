# incident-report-spec

Open specification for **citizen reports of environmental incidents** (for example felling of protected trees or illegal waste dumping) with **verifiable evidence** and a declared **competent authority**.

The goal is interoperability: any reporting tool, municipal system or NGO can produce, exchange and verify compatible reports. The reference implementation is [civic-evidence](https://github.com/civic-evidence/engine).

> Status: **v0.1.0-draft**. Breaking changes are possible until v1.0.0.

## Contents

| Path | Content |
|---|---|
| `spec/incident-report.md` | Normative specification |
| `schemas/incident-report.schema.json` | JSON Schema (draft 2020-12) of the core report |
| `schemas/profiles/` | Incident profiles: `urban-trees`, `waste-dumping` |
| `examples/` | Synthetic example reports (no real data) |
| `docs/open311-mapping.md` | Mapping to Open311 GeoReport v2 |

## Design principles

1. **Public and private parts are separate.** The report schema contains no personal data. Reporter identity lives only in the private dossier.
2. **Evidence is verifiable offline.** Every photo and the report itself are referenced by SHA-256 hash; the package can carry an RFC 3161 timestamp token.
3. **Location is GeoJSON** (RFC 7946) with declared accuracy.
4. **Jurisdiction is explicit.** Country (ISO 3166-1), local administrative unit code and the authorities that received the report.
5. **Profiles extend, never redefine**, the core report.

## Validation

```
pip install jsonschema referencing
python tools/validate.py
```

## Use of generative AI

In November 2026, before publication, a large language model coding assistant (Claude by Anthropic, through Claude Code) was used extensively in this repository to draft the specification, the JSON Schemas, the profiles, the examples and the validator. The maintainers are responsible for the result and review the changes.

Rules for new contributions are in [CONTRIBUTING.md](CONTRIBUTING.md#generative-ai).

## License

Specification text: [CC-BY-4.0](LICENSES/CC-BY-4.0.txt). Schemas and examples: [CC0-1.0](LICENSES/CC0-1.0.txt), so they can be embedded anywhere. Tooling: [EUPL-1.2](LICENSE).
