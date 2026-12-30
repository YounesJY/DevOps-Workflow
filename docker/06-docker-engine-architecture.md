---
title: Docker Engine Architecture
aliases:
  - Docker internals
  - dockerd and containerd
track: docker
session: "01:43:21 - 01:51:17"
source: Docker and Kubernetes course (Arabic)
tags:
  - docker
  - architecture
  - engine
  - containerd
  - runc
---

# Docker Engine Architecture

[Docker track](README.md) · **Previous:** [Container = Application](05-container-is-application.md) · **Next:** [Images Deep Dive](07-images-deep-dive.md)

## 1. What Are the Moving Parts of the Docker Engine?

So far Docker has been one word. This chapter opens it up.

**The engine is a chain, not a program.** Each link exists because the link above it should not do the work below it.

| Layer | Process | Lifetime | Responsible for |
| --- | --- | --- | --- |
| Client | `docker` | One command | Parsing what you typed, calling the API |
| Daemon | `dockerd` | Runs until stopped | API, networking, volumes, builds, auth |
| High-level runtime | `containerd` | Runs until stopped | Images, container lifecycle, supervising shims |
| Shim | `containerd-shim-runc-v2` | One per container | Holding the container open, reporting its exit |
| Low-level runtime | `runc` | Seconds, at start | Creating namespaces, cgroups, and the root filesystem |

The instructor names three of these - daemon, containerd, runc - and treats the client as the other half of the client/server split from the installation chapter. The shim is the one that usually gets left out, and it is the piece that explains the behaviour in section 9.

> ⚠️ Verify: The transcript says every container gets its own `runc`. That is not how it works: `runc` is short-lived and exits once the container process starts. What each container gets is a **shim**. The instructor's diagram is simplified at that point.

---

## 2. Why Is the Client Separate From the Server?

Because they do not have to be on the same machine.

| | Client | Daemon |
| --- | --- | --- |
| Binary | `docker` | `dockerd` |
| Needs root? | No | Yes, for the socket and most operations |
| Talks to | The daemon, over a socket | The kernel, through containerd and runc |

The client is stateless: it reads your command, converts it into an API request, and prints the response. Everything you think of as "Docker doing something" happens on the other side.

The connection is a REST API. Locally it goes over `/var/run/docker.sock`; `DOCKER_HOST` can point the same client at a daemon on another machine. That is why the permission error in the installation chapter was about the *socket*: the client was fine, it just could not reach the server.

> ⚠️ Verify: The transcript implies the client is only local. `docker -H ssh://user@host` and `DOCKER_HOST=tcp://...` are the documented ways to drive a remote engine, with the same commands.

---

## 3. What Does the Daemon Actually Do?

`dockerd` is the server half, and it is the piece that receives every command.

Its job is broader than container execution:

- Serve the HTTP API on the socket.
- Create and manage networks.
- Create and manage volumes.
- Run builds.
- Handle registry authentication.
- Own the high-level objects: images, containers, networks, volumes.

When you run `docker image pull`, `docker container run`, or `docker volume create`, the daemon is what interprets the request and decides what has to happen next.

The instructor describes the daemon as the thing that gives the container access to the kernel. That is the right intuition and the wrong layer: the actual syscalls are made by `runc`, and the daemon only asks for them.

---

## 4. What Does containerd Do?

`containerd` is the supervisor underneath the daemon. Docker delegates to it, and so do Kubernetes and several other tools that do not use `dockerd` at all.

| Responsibility | Detail |
| --- | --- |
| Image management | Pull, push, unpack, and store image layers |
| Container lifecycle | Create, start, pause, stop, delete the runtime side |
| Snapshotting | Prepare the writable layer on top of the image |
| Supervision | Start a shim per container and track it |

The important design fact: **containerd is a separate project with its own API.** It is not a private subroutine of Docker. That is why the same engine can sit under Kubernetes' CRI without Docker in the path.

---

## 5. What Does runc Do?

`runc` is the component that actually makes a container.

It is an implementation of the OCI runtime specification, and its whole job fits in one sentence: **given a filesystem and a config file, create the namespaces and cgroups, then execute the process.**

The steps, in order:

1. Read the OCI bundle: `config.json` plus the root filesystem.
2. Create the namespaces (PID, mount, network, UTS, IPC, user).
3. Create the cgroups and apply limits.
4. Mount and pivot into the container's root filesystem, so the image becomes `/`.
5. Drop capabilities and apply security settings.
6. `exec` the container's entry command as PID 1.
7. Exit.

That last step is the one people miss. `runc` does not stay alive to supervise anything - once the process is running, `runc` has nothing left to do.

So the chain that keeps a container alive is: kernel process → shim → containerd → dockerd. Each level can be restarted without killing the level below it.

---

## 6. What Is the Shim, and Why Does It Exist?

Between containerd and the container sits a small process per container: the shim.

| Problem without a shim | What the shim does |
| --- | --- |
| The container's exit code would be lost when its parent dies | Reaps the process and records the status |
| stdio would break when the parent restarts | Holds the pipes open |
| Restarting containerd would kill containers | Keeps the container alive, independent of its supervisor |

The shim is why you can upgrade or restart Docker and not lose the containers that are already running. It is a small detail with a large operational consequence.

