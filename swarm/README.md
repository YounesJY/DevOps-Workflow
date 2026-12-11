---
title: Docker Swarm Track
aliases:
  - Swarm MOC
track: swarm
tags:
  - docker
  - swarm
  - orchestration
  - moc
---

# Docker Swarm Track

Docker's own orchestrator, plus the pieces that surround it: stacks and Portainer.

**Source:** chapters 07:04:52 to 08:36:37.

## Sessions

| # | Session | Video | Status |
| --- | --- | --- | --- |
| 01 | [Docker Swarm](01-docker-swarm.md) | 07:04:52 | Done |
| 02 | [Docker Stack](02-docker-stack.md) | 08:04:17 | Done |
| 03 | [Portainer](03-portainer.md) | 08:27:15 | Done |

## Prerequisites

- [Docker track](../docker/README.md) - Swarm schedules containers, so containers come first
- [Docker Compose track](../docker-compose/README.md) - Stacks reuse the Compose file format

## Where this leads

Swarm answers "how do I run containers across several machines". The [Kubernetes track](../kubernetes/README.md) answers the same question with a much larger control plane, and the course transitions to it immediately after Portainer.
