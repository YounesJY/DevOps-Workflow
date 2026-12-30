---
title: Docker and Kubernetes Notes
aliases:
  - Course notes
  - Home
tags:
  - moc
  - docker
  - kubernetes
  - ai-assisted
---

# Docker and Kubernetes Notes

English notes from the Arabic course **"Docker and Kubernetes - العلبة دي فيها سوعبان"** by Ahmed Sami (بالعربي Big Data), published January 2022.

10 hours 20 minutes, one continuous video, covered in 25 session notes.

**Status:** complete. All 25 session notes, the four track hubs, and their English transcripts are written, and every visual-bearing session includes a 1080p frame from the video under `notes/images/`.

## Tracks

| Track | Sessions | Focus | Status |
| --- | --- | --- | --- |
| [Docker](docker/README.md) | 14 | Containers, images, networking, storage, Dockerfile, registries | Complete |
| [Docker Compose](docker-compose/README.md) | 1 | Multi-container applications on one host | Complete |
| [Docker Swarm](swarm/README.md) | 3 | Orchestration on multiple hosts, plus Portainer | Complete |
| [Kubernetes](kubernetes/README.md) | 7 | Architecture, Minikube, deployments, Jupyter | Complete |

Start here if you are new: [Containers: Introduction](docker/01-containers-introduction.md) explains the problem, then [Container Architecture](docker/02-container-architecture.md) explains the mechanism.

## Tooling notes

- [Lazydocker](tools/lazydocker.md) - a terminal UI for daily Docker and Compose work, with install steps, keybindings, and safe cleanup habits.

## How these notes were made

The video has no captions, so the audio was transcribed locally with Whisper and then converted into structured notes by an AI coding agent, one session per pass. Each document was reviewed and corrected by hand. The agent's instructions, including the rules for uncertainty and verification, are published rather than hidden, so the output can be audited and the process repeated.

- Source transcript: `raw/docker/docker-kubernetes-course.ar.txt` (Arabic)
- Per-session English transcripts: `raw/docker/en/`
- Full-screen 1080p frames captured from the source video with browser automation: `notes/images/`, embedded in each visual-bearing session with its timestamp
- Commands and technical claims are checked against the instructor's repository, `github.com/ahmedsami76/AraBigData`, and current documentation
- Anything uncertain or outdated is marked with `> ⚠️ Verify:`
- Transcripts were machine-generated, so commands were reconstructed from context and dialect terms were translated by meaning

The full method, including the prompt handed to an agent, is in [PLAYBOOK.md](PLAYBOOK.md). The durable rules and track map are in [AGENTS.md](AGENTS.md), and the completion record and known traps are in [HANDOFF.md](HANDOFF.md). Consistency is enforced by `python3 scripts/check-docs.py`.

## Content that aged

The course is from January 2022. Expect differences in:

- Docker Compose v1 versus the current v2 plugin
- Docker Swarm's maintenance status
- Minikube drivers and installation steps
- Kubernetes versions and deprecated APIs
- Jupyter Docker images, which moved from Docker Hub to Quay.io in October 2023

Each note marks its own outdated material rather than silently modernising it.

## All session notes

If you use the Dataview plugin, this list maintains itself as notes are added:

```dataview
TABLE track AS Track, session AS Session
FROM #docker OR #compose OR #swarm OR #kubernetes
WHERE track
SORT track ASC, session ASC
```
