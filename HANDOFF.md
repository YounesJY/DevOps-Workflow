---
title: Session Handoff
aliases:
  - Handoff
  - Resume here
  - Context handoff
tags:
  - meta
  - handoff
---

# Session Handoff

This is the operational resume point after a context break, compaction, or a new agent session. It records what is finished, what is uncommitted, and what the next unit needs. It is not a published note.

Read in this order:

1. [PLAYBOOK.md](PLAYBOOK.md) - the method, document anatomy, and quality gates.
2. [AGENTS.md](AGENTS.md) - the hard rules and the current track map.
3. This file - the exact state and the next brief.

Update this file at the end of every document, in the same turn as the hub and `AGENTS.md`.

---

## 1. Snapshot

| Item | Value |
| --- | --- |
| Date | 2026-11-27 |
| Repository | `/home/unisjy/Documents/DevOpsWorkflow` (not the session's default directory; `cd` first) |
| Branch | `main` |
| Last content commit | `4de07d4 Add Docker Swarm note and open the Swarm track` |
| Ahead of `origin/main` | 5 commits, including this handoff commit; nothing has been pushed |
| Working tree | Only the pre-existing `docker/06` diff; see section 3 |
| Checker | 41 files, 0 errors, 0 warnings |

The four content commits are `632ae55`, `78f2cf9`, `c8967f9`, and `4de07d4`; the handoff is the fifth. Do not push unless the user asks. The remote is HTTPS for fetch and SSH for push; there are no HTTPS credentials and no `gh` CLI.

### Cold start

```bash
cd /home/unisjy/Documents/DevOpsWorkflow
git status --short
git log --oneline -3
python3 scripts/check-docs.py
```

Expected: the checker prints `checked 41 files: 0 errors, 0 warnings`; `git status` shows only the unrelated `docker/06-docker-engine-architecture.md`. If either differs, read the diff before writing anything; the user may have reviewed or committed part of the work.

Do not assume the session directory is the repository. This session opened in `/home/unisjy/Documents/AI-Workflow`, which is a different, older directory. Every command in this file assumes the `cd` above.

---

## 2. Completed work

| Track | Written | Total | State |
| --- | --- | --- | --- |
| Docker | 14 | 14 | Complete |
| Docker Compose | 1 | 1 | Complete |
| Swarm | 1 | 3 | In progress; Stack is next |
| Kubernetes | 0 | 7 | Not started |

Every published document has a matching English transcript in `raw/docker/en/` with the same filename. The Arabic source is `raw/docker/docker-kubernetes-course.ar.txt` and is never linked from a published page.

The Docker track covers containers, architecture, installation, images, VSCode, networking, storage, containerizing an application, Dockerfile internals, and registries. The Compose track is one long document covering services, YAML, the counter app, networking, volumes, and the limits of a single host.

### What already exists

| Track | File | Topic |
| --- | --- | --- |
| Docker | `docker/01-containers-introduction.md` | What the course covers, the problem containers solve |
| Docker | `docker/02-container-architecture.md` | Namespaces, cgroups, the container as a process |
| Docker | `docker/03-docker-introduction.md` | Docker's parts and why it won |
| Docker | `docker/04-installing-docker.md` | Install, permissions, the `docker` group |
| Docker | `docker/05-container-is-application.md` | Image plus configuration as the unit |
| Docker | `docker/06-docker-engine-architecture.md` | Client, daemon, containerd, runc |
| Docker | `docker/07-images-deep-dive.md` | Layers, tags, digests, the image store |
| Docker | `docker/08-docker-in-vscode.md` | The VSCode extension and its views |
| Docker | `docker/09-containers-deep-dive.md` | Lifecycle, exec, logs, the writable layer |
| Docker | `docker/10-networking.md` | Bridge, host, none, user-defined networks |
| Docker | `docker/11-storage.md` | Volumes, bind mounts, tmpfs |
| Docker | `docker/12-containerizing-an-application.md` | A real app, image, and registry |
| Docker | `docker/13-dockerfile-deep-dive.md` | Instructions, cache, multi-stage builds |
| Docker | `docker/14-image-registries.md` | Docker Hub, pushing, pulling, tags |
| Compose | `docker-compose/01-docker-compose.md` | Multi-container app on one host |
| Swarm | `swarm/01-docker-swarm.md` | Cluster, services, routing mesh, updates |

Every one of these has a transcript in `raw/docker/en/` with the same filename. Cross-link only to files in this table plus the hubs; a forward link to an unwritten chapter is a broken link.

---

## 3. Committed: Swarm 01

| File | State |
| --- | --- |
| `swarm/01-docker-swarm.md` | Committed in `4de07d4`, 18 sections, about 4,300 words |
| `raw/docker/en/01-docker-swarm.md` | Committed in `4de07d4`, full session transcript, 07:04:52 to 08:04:17 |
| `swarm/README.md` | Committed: row 01 `Done`, row 02 `Next` |
| `docker-compose/01-docker-compose.md` | Committed: `Next` now points to the Swarm document |
| `AGENTS.md` | Committed: Swarm 1/3, next Stack; points here |
| `HANDOFF.md` | Committed with this snapshot |
| `docker/06-docker-engine-architecture.md` | Pre-existing table-alignment diff; not part of this work |

The document covers the multi-host problem, Swarm mode, manager and worker roles, quorum, `swarm init`, join tokens, `node ls`, services versus containers, `service create`, tasks, `service ps`, the ingress routing mesh, the visualizer, scaling, node failure and rebalance, rolling updates, the Ubuntu/PID 1 failure, and the difference between desired state and a stateful application.

Decisions already made in this document:

- One `As taught` / `Current` pair: the instructor calls services stateful and containers stateless; the document separates that from Docker's use of "stateful" for an application that keeps data.
- Two `> ⚠️ Verify:` notes: the firewall ports beyond 2377 (7946 TCP/UDP and 4789 UDP), and the visualizer's Docker-socket mount and sample status.
- The manager count is aligned with Docker's recommendation: odd, normally 1, 3, 5, or 7, maximum recommended seven.
- The claim that old containers remain stopped after an update is attributed to the instructor, not asserted as current behaviour.
- The `--health-cmd` example is labelled as an example, not a command from the video.

The user said they will review later. Do not amend `4de07d4`; if review changes are requested, make a follow-up commit such as `Revise Docker Swarm note after review`, and update the matching transcript in the same commit. `HANDOFF.md` is process material, committed with this snapshot; keep updating it in the same turn as the next document.

Before any follow-up commit:

```bash
python3 scripts/check-docs.py
git diff --check
git diff --stat
```

---

## 4. Next unit: Docker Stack

| Field | Value |
| --- | --- |
| Document | `swarm/02-docker-stack.md` |
| Transcript | `raw/docker/en/02-docker-stack.md` |
| Session | 08:04:17 to 08:27:15 |
| Source lines | Approximately 6836 to 7172; use timestamps, not line numbers |

Read the slice with the timestamp anchors, not fixed lines, because edits to the transcript shift the numbers:

```bash
cd /home/unisjy/Documents/DevOpsWorkflow
grep -n '^\[08:04:1' raw/docker/docker-kubernetes-course.ar.txt
grep -n '^\[08:27:1' raw/docker/docker-kubernetes-course.ar.txt
sed -n '6836,7172p' raw/docker/docker-kubernetes-course.ar.txt
```

The chapter opens with the instructor saying Stack is the same Compose-style file plus a utility inside Docker; the first clear sentence is around 08:04:24. The Portainer hand-off begins around 08:27:16.

### What the chapter covers

Docker Stack is the declarative deployment unit for Swarm. It uses the same YAML shape as Compose, plus the `deploy` key and Swarm-only objects such as secrets. The instructor's summary is that Stack is a file plus a CLI utility that turns a service definition into the desired state Swarm already understands.

The demo is the Docker Samples `atsea-sample-shop-app` repository, not a hand-built application. The current `docker-stack.yml` on `master` was checked while writing this handoff and has:

| Item | Values |
| --- | --- |
| Top-level keys | `version: "3.2"`, `services`, `networks`, `secrets` |
| Services | `reverse_proxy`, `database`, `appserver`, `visualizer`, `payment_gateway` |
| Networks | `front-tier`, `back-tier`, `payment` (`payment` is explicitly `driver: overlay`, `driver_opts: encrypted: 'yes'`) |
| Secrets | `postgres_password`, `staging_token`, `revprox_key`, `revprox_cert`, all `external: true` |
| Placement | `database`, `appserver`, and `payment_gateway` on workers; `payment_gateway` also needs `node.labels.pcidss == yes`; `visualizer` on a manager |
| Replicas | `appserver: 2`; the others default to one |
| Ports | reverse proxy `80:80` and `443:443`; visualizer `8001:8080` |

Treat that table as the current repository, not as proof of what the 2022 video shows. Compare it with the transcript; if the instructor's file differs, describe his version and record the difference. The ASR mangles the names badly, so use the repository spelling in the document.

The chapter walks through:

- The four top-level keys in the stack file: `version`, `networks`, `secrets`, and `services`.
- `external: true` means the secret must already exist before deployment; without it, the stack creates the secret from a file. That is the difference between an object the stack owns and one it only references.
- Secrets mounted at `/run/secrets/<name>` inside the container, not baked into the image. `payment_gateway` renames `staging_token` to `payment_token` with `target`.
- The `deploy` key: `replicas`, `update_config`, `rollback_config`, `placement` constraints, labels, restart policy, and resource settings.
- Placement by node label, and the fact that labels are added to nodes with `docker node update --label-add pcidss=yes`.
- `docker stack deploy -c docker-stack.yml <stack-name>`.
- `docker stack ls`, `docker stack services <stack>`, `docker stack ps <stack>`, and `docker stack rm <stack>`.
- Stack does not build images. The images must already be available to the nodes, normally from a registry.
- The closing warning: Swarm volumes are node-local and the image cache is per node, so a task moved to another node may have to pull the image again. These are reasons Swarm is a learning tool, not a full production platform.

### Suggested document outline

1. Why does Swarm need a file?
2. What is a stack?
3. What does the stack file look like?
4. What do the top-level keys mean?
5. What is a secret, and what does `external` change?
6. How do the three networks split the application?
7. What are the five services?
8. How does the `deploy` key differ from Compose?
9. How does placement by label work?
10. How do I deploy the stack?
11. How do I inspect what was created?
12. How do I update and roll back a stack?
13. How do I remove it?
14. Where does Stack stop?

### Verification and pitfalls

- Check the actual `atsea-sample-shop-app` repository for the file, service names, network names, and secret names. The ASR says "ATSY" and mangles several service names. The checked values are in the table above; do not trust the transcript's spelling.
- `docker stack deploy` requires Swarm mode. A single-node swarm is enough; a plain standalone engine is not.
- `deploy` is ignored by `docker compose up`. It is the Stack/Swarm section of the file. Say this explicitly, because it is the usual confusion. Compose v2 does not reject the key; it just does not act on it.
- The repository still uses `version: "3.2"`. Current Compose warns that `version` is obsolete, but a Stack file may still show it. Record the difference instead of silently deleting it, and do not "fix" the sample file.
- `external: true` means the object must exist before deployment. For secrets that is `docker secret create`, not a line in the file. If the instructor creates them in the demo, transcribe the exact commands; if he does not, say that the file assumes they exist.
- Do not claim Stack can build images. It cannot; it deploys existing images. `build` is not a Stack key.
- `docker stack rm` removes the stack's services and networks. External secrets survive because the stack does not own them; named volumes are not deleted by the command. Verify the exact current behaviour before stating it as a rule.
- Verify the current `docker stack` command set against Docker's docs. The subcommands are stable, but flags and output columns can drift.
- The visualizer is the same sample used in Swarm 01. Keep the Docker-socket warning consistent with that document instead of repeating a weaker version.

### Wiring after the document

- `swarm/README.md`: row 02 `Done`, row 03 `Next`.
- `swarm/01-docker-swarm.md`: add `**Next:** [Docker Stack](02-docker-stack.md)`.
- `AGENTS.md`: Swarm 2/3, next `swarm/03-portainer.md` at 08:27:15.
- This file: move Stack to completed, write the Portainer brief.

---

## 5. Following unit: Portainer

| Field | Value |
| --- | --- |
| Document | `swarm/03-portainer.md` |
| Transcript | `raw/docker/en/03-portainer.md` |
| Session | 08:27:15 to 08:36:37 |
| Source lines | Approximately 7173 to 7292 |

```bash
cd /home/unisjy/Documents/DevOpsWorkflow
grep -n '^\[08:27:1' raw/docker/docker-kubernetes-course.ar.txt
grep -n '^\[08:36:3' raw/docker/docker-kubernetes-course.ar.txt
sed -n '7173,7292p' raw/docker/docker-kubernetes-course.ar.txt
```

The chapter is a short tour of Portainer, a web UI for Docker and Swarm. It installs Portainer as a stack, opens the UI on port 9443, logs in as admin, and shows the stack, containers, images, networks, volumes, secrets, and events. It can also create a container from the UI with the same options as `docker container run`.

The instructor's position is that the UI is optional: the CLI is the thing to learn, and Portainer is a convenience for people who prefer a graphical view. The install command and the port are the parts most likely to be stale; verify them against Portainer's current documentation and record the difference.

Points to settle while writing:

- The exact image: the course uses `portainer/portainer-ce`; current docs recommend `portainer/portainer-ce:lts` or a pinned tag. Do not silently swap it; use the pair.
- The exposed ports: the course uses `9443` for HTTPS. Current docs also mention `8000` for the optional edge agent and `9000` for legacy HTTP. Include only what the demo uses, plus a note if the default changed.
- The volume: `/var/run/docker.sock` and a named volume for Portainer's data. State the security consequence of the socket mount once; do not repeat the visualizer warning verbatim.
- Whether the demo deploys Portainer as a stack on the Swarm or as a standalone container. The transcript says stack; confirm from the commands.
- The closing line of the chapter is the transition to Kubernetes, around 08:36:31. Do not carry Kubernetes content into this document.

After Portainer, the Swarm track is complete and the course moves to Kubernetes. Update `swarm/README.md` row 03 to `Done`, mark the track complete in `AGENTS.md`, and add `**Next:** [Kubernetes Introduction](../kubernetes/01-kubernetes-introduction.md)` only after that file exists.

---

## 6. Kubernetes track

Seven documents, one per session. The hub is `kubernetes/README.md`; all rows are still `Planned`.

| # | Title | Start | Approx. source lines | Anchor |
| --- | --- | --- | --- | --- |
| 01 | Kubernetes Introduction | 08:36:37 | 7293-7368 | `^\[08:36:3` |
| 02 | Kubernetes High Level | 08:41:25 | 7369-7585 | `^\[08:41:2` |
| 03 | Minikube | 08:56:10 | 7586-7760 | `^\[08:56:1` |
| 04 | Kubernetes Logical Components | 09:07:56 | 7761-7995 | `^\[09:07:5` |
| 05 | Kubernetes Deployment | 09:23:26 | 7996-8549 | `^\[09:23:2` |
| 06 | Kubernetes in VSCode | 10:01:21 | 8550-8617 | `^\[10:01:2` |
| 07 | Jupyter on Kubernetes | 10:05:52 | 8618-end | `^\[10:05:5` |

The full transcript ends at 10:18:39 with "see you in another video"; 10:18:41 is the chapter boundary in the course map, not a line in the transcript. Line numbers are approximate; the timestamps are the source of truth.

The first session starts immediately after Portainer and introduces Kubernetes as the container orchestration platform, with the same service and desired-state vocabulary as Swarm. Do not assume the later sessions' content; read each slice before outlining it.

Known from the source map, not from a full read:

- Expect the course to compare Kubernetes to Swarm repeatedly and to reuse the Swarm vocabulary from chapters 01-03. Cross-link those documents where the comparison is explicit.
- Minikube is the local cluster. Its drivers and install steps are the most version-sensitive part of the whole course; expect `As taught` / `Current` pairs for the driver and the `minikube start` flags.
- The deployment session is the longest (about 550 source lines). It is likely where `kubectl`, Deployments, Services, and scaling are demonstrated. Read it twice before outlining; it will probably need more sections than the others.
- "Kubernetes in VSCode" is the counterpart of `docker/08-docker-in-vscode.md`. Use that document's structure and verify the extension name and publisher.
- "Jupyter on Kubernetes" is the last session and may depend on the instructor's own manifests. Check `github.com/ahmedsami76/AraBigData` before reconstructing anything.
- The instructor's repo is the first place to check for manifests, YAML, and commands; Docker's and Kubernetes' official docs are the second. Never reconstruct a manifest from the audio alone without labelling it.

Slicing commands:

```bash
cd /home/unisjy/Documents/DevOpsWorkflow
grep -n '^\[08:36:3' raw/docker/docker-kubernetes-course.ar.txt
grep -n '^\[10:18:3' raw/docker/docker-kubernetes-course.ar.txt
sed -n '7293,7368p' raw/docker/docker-kubernetes-course.ar.txt
```

---

## 7. Source map

| Unit | Start | End | Approx. lines |
| --- | --- | --- | --- |
| Docker | 00:00:00 | 06:16:10 | 1-5244 |
| Docker Compose | 06:16:10 | 07:04:52 | 5245-6013 |
| Docker Swarm | 07:04:52 | 08:04:17 | 6014-6835 |
| Docker Stack | 08:04:17 | 08:27:15 | 6836-7172 |
| Portainer | 08:27:15 | 08:36:37 | 7173-7292 |
| Kubernetes | 08:36:37 | 10:18:41 | 7293-8794 |

The Arabic transcript is `raw/docker/docker-kubernetes-course.ar.txt` and has 8,794 lines. The boundaries are timestamp-based; the line numbers above are a convenience and will drift if the transcript is edited. Read a slice with:

```bash
sed -n '6836,7172p' raw/docker/docker-kubernetes-course.ar.txt
```

Or find the anchor first, which is safer:

```bash
grep -n '^\[08:04:1' raw/docker/docker-kubernetes-course.ar.txt
grep -n '^\[08:27:1' raw/docker/docker-kubernetes-course.ar.txt
```

The English transcripts are in `raw/docker/en/`, one per published document. Transcription is finished; do not re-run it.

---

## 8. Conventions and traps

- One document per session. Never batch-convert, and do not start the next document in the same turn.
- English in the published tree. Arabic stays in `raw/`.
- Every session document has frontmatter with `title`, `aliases`, `track`, `session`, `source`, and `tags`; a `## 📌 Summary`; and numbered `## N.` question headings in ascending order.
- The navigation line under the H1 uses the track hub, the previous document, and the next document. Add the `Next:` link only when the target exists.
- Divergences between the lecture and current behaviour are kept as `**As taught:**` / `**Current:**` pairs. Do not silently modernise.
- Uncertain or version-dependent claims get `> ⚠️ Verify:` naming exactly what needs checking.
- Plain Markdown only: no wikilinks, no callouts, no HTML. No emojis except the summary pin and the warning sign.
- Run `python3 scripts/check-docs.py` before reporting. Fix every error.
- Commit only when the user asks. Push only when asked. Never force-push.

### Document anatomy checklist

A session document is finished when all of these are true:

1. Frontmatter has `title`, `aliases`, `track`, `session` (quoted), `source`, `tags`.
2. One H1, the human title without a number.
3. One navigation line: hub, `Previous`, `Next` only if the file exists.
4. `## N. Question?` headings, starting at 1, ascending, no gaps that matter.
5. Each section opens with a one-to-three-sentence answer, then uses a table for comparison, a tagged code fence for commands, and prose for reasoning.
6. `---` between sections, never inside one.
7. `## Related` with two or three links, each followed by a dash and the reason to read it.
8. `## 📌 Summary` with one durable, actionable fact per bullet; not a table of contents.
9. No emojis outside the summary pin and verify notes, no wikilinks, no callouts, no HTML.
10. The checker is clean, the transcript exists, the hub row is `Done`, and the previous document's `Next:` line points here.

### Transcript format

The English transcript is a separate file in `raw/docker/en/`, same filename as the published document:

```markdown
# English Transcript - Docker Stack

Session: 08:04:17 to 08:27:15
Source: machine transcription of Egyptian colloquial Arabic, translated to English.
Note: `[unclear]` marks places where the transcription itself was unintelligible. Commands, host names, ports, and outputs spoken aloud were reconstructed from context and from Docker's documentation where the audio was ambiguous.

---

**[08:04:24]** First sentence of the chapter.

**[08:04:36]** Next sentence.
```

- One timestamp per paragraph, `**[HH:MM:SS]**`, blank line between entries.
- `[unclear: what seems to be happening]` instead of guessing silently.
- Keep the instructor's asides and repetitions; the transcript is the record, the document is the edit.
- Do not translate word for word when the dialect meaning is clear; translate the meaning.
- Commands and host names are reconstructed from context and the instructor's repo. Say so in the note, as above.
- No Arabic in the published document. Arabic quotes belong only in `raw/`.

### Commit style

The history uses short imperative subjects, sentence case, no type prefix:

```text
Add Docker Swarm note and open the Swarm track
Add Docker Compose note and close the track
Add Docker note 14 on registries and close the track
Add documentation playbook, agent skill, and doc checks
```

One logical unit per commit: the document, its transcript, the hub row, the previous `Next:` line, and the `AGENTS.md` update. Keep process material such as this file in its own commit when the user allows it. Never include `docker/06-docker-engine-architecture.md` unless the user asks about that diff.

### Examples to copy

| Need | File |
| --- | --- |
| Latest session structure, Swarm vocabulary | `swarm/01-docker-swarm.md` |
| Many `As taught` / `Current` pairs | `docker-compose/01-docker-compose.md` |
| Long chapter with many sections | `docker/13-dockerfile-deep-dive.md` |
| VSCode chapter | `docker/08-docker-in-vscode.md` |
| Networking chapter | `docker/10-networking.md` |
| Hub table and statuses | `swarm/README.md` |
| Method and failure modes | `PLAYBOOK.md` sections 5 and 6 |

### Voice

Direct, specific, and unhurried. No "delve", "it is important to note", "in today's fast-paced world", "robust", "seamless", "game-changer", or rhetorical questions in the prose. Bold the sentence that carries the argument, not the label in front of it. Attribute the instructor's claims ("the instructor says", "in the demo") and keep your corrections visibly separate. If a sentence adds no fact, distinction, or consequence, delete it.

### ASR glossary and demo details

The machine transcription mangles technical terms. Known corrections:

| ASR | Actual |
| --- | --- |
| Engine X | nginx |
| ATSY / ATSY sample shop | atsea / `atsea-sample-shop-app` |
| Docker Swarm (in this course) | Swarm mode |
| الكنتينرز | containers |
| كوبر نيتس | Kubernetes |
| داش داش | `--` |

Demo specifics from the course:

- Swarm hosts: Apollo, Jupiter, Poseidon (managers), Juno, Hera (workers).
- Advertise address: `192.168.128.10`; management port `2377`.
- Docker Hub account in the earlier demos: `a76` (`a76/pyflask`, `a76/ps-hadoop`).
- The Compose demo is `nigelpoulton/counter-app`; the Stack demo is the Docker Samples atsea shop.
- The course is from January 2022. Check every CLI claim against current Docker docs, and keep both versions when they differ.

---

## 9. Resume checklist

1. `cd /home/unisjy/Documents/DevOpsWorkflow`.
2. Run `git status --short` and `git log --oneline -3`. Compare with section 3; if the tree changed, the user reviewed or committed something.
3. Run `python3 scripts/check-docs.py`. It should print 41 files and no errors.
4. Swarm 01 is committed at `4de07d4`; this handoff is committed with it. If the user requests review changes, make a follow-up commit; do not amend the existing one.
5. Read the next slice from the Arabic transcript with the timestamp anchors in section 4. Read it twice: once for the argument, once for the commands and the corrections.
6. Check the instructor's repository and current documentation for every command and version claim. Keep divergences as pairs; keep unknowns as verify notes.
7. Write the document, then the English transcript. Do not batch two chapters.
8. Update the hub row, the previous document's `Next:` line, `AGENTS.md`, and this file.
9. Run the checker and `git diff --check`. Fix every error.
10. Report produced, verified, uncertain, and next. Stop before the following document unless the user asks to continue.

If the user asks to continue in the same session, still finish the current document's wiring before starting the next. The one-document-per-turn rule is about review, not about a hard stop when the user overrides it.

---

## 10. Open items and risks

- Swarm 01 is committed at `4de07d4` and awaits user review. If the review changes it, update the matching transcript and make a follow-up commit.
- `HANDOFF.md` is committed with this snapshot. Keep it current in the same turn as each document.
- `docker/06-docker-engine-architecture.md` has a pre-existing table-alignment diff. Leave it alone unless the user asks.
- Five older documents still use the older verify-note style instead of `As taught` / `Current` pairs: 02 (user mode), 03 (founding dates), 04 (`docker` group risk), 06 (`runc`), 10 (`--link`). Converting them is optional.
- Nothing has been pushed since `1e2d4e8`; the branch is five commits ahead. The user has not asked for a push.
- The visualizer and Portainer instructions are the most likely to be stale. Verify them against their current repositories and docs.
- The Stack demo repository may have changed since the course. The current `docker-stack.yml` was checked on 2026-11-25; if the video's file differs, record the difference rather than inventing a version.
- The Kubernetes sessions are the least understood part of the remaining work. Do not pre-write them from their titles. The first read of each slice decides the outline.
- The transcript is machine-generated and contains `[unclear]` markers. Do not "smooth" a passage into a confident claim; either mark it or verify it.
- The repository is `/home/unisjy/Documents/DevOpsWorkflow`. Writing in `/home/unisjy/Documents/AI-Workflow` would be the wrong tree; it is a separate, older project.
