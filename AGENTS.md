---
title: Agent Instructions
aliases:
  - AGENTS
tags:
  - meta
  - workflow
---

# AGENTS.md

Instructions for an AI agent continuing work in this repository. A human reader wants [PLAYBOOK.md](PLAYBOOK.md); an agent wants this page and that one, in that order.

This file is maintained. If you finish a document and the state below is stale, update it in the same turn. A stale AGENTS.md is worse than none, because the next session trusts it.

---

## 1. What this repository is

English notes from a 10-hour Arabic course on Docker and Kubernetes (Ahmed Sami, January 2022). One Markdown document per chapter, one hub per track, one root index. Source-language material stays in `raw/` and is never published.

The method - transcript acquisition, chapter mapping, document anatomy, verification, navigation - is in [PLAYBOOK.md](PLAYBOOK.md). Read it before the first document of a session.

---

## 2. Hard rules

1. One document per chapter. Never batch-convert.
2. English in the published tree. Arabic stays under `raw/`.
3. Never invent a command, flag, number, or product name. Reconstructed commands are labelled. Uncertain claims get `> ⚠️ Verify:`.
4. Links only to files that exist. A forward link is added when the target exists.
5. Plain Markdown: no wikilinks, no callout blocks, no HTML. It must render in Obsidian, GitHub, and MarkText.
6. Follow the existing format below instead of inventing a new one.
7. Run `python3 scripts/check-docs.py` before reporting. Fix every error.

---

## 3. Current state

As of 2026-11-22.

| Track | Chapter range | Written | Total | Next |
| --- | --- | --- | --- | --- |
| Docker | 00:00:00 - 06:05:38 | 12 | 14 | `docker/13-dockerfile-deep-dive.md` at 04:55:23 |
| Docker Compose | 06:16:10 - 07:04:52 | 0 | 1 | `docker-compose/01-docker-compose.md` at 06:16:10 |
| Swarm | 07:04:52 - 08:36:37 | 0 | 3 | `swarm/01-docker-swarm.md` at 07:04:52 |
| Kubernetes | 08:36:37 - 10:18:41 | 0 | 7 | `kubernetes/01-kubernetes-introduction.md` at 08:36:37 |

Written so far: `docker/01` through `docker/12`, each with a matching English transcript in `raw/docker/en/`.

History is not tracked here. Run `git log --oneline -1` and `git status`; this file goes stale the moment it is committed.

### Open items

- Docs 01-11 still state five corrections in the older verify-note style: 02 (user mode), 03 (founding dates), 04 (`docker` group risk), 06 (`runc`), 10 (`--link`). Converting them to `As taught` / `Current` pairs is optional and was not done yet.
- Nothing in the Compose, Swarm, or Kubernetes tracks has been written beyond the hubs.

### Remaining chapter map

| Track | # | Title | Start |
| --- | --- | --- | --- |
| Docker | 13 | Dockerfile Deep Dive | 04:55:23 |
| Docker | 14 | Image Registries | 06:05:38 |
| Compose | 01 | Docker Compose | 06:16:10 |
| Swarm | 01 | Docker Swarm | 07:04:52 |
| Swarm | 02 | Docker Stack | 08:04:17 |
| Swarm | 03 | Portainer | 08:27:15 |
| Kubernetes | 01 | Kubernetes Introduction | 08:36:37 |
| Kubernetes | 02 | Kubernetes High Level | 08:41:25 |
| Kubernetes | 03 | Minikube | 08:56:10 |
| Kubernetes | 04 | Kubernetes Logical Components | 09:07:56 |
| Kubernetes | 05 | Kubernetes Deployment | 09:23:26 |
| Kubernetes | 06 | Kubernetes in VSCode | 10:01:21 |
| Kubernetes | 07 | Jupyter on Kubernetes | 10:05:52 |

The full transcript ends at 10:18:41.

---

## 4. Commands

Check the whole tree before reporting:

```bash
python3 scripts/check-docs.py
```

Reuse this workflow in a new repository:

```bash
# make the skill available in every repo on this machine
cp -r .opencode/skills/course-to-notes ~/.config/opencode/skills/

# seed a new repo with the method and the gate
cp PLAYBOOK.md scripts/check-docs.py <new-repo>/
```

Read a chapter slice from the timestamped transcript:

```bash
sed -n '<start-line>,<end-line>p' raw/docker/docker-kubernetes-course.ar.txt
grep -n '^\[04:55:2' raw/docker/docker-kubernetes-course.ar.txt
```

Transcription was done once, locally, and is finished. Do not re-run it. If a re-slice is ever needed, per-chunk output may still exist under `~/.cache/devops-asr/work/chunks/` on the original machine; treat that path as optional, not guaranteed.

---

## 5. Repository conventions

```text
docker/            one document per Docker chapter, numbered
docker-compose/    one document, numbered
swarm/             three documents, numbered
kubernetes/        seven documents, numbered
raw/docker/        Arabic transcript: .txt, .vtt, .segments.json
raw/docker/en/     English transcript per chapter, same filename
scripts/           check-docs.py
```

Session document frontmatter:

```yaml
---
title: Networking
aliases:
  - Docker networking
track: docker
session: "03:03:40 - 03:47:31"
source: Docker and Kubernetes course (Arabic)
tags:
  - docker
  - networking
---
```

Navigation under the H1, one line:

```markdown
[Docker track](README.md) · **Previous:** [Containers Deep Dive](09-containers-deep-dive.md) · **Next:** [Storage](11-storage.md)
```

Then numbered question headings `## 1. ...` in ascending order, a `---` between sections, `## Related` with a reason per link, and `## 📌 Summary` with one durable fact per bullet. Hubs carry a table of sessions with `Done` / `Next` / `Planned`; unwritten sessions stay unlinked.

A document is not finished until: the transcript exists, the hub row is linked and marked `Done`, the previous document has its `Next:` line, and the checker is clean.

---

## 6. Working agreement

- **One document per turn.** End with a short report: produced, verified, uncertain, next.
- **Do not start the next document in the same turn.** The reader intervenes between units; that is the point.
- **Commit only when the user asks.** Push only when asked. Remote is HTTPS for fetch and SSH for push (`git@github.com:YounesJY/DevOps-Workflow.git`); there are no HTTPS credentials on this machine and no `gh` CLI.
- **Never force-push or rewrite published history.** The user reviews documents in the browser.
- **Background jobs** for anything over a couple of minutes, then poll artifacts. Do not block a turn.
- **Subagents** only for parallel read-only work: claim verification, link audits, slicing. Not for writing documents.

---

## 7. Style decisions already made

Do not re-litigate these; they were reviewed:

- No emojis except `## 📌 Summary` and the `⚠️` in verify notes.
- Tables for comparisons, prose for reasoning. Bold the sentence that carries the argument.
- Divergences between the lecture and current behaviour are kept as a pair, `**As taught:**` then `**Current:**`, with the teaching never deleted.
- Commands are reconstructed from an auto-generated transcript, which is stated in the README.
- Document titles omit the number; filenames carry order.
- Cross-track links are relative and checked; the root index uses a Dataview block that is optional, never load-bearing.
- Modern corrections are visible in `> ⚠️ Verify:` notes, not silently applied.

---

## 8. Keeping this file useful

Update section 3 after every document: the progress table, the next chapter, and the commit line. Update section 7 only when a style decision changes. Keep the whole file under roughly 200 lines; when it grows, move detail into PLAYBOOK.md rather than letting this page become a second method.
