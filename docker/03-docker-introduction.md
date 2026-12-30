---
title: Docker Introduction
aliases:
  - What is Docker
  - Docker vs containers
track: docker
session: "00:50:14 - 01:07:38"
source: Docker and Kubernetes course (Arabic)
tags:
  - docker
  - containers
  - fundamentals
---

# Docker Introduction

[Docker track](README.md) · **Previous:** [Container Architecture](02-container-architecture.md) · **Next:** [Installing Docker](04-installing-docker.md)

## 1. Is Docker the Same Thing as Containers?

No, and the distinction frames the whole chapter.

**A container is a concept. Docker is one implementation of it.**

The container concept comes from the kernel features covered in the previous chapter - namespaces and cgroups, shipped in Linux and Unix for decades. Docker is the tooling that made those features usable by ordinary developers.

The analogy the instructor uses is the virtual machine: "VM" describes an idea, while VMware, VirtualBox, and Hyper-V are products that implement it. Docker occupies the same position for containers.

Other implementations exist. Docker is the one this course focuses on because it became the default.

---

## 2. Where Did Docker Come From?

Docker is two things with the same name: a company and a software component.

| | Detail |
| --- | --- |
| **Company** | Docker, Inc. |
| **Earlier name** | dotCloud, a platform-as-a-service company |
| **Product** | The Docker engine and surrounding tooling |

The instructor's point is that the company turned a kernel capability that had existed for decades into something people could actually use: it took containers "out of the Linux kernel" and made them available to everyone.

> ⚠️ Verify: The transcript gives the founding years as garbled numbers ("99" and something close to 2010). The documented history is dotCloud around 2010, renamed Docker, Inc. in 2013. Check the video before quoting a date.

---

## 3. What Are the Docker Editions?

The instructor describes two editions:

| Edition | Audience | Cost |
| --- | --- | --- |
| **Community Edition (CE)** | Individuals and small teams | Free |
| **Enterprise Edition (EE)** | Companies needing support and extra features | Paid |

He notes the Docker Desktop application adds features beyond the engine, and that some of those - a dashboard, a GUI for containers, images, and volumes - do not exist in the plain Linux tooling.

> ⚠️ Verify: The CE/EE split was retired in favour of Docker Engine plus paid subscriptions (Pro, Team, Business). The distinction is still useful for understanding licensing, but the names have changed since 2022.

---

## 4. Which Containers Can I Run on My Machine?

The kernel is the boundary, so the answer depends on the host.

| Host | Linux containers | Windows containers |
| --- | --- | --- |
| Linux | Native | No |
| Windows | Through a Linux VM (Docker Desktop) or WSL2 | Native |
| macOS | Through a Linux VM (Docker Desktop) | No |

The reason is the one from the architecture chapter: a container borrows the host kernel. Windows containers need the Windows kernel; Linux containers need a Linux kernel.

That is why Docker Desktop on macOS or Windows quietly installs a small Linux VM. You are not running Linux containers natively - you are running them inside a VM that Docker manages for you.

**Practical consequence:** on macOS and Windows, everything in this course works, but the containers are always Linux containers unless stated otherwise.

---

## 5. What Is Play with Docker?

Before installing anything, the instructor uses a browser-based lab.

| | Detail |
| --- | --- |
| **URL** | `labs.play-with-docker.com` |
| **What it is** | A free sandbox with a Linux host and Docker preinstalled |
| **Requirement** | A Docker Hub account (`hub.docker.com` signup) |
| **Session length** | About four hours, then the instance is recycled |

Why start there:

- No installation, no local VM, no driver problems.
- It is a real Linux machine, so the commands are the same ones you will use locally.
- Anything you build disappears with the session, which is fine for practice.

The instructor also warns about the queue: the service sometimes refuses new sessions when it is busy, and the honest fix is to wait and retry.

> ⚠️ Verify: Play with Docker's availability, login requirements, and four-hour limit have changed over time. Confirm the current terms before relying on it in a lesson plan.

---

## 6. How Do I Run a Container Interactively?

The first real command starts a shell inside a container:

```bash
docker run -it alpine
```

Reading the flags:

| Flag | Meaning |
| --- | --- |
| `-i` | Interactive: keep stdin attached |
| `-t` | Allocate a TTY, so you get a usable terminal |
| `alpine` | The image to run |

What happens, in order:

1. Docker checks for the `alpine` image locally.
2. If it is missing, it pulls it from Docker Hub.
3. It creates a container and starts the image's default command, here a shell.
4. You land in a prompt that looks like a normal Linux shell - because it is one, running on the host kernel.

