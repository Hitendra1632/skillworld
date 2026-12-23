# Literature review

Find real papers on your question, compare them in one table and get a review where every claim points to a source.

**For:** researcher · **Time:** 60 min · **Needs:** code execution, web access

## Steps

1. **paper-lookup** (K-Dense-AI): Search scholarly databases and record every query.
2. **literature-review** (K-Dense-AI): Choose the papers that answer the question and write the reference file.
3. **literature-review** (K-Dense-AI): Lay the papers side by side.
4. **scholar-evaluation** (K-Dense-AI): Judge how strong the evidence is for each theme.
5. **research-paper-writing** (Master-cai): Write the review by theme, not paper by paper.

## Works better connected (optional)

- **Zotero export**: Starts from the papers you already trust and avoids repeats. Without it: Searches the open scholarly databases from your question.
- **Google Scholar alerts export**: Includes the new papers your alerts have found. Without it: Relies on its own database searches.
- **Your PDFs folder**: Reads the full papers, not just the summaries. Without it: Works from abstracts and says which papers you should read in full.

## Done when

Every check must hold before the job counts as done:

- `enough-papers`: references.bib holds at least 15 entries with different DOIs or URLs, or review.md starts with 'Shortfall:' and gives the real number. Check it by: count @ entries and unique doi/url fields
- `links-resolve`: Every DOI or URL in references.bib resolves. Check it by: curl -sI https://doi.org/<doi> returns a 3xx or 200 (or the URL returns 200) for every entry
- `metadata-matches`: The title of every entry with a DOI matches the title registered for that DOI. Check it by: fetch https://api.crossref.org/works/<doi> and compare titles ignoring case, punctuation and markup; Crossref keeps a subtitle in a separate 'subtitle' field, so 'title' or 'title' plus 'subtitle' both count
- `table-complete`: synthesis-table.md has exactly one row for every key in references.bib and states how much of each paper was read. Check it by: compare the set of keys in both files and check the read column is filled
- `claims-cited`: Every sentence under a theme heading in review.md cites at least one key, and every cited key exists in references.bib. Check it by: split theme sections into sentences and check each for [@key]; compare keys
- `bibtex-parses`: references.bib has balanced braces, unique keys, and author, title and year in every entry. Check it by: a short script that parses the entries
- `search-recorded`: search-log.md lists at least one database, its exact query, the date and the number of results. Check it by: read search-log.md

## Try it

> Run the review-the-literature autopilot on: <my question>
