# Research source register template

One record per source in `agentopedia/SOURCE-REGISTRY.json`.

```json
{
  "id": "source.example",
  "title": "Canonical title",
  "author_or_organization": "Publisher",
  "canonical_url": "https://example.org/documentation",
  "direct_pdf_url": null,
  "resource_type": "official-documentation",
  "publication_or_version": "version or date",
  "disciplines": ["software-fullstack"],
  "license_or_redistribution": "link or stated restriction",
  "last_verified": "YYYY-MM-DD",
  "agent_learning_summary": "What an agent learns from this source."
}
```

## Rules

- `direct_pdf_url` is `null` unless the URL itself returned `application/pdf` when checked. Never derive a PDF URL from an HTML page.
- `canonical_url` must be HTTPS and must be the publisher's own page.
- `last_verified` is the date the URL was actually requested.
- `agent_learning_summary` says what the agent learns, not what the page is about.
- Record the licence or redistribution restriction. Do not redistribute source text.
- Prefer primary sources: official documentation, standards, papers, first-party data.