![Play with Docker running docker container run -it alpine:latest sh and showing the pulled digest at 00:59:27](../notes/images/docker-03-play-with-docker.png)

*Video frame at 00:59:27: Play with Docker runs `docker container run -it alpine:latest sh`, pulls the image, and opens a shell.*

Inside the container:

```bash
cat /etc/os-release
```

The output identifies Alpine Linux with a specific version. That answers the obvious question: the container really does have its own userland, even though it shares the kernel.

Leaving:

```bash
exit
```

The shell exits, the container's main process ends, and the container stops.

---

## 7. How Do I See Containers After They Stop?

```bash
docker container ls -a
```

- `docker container ls` alone shows only running containers.
- `-a` includes stopped ones.

Each row shows the container ID, the image, the command that was run, when it was created, its status (`Exited` for the shell you just left), and its name - Docker generates a random one if you do not supply `--name`.

This is the first place the container lifecycle becomes visible: the object persists after the process ends, until you remove it.

---

## 8. Why Is One Image 5 MB and Another 1 GB?

The instructor runs a second interactive container with a Python image:

```bash
docker run -it python
```

Then lists images:

```bash
docker images
```

The two images on the host differ by orders of magnitude:

| Image | Approximate size |
| --- | --- |
| `alpine` | ~5 MB |
| `python` | ~1 GB |

The reason is the layer stack. `python` is built on a general-purpose base distribution and adds the interpreter, its standard library, and tooling. `alpine` is a minimal distribution built to be small, and the Python image based on it (`python:alpine`) is a fraction of the size.

**The lesson:** image size is a design decision, and it starts with the base image you choose.

> ⚠️ Verify: Exact sizes change with image tags and versions. The point is the order of magnitude, not the number.

---

## 9. How Do I Run a Service in the Background?

A web server should not occupy your terminal:

```bash
docker container run -d -p 80:80 nginx
```

| Flag | Meaning |
| --- | --- |
| `-d` | Detached: run in the background and return the prompt |
| `-p 80:80` | Publish container port 80 on host port 80 |
| `nginx` | The image |

The contrast with `-it` is deliberate: `-it` attaches you to the process, `-d` detaches you from it.

The port mapping is `host:container`. Traffic to port 80 on the Docker host is forwarded to port 80 inside the container. That is how a process inside an isolated network namespace becomes reachable from outside.

Visiting `http://localhost` then returns the nginx welcome page - served from the container, through the host's port.

> ⚠️ Verify: Port 80 may be occupied on your machine or require privileges. If so, publish a high port instead, for example `-p 8080:80`, and browse to `localhost:8080`.

### 9.1 What happens when a container starts?

The transcript describes the sequence loosely; the observable parts are:

1. Docker pulls the image if it is not present.
2. It creates the container and starts the server process.
3. The process listens on port 80 inside the container.
4. The published port makes it reachable from the host.
5. `docker container ls` shows the container running, with its ID and name.

To stop it:

```bash
docker container stop <id-or-name>
```

Stopping sends `SIGTERM` to the container's main process, which is the behaviour described in the architecture chapter.

---

## 10. What Did This Chapter Prove?

Everything so far was theory. Three commands made it concrete:

- An image carries its own userland, so `cat /etc/os-release` inside a container reports the distribution the image was built from.
- Images differ by size because they differ in layers, and the base image dominates.
- A container can serve traffic on the host without any installation on the host.

The next chapter installs Docker properly, so the same work can happen on your own machine.

---

## Related

- **[Container Architecture](02-container-architecture.md)** - the kernel sharing, layers, and namespaces behind these commands
- **[Containers: Introduction](01-containers-introduction.md)** - why the bundle matters in the first place
- **[Docker track index](README.md)** - all sessions in order

## 📌 Summary

- Containers are a concept; Docker is the implementation this course uses.
- Docker, Inc. grew out of dotCloud and packaged existing kernel features into usable tooling.
- CE and EE were the two editions in 2022; the naming has since changed.
- Which containers you can run depends on the host kernel; macOS and Windows use a Linux VM for Linux containers.
- Play with Docker gives a free browser-based Linux host with Docker preinstalled.
- `docker run -it <image>` gives an interactive shell; `exit` ends the container.
- `docker container ls -a` shows running and stopped containers.
- `alpine` at ~5 MB versus `python` at ~1 GB shows how much the base layer matters.
- `-d -p 80:80` runs a service detached and publishes its port to the host.
