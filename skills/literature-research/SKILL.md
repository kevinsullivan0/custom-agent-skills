---
name: literature-research
description: >
  Conduct flexible scholarly literature research for novelty and prior-art
  checks, recent-method discovery, and tool or dataset discovery. Combine
  OpenAlex citation and metadata search with adaptive keyword, web, and arXiv
  search. Use when investigating a research idea, checking whether work has
  already been done, finding relevant recent papers, or locating practical
  scholarly methods and tools.
---

# Literature Research

Use this skill to build an evidence-backed, task-shaped literature search. The
goal is useful coverage and an honest novelty assessment, not an exhaustive
collection.

## Search strategy

- First identify the question's entities, synonyms, date limits, required
  evidence, and what would count as prior art or a useful method/tool.
- Adapt the search as results clarify terminology. Do not follow a fixed list
  of queries or assume one source is complete.
- Combine ordinary keyword/web search and arXiv search with OpenAlex metadata,
  related-work, and citation-graph search. Use primary papers and official
  project or API pages when making precise claims.
- Search both exact concepts and neighboring formulations: method names,
  problem statements, application domains, implementation terms, and likely
  predecessor or follow-on work.
- Separate direct prior art, adjacent overlap, useful methods/tools, and
  apparently novel gaps. State uncertainty and search limits explicitly.

## OpenAlex

Use the OpenAlex API when structured metadata or citation traversal will reduce
repeated searching. The agent may make a small ad hoc HTTP/Python request when
network access permits; no bundled script is required.

Useful syntax patterns include:

```text
https://api.openalex.org/works?search=quantum%20error%20correction&per-page=25
https://api.openalex.org/works?filter=doi:10.xxxx/a|10.xxxx/b
https://api.openalex.org/works?filter=cites:W123456789|W987654321,publication_year:>2022
https://api.openalex.org/works?filter=concepts.id:C123456789,has_abstract:true
```

Use URL encoding, verify returned IDs and filters, and treat search relevance as
candidate generation rather than proof of relevance. Batch independent IDs or
filters into one request where the API supports it, then inspect and validate
the returned records.

## Quick arXiv title harvests

For a lightweight scan of recent submissions, an ad hoc script can query the
arXiv Atom API and print only titles (and optionally IDs, dates, or authors).
For example, the query for the `quant-ph` category is:

```text
https://export.arxiv.org/api/query?search_query=cat:quant-ph&start=0&max_results=100&sortBy=submittedDate&sortOrder=descending
```

Use `start`/`max_results` for paging, parse the Atom `<entry>` elements, and
filter the returned `published` or `updated` timestamps against “last N days”
in the script. The API does not provide a direct relative-date filter, so make
the date cutoff explicit and record whether the scan uses submission or update
dates. Keep the result set modest and refine the query rather than harvesting a
large unfiltered archive.

When making multiple arXiv API calls, wait at least three seconds between
requests, including paginated calls. Do not parallelize those requests. A
single page is preferable for a quick title scan; if more pages are necessary,
the ad hoc script should enforce the delay even after transient errors and
should stop or back off on rate-limit/server errors. Respect arXiv's API terms
and identify the client with a descriptive User-Agent when practical.

## Efficient execution

Prefer batching independent searches, metadata lookups, and citation queries
into as few tool/model round trips as practical. This reduces latency and
saves model usage, while preserving judgment for interpreting the combined
results. Do not batch so aggressively that distinct hypotheses, date scopes,
or evidence standards become ambiguous.

When possible, collect candidate results first, deduplicate by DOI/OpenAlex ID
or normalized title, then read and compare the strongest candidates. Keep a
small search ledger of queries, sources, dates, and notable misses when the
conclusion depends on search coverage.

## Report

Return concise findings with links and publication dates. For each important
paper, explain the specific relation to the question rather than merely listing
it. Distinguish:

- established direct overlap;
- partial or adjacent overlap;
- recent methods or tools worth using;
- remaining novelty, with the evidence and caveats supporting that assessment.

Do not claim that a search proves nonexistence. Say that no relevant result was
found within the stated search scope, and identify what was searched.
