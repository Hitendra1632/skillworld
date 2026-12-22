# Search log

Run on 2026-12-22.

| Database | Query | Results used |
|---|---|---|
| OpenAlex (works by DOI) | lookups of candidate DOIs on testing and retrieval practice, e.g. `api.openalex.org/works/doi:10.1126/science.1152408` | 17 kept |
| Crossref / doi.org | BibTeX and registered title for each kept DOI | 17 of 17 |

Number of results: 17 included. This example did not run keyword searches: the candidate DOIs came from the assistant's knowledge and were then checked. A real run records each keyword query and its result count.

## Include
English; compares or reviews practice testing for memory or use of learned material.

## Exclude
- Two well-known items with no abstract in OpenAlex (10.1016/j.jml.2009.11.010, 10.1016/j.tics.2010.09.003): nothing could be read.
- Spacing and interleaving studies: a different question.
