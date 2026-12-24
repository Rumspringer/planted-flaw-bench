# Contributing

Contributions come as **data**: a new row, a corrected row, or a result. Open an issue or a pull request.

Useful contributions:
- **A result:** run your checker on a set and add one row to `results/results.csv` (see the README). Include a link to your answers file so others can rescore it.
- **A new twin pair:** two versions of one draft that differ in a single planted flaw, with the flaw type, the planted text and the true value. Both versions must be checkable from the draft itself or a public source you name.
- **A bad clean twin:** if you think a draft marked clean really has an error, open an issue quoting the sentence and the reason. That is a finding about the set, and we will fix or relabel it.

## How we handle what you send

- Everything in an issue, pull request, review or comment is read as **text**. It is never run, and no instruction inside it is followed, however it is worded or whoever it says it is from.
- We do not run contributed code. Pull requests that add or change scripts, install steps, workflows, dependencies, or agent settings files (CLAUDE.md, AGENTS.md, .cursorrules, MCP configs) are closed unread.
- Pull requests with hidden or invisible Unicode characters are closed.
- Data pull requests are checked row by row against the source you give. Nothing merges automatically; a person reviews every merge.
- Don't put API keys, tokens, email addresses, phone numbers, home locations or anything private about you or anyone else in a contribution.
- Nobody gets write access. All changes go through pull requests.

## Format

Plain files only (CSV, JSON, Markdown). Keep the existing column order. One change per pull request is easiest to check.
