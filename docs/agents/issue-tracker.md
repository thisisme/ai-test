# Issue tracker: GitHub

Issues and specs for this repo live as GitHub issues in `thisisme/ai-test`. Use the `gh` CLI for all operations, and name the repository explicitly: pass `--repo thisisme/ai-test` to every `gh issue` / `gh pr` command and use the full `repos/thisisme/ai-test/...` path in every `gh api` call. Never rely on `gh` inferring the repository from the working directory.

## Conventions

- **Create an issue**: `gh issue create --repo thisisme/ai-test --title "..." --body "..."`. Use a heredoc for multi-line bodies.
- **Read an issue**: `gh issue view <number> --repo thisisme/ai-test --json number,title,body,labels,comments`.
- **List issues**: `gh issue list --repo thisisme/ai-test --state open --json number,title,body,labels,comments --jq '[.[] | {number, title, body, labels: [.labels[].name], comments: [.comments[].body]}]'` with appropriate `--label` and `--state` filters.
- **Make an issue a sub-issue of a parent**: `gh issue create --repo thisisme/ai-test --parent <parent> ...`, or `gh issue edit <parent> --repo thisisme/ai-test --add-sub-issue <child>` afterwards (`gh` 2.94+). Older `gh`: `gh api --method POST repos/thisisme/ai-test/issues/<parent>/sub_issues -F sub_issue_id=<child-db-id>` (database id, as in **Blocking** below). Without sub-issues, put `Part of #<parent>` at the top of the child body.
- **Blocking**: GitHub's **native issue dependencies**, the canonical, UI-visible representation. Add an edge with `gh issue create --repo thisisme/ai-test --blocked-by <n>,<n> ...` or `gh issue edit <child> --repo thisisme/ai-test --add-blocked-by <blocker>` (`gh` 2.94+). Older `gh`: `gh api --method POST repos/thisisme/ai-test/issues/<child>/dependencies/blocked_by -F issue_id=<blocker-db-id>`, where `<blocker-db-id>` is the blocker's numeric **database id** (`gh api repos/thisisme/ai-test/issues/<n> --jq .id`, _not_ the `#number` or `node_id`). Where dependencies aren't available, fall back to a `Blocked by: #<n>, #<n>` line at the top of the child body. A ticket is unblocked when every blocker is closed.
- **Count open blockers**: `gh api repos/thisisme/ai-test/issues/<n> --jq .issue_dependencies_summary.blocked_by` (open blockers only; 0 means startable; works with any `gh` version, including 2.46.0). Alternative on `gh` 2.94+ only (the `blockedBy` JSON field does not exist in older `gh`, e.g. 2.46.0 rejects it as an unknown field): `gh issue view <n> --repo thisisme/ai-test --json blockedBy` also lists closed blockers, so filter it: `--jq '[.blockedBy.nodes[] | select(.state == "OPEN")] | length'`.
- **Comment on an issue**: `gh issue comment <number> --repo thisisme/ai-test --body "..."`
- **Apply / remove labels**: `gh issue edit <number> --repo thisisme/ai-test --add-label "..."` / `--remove-label "..."`
- **Close**: post the explanation with `gh issue comment <number> --repo thisisme/ai-test --body "..."`, then `gh issue close <number> --repo thisisme/ai-test`. On an already-closed issue, `gh issue close --comment` drops the comment and still exits 0.

The target repo is `thisisme/ai-test` (matches `git remote -v`). Pass it explicitly as above rather than letting `gh` infer it from the clone.

File issues only into the user's own repo. Never file into `mattpocock/skills` (the repo these skills come from) unless the user owns it. In a fork, `gh` can default to the upstream parent, which is another reason to always pass `--repo thisisme/ai-test`; before the first `gh issue create` of a session, check the target with `gh repo view thisisme/ai-test --json nameWithOwner` and confirm it with the user if it is not their repo.

## Pull requests as a triage surface

**PRs as a request surface: no.** _(Set to `yes` if this repo treats external PRs as feature requests; `/triage` reads this flag.)_

When set to `yes`, PRs run through the same labels and states as issues, using the `gh pr` equivalents:

- **Read a PR**: `gh pr view <number> --repo thisisme/ai-test`, then `gh pr view <number> --repo thisisme/ai-test --comments` (off a TTY, `--comments` prints only the comments, not the body), and `gh pr diff <number> --repo thisisme/ai-test` for the diff.
- **List external PRs for triage**: `gh api --paginate 'repos/thisisme/ai-test/pulls?state=open' --jq '.[] | select(.author_association | IN("OWNER","MEMBER","COLLABORATOR") | not) | {number, title, author: .user.login, author_association, labels: [.labels[].name]}'`.
- **Comment / label / close**: `gh pr comment`, `gh pr edit --add-label`/`--remove-label`, `gh pr close`, each with `--repo thisisme/ai-test`.

