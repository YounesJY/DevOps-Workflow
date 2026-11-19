---
name: Course to Notes
description: Turn a long course video, lecture series, or book into a documentation repository. Covers transcript acquisition with or without captions, chapter mapping, one Markdown document per session, navigation hubs, verify notes, and link checks.
---

# Course to Notes

Use this skill when the task is to build or extend a documentation repo from long-form source material: a course video, a lecture series, a conference track, or a book.

If the repository contains `PLAYBOOK.md` at its root, read it first. It is the canonical method, and it wins over the summary below.

## Hard rules

1. One document per session or chapter. Never batch-convert.
2. Publish in English. Keep the source-language transcript under `raw/`, unlinked from published pages.
3. Never invent a command, flag, number, or product name. Label reconstructed commands. Flag uncertainty with `> ⚠️ Verify:`.
4. Links may only point at files that exist. Check after every document.
5. Plain Markdown only: no wikilinks, no callout blocks, no HTML. It must render in Obsidian, GitHub, and MarkText.
6. Follow existing repository conventions over any template. Record deviations in `AGENTS.md`.

## Workflow

**Inspect before writing.** Probe the source for duration, chapter markers, and captions. Inspect the repo for frontmatter fields, naming, and navigation patterns. Report findings, then continue.

**Get a transcript.** With captions: download, strip markup, collapse rolling duplicates. Without captions: extract 16 kHz mono audio, run Whisper with the correct language flag, chunked and detached, then poll the output directory. Produce `.vtt`, timestamped `.txt`, and `segments.json`. Before writing, list the ASR glossary: recurring mangled terms and their correct spelling.

**Map chapters.** Start, end, title, one line of content. Use the video's markers when present; otherwise infer from topic shifts and confirm the map with the user.

**Write one document per turn.** Read the whole slice first. Outline by question, not by timeline. Use a stable section anatomy: lead answer, comparison table, tagged code fence, caveat, `---`, then `## 📌 Summary`. End with a `## Related` block of two or three links that say why.

**Verify.** Check technical claims against the maintainer's repo, official documentation, or the version actually in use. Never silently modernise: show what the source said and what is true now.

**Gate.** Run `python3 scripts/check-docs.py` (if present) and fix every error. Confirm the new document is linked from the track hub and from its neighbour's Previous/Next line.

## Navigation contract

Frontmatter: `title`, `aliases`, `track`, `session` (quoted time range), `source`, `tags`.

Under the H1, one navigation line: track hub, Previous, Next. First document has no Previous, last has no Next, and a forward link is added only when the target exists.

One hub per track: a table of sessions with `Done` / `Next` / `Planned`. Unwritten sessions stay unlinked.

Root index: what the repo is, a table of tracks, how the material was made, and an optional Dataview block. Nothing essential may depend on Dataview.

## Subagents and background jobs

Background jobs for anything over a couple of minutes: transcription, audio extraction, model downloads, repo-wide checks. Start detached, log to a file, poll artifacts.

Subagents only for parallel, bounded, read-only work: verifying a batch of claims, slicing a huge transcript, auditing links and frontmatter. Never for writing the documents: voice drifts and the result reads like a patchwork.

## End of turn

Report four things: what was produced, what was verified, what is uncertain, and what comes next. Then stop. Do not start the next document in the same turn.