---

## 7. What Happens Step by Step in `docker container run`?

A full trace, with every component in its place:

```bash
docker container run -d nginx
```

1. **Client** parses the command and sends two API calls: create the container, then start it.
2. **Daemon** validates the request: name, ports, mounts, network.
3. **Daemon** checks whether the image is present. If not, it asks containerd to pull it.
4. **containerd** downloads the missing layers and unpacks them into its content store.
5. **Daemon** asks containerd to create a task for the container.
6. **containerd** prepares the writable layer on top of the image, using a snapshotter.
7. **containerd** starts a **shim** for the container.
8. **Shim** invokes **runc** with the prepared bundle.
9. **runc** creates namespaces and cgroups, pivots into the root filesystem, and execs `nginx`.
10. **runc** exits. The shim stays, holding the process and its stdio.

The container is now running as a process tree on the host kernel, with a shim as its parent.

> ⚠️ Verify: The exact number of API calls and where the network endpoint is attached differ slightly between engine versions; the ordering above is the stable part. `docker container run` is create + start, which can be seen with `--detach` and `docker container inspect`.

---

## 8. Where Do Images Come From in That Flow?

The image check is the branch that makes `run` convenient.

| Situation | What happens |
| --- | --- |
| Image present locally | No network access; the container starts from the stored layers |
| Image missing | containerd pulls it from the registry, unpacks it, then the container starts |
| Registry unreachable, image missing | The command fails before any container is created |

The pull happens through containerd, not through the client. The client only sees progress because the daemon streams the events back to it.

That also explains why the first pull of a base image is slow and the second is fast: the layers are already in containerd's store, and the snapshot can be assembled without downloading anything.

---

## 9. What Survives a Daemon Restart?

This is the practical payoff of the architecture, and it surprises people who expect "Docker stopped" to mean "containers stopped".

| Action | Running containers | Can you run new ones? |
| --- | --- | --- |
| `systemctl restart docker` | Keep running | Yes, after the daemon is back |
| Stop `dockerd` | Keep running | No |
| Restart `containerd` | Usually keep running | Depends on the version and setup |
| Reboot the host | Stop, unless restart policies are set | Yes |

The reason is the chain again: containers hang off shims, shims hang off containerd, and only the top link is the daemon. Killing the top does not reach the bottom.

> ⚠️ Verify: This is the behaviour of the default Linux installation. Rootless mode, live-restore being disabled, and some orchestrated setups change it. `dockerd --live-restore` exists precisely to make daemon restarts safe for containers.

---

## 10. How Do I See All of This on a Real Machine?

One command shows the chain:

```bash
ps -ef | grep -E 'dockerd|containerd|shim'
```

What you should find:

| Pattern | What it is |
| --- | --- |
| `dockerd` | The daemon, one process |
| `containerd` | The supervisor, one process |
| `containerd-shim-runc-v2` | One per running container |
| `runc` | Only visible during a start, then gone |

![Terminal running ps -elf | grep docker and ps -elf | grep containerd, showing dockerd and containerd processes at 01:48:35](../notes/images/docker-06-dockerd-containerd-processes.png)

*Video frame at 01:48:35: `ps -elf | grep docker` and `grep containerd` show `/usr/bin/dockerd` and `/usr/bin/containerd` on the host.*

If you look for `runc` while containers are idle and find nothing, the engine is not broken - you are seeing the design. The shims are the processes that persist.

---

## 11. Why Does Any of This Matter Day to Day?

Three reasons, all practical:

- **Error messages name these components.** `runc: ...` means the container failed at creation, before your application started. `containerd: ...` usually means image unpacking or storage. `Cannot connect to the Docker daemon` means the client is fine and the server is not up.
- **Restart behaviour stops being mysterious.** Containers outliving `docker.service` is a design property, not a bug.
- **The boundaries are where other tools plug in.** Kubernetes talks to containerd directly, without `dockerd`, because containerd is the layer that actually owns the runtime.

The instructor's summary is fair: for daily work you can treat the engine as a black box, but the moment something fails, knowing which box failed is what turns a guess into a diagnosis.

---

## Related

- **[Container = Application](05-container-is-application.md)** - the PID 1 and layer model that runc implements
- **[Installing Docker](04-installing-docker.md)** - the client/server split and the socket permissions
- **[Docker track index](README.md)** - all sessions in order

## 📌 Summary

- The engine is a chain: client → daemon → containerd → shim → runc → container process.
- The client only translates commands into API calls; `dockerd` does the work.
- `dockerd` owns the API, networks, volumes, builds, and registry auth.
- `containerd` manages images, snapshots, and container lifecycle, and is a standalone project.
- `runc` creates namespaces and cgroups, pivots into the root filesystem, execs PID 1, and exits.
- The shim is per container and is what keeps containers alive across daemon restarts.
- `docker run` checks the image locally, pulls through containerd if missing, then starts a shim and runc.
- Restarting the daemon leaves running containers alone; stopping it only prevents new ones.
- `ps -ef | grep -E 'dockerd|containerd|shim'` shows the chain; `runc` appears only during a start.
- Error messages name the component that failed, which is the practical value of knowing this.