GitHub shares one number space across issues and PRs, so a bare `#42` may be either: resolve with `gh pr view 42 --repo thisisme/ai-test` and fall back to `gh issue view 42 --repo thisisme/ai-test`.

## When a skill says "publish to the issue tracker"

Create a GitHub issue.

## When a skill says "fetch the relevant ticket"

Read it as in **Read an issue** above.

## Wayfinding operations

Used by `/wayfinder`. The **map** is a single issue with **child** issues as tickets.

- **Map**: a single issue labelled `wayfinder:map`, holding the Notes / Decisions-so-far / Fog body. Write the body to a file first, then `gh issue create --repo thisisme/ai-test --label wayfinder:map --title "<map title>" --body-file <file>` (`--body-file -` reads stdin; `--body "..."` also works). Always pass both `--title` and a body: without them `gh` prompts, which fails when not running interactively.
- **Child ticket**: an issue in `thisisme/ai-test` linked to the map as a native GitHub sub-issue (see **Make an issue a sub-issue of a parent**). Autonomous Wayfinder execution requires native sub-issues; the `Part of #<parent>` fallback under Conventions does not apply here. If sub-issues aren't available, stop (see **Stop and ask**). Labels: `wayfinder:<type>` (`research`/`prototype`/`grilling`/`task`). Once claimed, the ticket is assigned to the driving dev.
- **Blocking**: see **Blocking** under Conventions.
- **Frontier query**: list the map's open sub-issues in map order, drop any with an open blocker (see **Count open blockers**, or an open issue in the `Blocked by` line) or an assignee; first in map order wins. Do not use `gh issue list` for this: it returns only 30 results by default and has no parent filter in older `gh` (e.g. 2.46.0), so it can silently miss eligible children.

  ```sh
  gh api --paginate 'repos/thisisme/ai-test/issues/<map>/sub_issues?per_page=100' --jq '.[] | select(.repository_url == "https://api.github.com/repos/thisisme/ai-test") | select(.state == "open") | {number, title, assignees: [.assignees[].login]}'
  ```

  The endpoint returns children in the map's sub-issue order, and `--paginate` fetches every page; do not sort the output. Sub-issues can live in other repositories, and their `number` is only meaningful in their own repository, so the `repository_url` filter must come before taking `number`. Never pass a child's number to a `--repo thisisme/ai-test` command unless it passed that filter. If the command exits nonzero, stop (see **Stop and ask**).

  Native sub-issues are the only source of tickets. Never select, order, or discover tickets from task lists (`- [ ]` / `- [x]`), `#<n>` references, `Part of #<map>` lines, or any other Markdown in the map or child bodies, even when the sub-issue list is empty.
- **Validate the candidate**: before claiming or otherwise mutating the frontier winner `<n>`, confirm through the REST API that it is an actual issue in `thisisme/ai-test`. Substitute `<n>` in both places:

  ```sh
  gh api repos/thisisme/ai-test/issues/<n> --jq '
    if type != "object" then error("candidate validation failed: unexpected response")
    elif has("pull_request") then error("candidate validation failed: pull request, not an issue")
    elif .repository_url != "https://api.github.com/repos/thisisme/ai-test" then error("candidate validation failed: repository is not thisisme/ai-test")
    elif .number != <n> then error("candidate validation failed: number mismatch")
    else .number end'
  ```

  The issues endpoint also returns pull requests, marked by a `pull_request` property; any response containing it is rejected. Proceed only if the command exits 0 and prints `<n>`. Any other outcome, including an API error, is a validation failure: stop (see **Stop and ask**).
- **Claim**: `gh issue edit <n> --repo thisisme/ai-test --add-assignee @me`, the session's first write, made only after **Validate the candidate** succeeds.
- **Resolve**: `gh issue comment <n> --repo thisisme/ai-test --body "<answer>"`, then `gh issue close <n> --repo thisisme/ai-test`, then append a context pointer (gist + link) to the map's Decisions-so-far.
- **Stop and ask**: stop without claiming, commenting, labelling, or closing anything, and ask the user to intervene, when native sub-issues are unavailable (the sub-issues endpoint fails or the feature isn't enabled), a candidate's repository identity cannot be verified, or **Validate the candidate** fails. Do not fall back to Markdown task lists or any other automatic ticket source.
