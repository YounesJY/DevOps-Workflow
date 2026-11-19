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

10 hours 20 minutes, 26 chapters, one continuous video.

## Tracks

| Track | Sessions | Focus |
| --- | --- | --- |
| [Docker](docker/README.md) | 14 | Containers, images, networking, storage, Dockerfile, registries |
| [Docker Compose](docker-compose/README.md) | 1 | Multi-container applications on one host |
| [Docker Swarm](swarm/README.md) | 3 | Orchestration on multiple hosts, plus Portainer |
| [Kubernetes](kubernetes/README.md) | 7 | Architecture, Minikube, deployments |

Start here if you are new: [Containers: Introduction](docker/01-containers-introduction.md) explains the problem, then [Container Architecture](docker/02-container-architecture.md) explains the mechanism.

## How these notes were made

The video has no captions, so the audio was transcribed locally with Whisper and then converted into structured notes by an AI coding agent, one session per pass. Each document was reviewed and corrected by hand. The agent's instructions, including the rules for uncertainty and verification, are published rather than hidden, so the output can be audited and the process repeated.

- Source transcript: `raw/docker/docker-kubernetes-course.ar.txt` (Arabic)
- Per-session English transcripts: `raw/docker/en/`
- Commands and technical claims are checked against the instructor's repository, `github.com/ahmedsami76/AraBigData`, and current documentation
- Anything uncertain or outdated is marked with `> ⚠️ Verify:`
- Transcripts were machine-generated, so commands were reconstructed from context and dialect terms were translated by meaning

The full method, including the prompt handed to an agent, is in [PLAYBOOK.md](PLAYBOOK.md). Consistency is enforced by `python3 scripts/check-docs.py`.

## Content that aged

The course is from January 2022. Expect differences in:

- Docker Compose v1 versus the current v2 plugin
- Docker Swarm's maintenance status
- Minikube drivers and installation steps
- Kubernetes versions and deprecated APIs

Each note marks its own outdated material rather than silently modernising it.

## All session notes

If you use the Dataview plugin, this list maintains itself as notes are added:

```dataview
TABLE track AS Track, session AS Session
FROM #docker OR #compose OR #swarm OR #kubernetes
WHERE track
SORT track ASC, session ASC
```
