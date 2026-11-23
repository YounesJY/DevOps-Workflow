---
title: Docker Track
aliases:
  - Docker MOC
  - Docker index
track: docker
tags:
  - docker
  - moc
---

# Docker Track

Sessions 1 to 14 of the course: the problem containers solve, the Docker tooling, and the primitives you use daily (images, containers, networking, storage, Dockerfile, registries).

**Source:** `raw/docker/docker-kubernetes-course.ar.txt`, chapters 00:00:00 to 06:16:10.

## Sessions

| # | Session | Video | Status |
| --- | --- | --- | --- |
| 01 | [Containers: Introduction](01-containers-introduction.md) | 00:00:00 | Done |
| 02 | [Container Architecture](02-container-architecture.md) | 00:19:49 | Done |
| 03 | [Docker Introduction](03-docker-introduction.md) | 00:50:14 | Done |
| 04 | [Installing Docker](04-installing-docker.md) | 01:07:38 | Done |
| 05 | [Container = Application](05-container-is-application.md) | 01:27:17 | Done |
| 06 | [Docker Engine Architecture](06-docker-engine-architecture.md) | 01:43:21 | Done |
| 07 | [Images Deep Dive](07-images-deep-dive.md) | 01:51:17 | Done |
| 08 | [Docker in VSCode](08-docker-in-vscode.md) | 02:37:17 | Done |
| 09 | [Containers Deep Dive](09-containers-deep-dive.md) | 02:48:28 | Done |
| 10 | [Networking](10-networking.md) | 03:03:40 | Done |
| 11 | [Storage](11-storage.md) | 03:47:31 | Done |
| 12 | [Containerizing an Application](12-containerizing-an-application.md) | 04:22:22 | Done |
| 13 | [Dockerfile Deep Dive](13-dockerfile-deep-dive.md) | 04:55:23 | Done |
| 14 | [Image Registries](14-image-registries.md) | 06:05:38 | Done |

## Reading order

The first three sessions are conceptual and build on each other:

1. **[Containers: Introduction](01-containers-introduction.md)** explains why containers exist, by way of the cost of virtual machines.
2. **[Container Architecture](02-container-architecture.md)** explains how they work, by way of the shared kernel, layers, namespaces, and cgroups.
3. Session 03 introduces Docker as the tool that packaged those ideas for everyone.

After that, the track moves to hands-on material: installing Docker, working with images and containers, then networking and storage.

## Where this leads

Networking and storage feed directly into [Docker Compose](../docker-compose/README.md), which composes those primitives into multi-container applications. Compose is the last stop before orchestration, covered in the [Swarm track](../swarm/README.md) and the [Kubernetes track](../kubernetes/README.md).
