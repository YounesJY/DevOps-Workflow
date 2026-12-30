---
title: Docker in VSCode
aliases:
  - Docker extension
  - Docker GUI
track: docker
session: "02:37:17 - 02:48:28"
source: Docker and Kubernetes course (Arabic)
tags:
  - docker
  - vscode
  - tooling
---

# Docker in VSCode

[Docker track](README.md) · **Previous:** [Images Deep Dive](07-images-deep-dive.md) · **Next:** [Containers Deep Dive](09-containers-deep-dive.md)

## 1. Why Use VSCode for Docker at All?

Because the terminal output is getting crowded, and the same objects are easier to see as a list.

The instructor's framing is pragmatic: everything in this session can be done with the CLI, and the extension adds no capability. What it adds is a panel where images, containers, and their state are visible at once, with the common actions one right-click away.

| | CLI | VSCode extension |
| --- | --- | --- |
| See all containers and states | `docker container ls -a` | Tree view, running ones marked |
| Start, stop, restart | Separate commands | Context menu |
| Get a shell | `docker exec -it ... sh` | Attach Shell |
| Inspect | `docker image inspect` | Hover or Inspect panel |
| Speed | Fast once memorised | Fast while learning |

The honest summary: it is a convenience layer over the API, and it is a good one while you are still learning the object model.

> ⚠️ Verify: The extension is `ms-azuretools.vscode-docker`, and its panel layout has changed since 2022 - the Docker view is now in the activity bar with Containers, Images, Registries, Networks, Volumes, and Contexts sections. The actions described below still exist, in different places.

---

## 2. What Do I Need Before It Works?

The extension is a client, so the engine must already be installed and running.

| Requirement | Why |
| --- | --- |
| Docker Engine or Docker Desktop | The extension talks to the daemon |
| The Docker extension | The UI |
| Access to the socket | Same permission problem as `sudo`, in GUI form |

If `docker info` works in a terminal, the panel will populate. If it does not, the panel shows an error, and the fix is the one from the installation chapter - the daemon is down or your user is not in the `docker` group.

> ⚠️ Verify: On Linux with a snap or rootless install, the extension may need the socket path configured explicitly, because it looks in `/var/run/docker.sock` by default.

---

## 3. How Do I Open a Project Folder?

The course creates a working directory so the examples have somewhere to live.

```bash
mkdir docker-work
cd docker-work
code .
```

`code .` opens the current directory in VSCode. The folder matters later, when the same project holds a Dockerfile and a Compose file, and the extension can build from the files in the workspace instead of from a command line in your head.

---

## 4. What Does the Docker Panel Show?

The panel is a tree of the same objects the API exposes.

| Section | Contains | Useful actions |
| --- | --- | --- |
| Containers | Running and stopped, grouped by state | Start, stop, restart, attach, remove |
| Images | Pulled images, with tags | Run, run interactive, inspect, remove |
| Registries | Docker Hub and any logged-in registries | Search, pull |
| Networks | Bridge, host, none, and yours | Inspect, create |
| Volumes | Named volumes | Inspect, remove, prune |

Two details that make it more useful than a `ls`:

- **State is visual.** A running container stands out; a stopped one does not. That is the same information as the `STATUS` column, presented so you do not have to read it.
- **Hover shows the summary.** For an image, that includes the exposed ports and the base it was built from - the `inspect` fields from the previous chapter, without the JSON.

For a container, the panel also tells you which image it came from, which is the question people ask most often when a container is misbehaving.

![VSCode Docker sidebar listing containers and images beside an open Dockerfile and the Getting Started with Docker page at 02:40:00](../notes/images/docker-08-vscode-docker-panel.png)

*Video frame at 02:40:00: the Docker sidebar lists local containers and images next to a Dockerfile tab in the editor.*

---

## 5. What Does "Run Interactive" Actually Do?

It is `docker run -it` with the terminal wired into the editor.

Right-click an image → **Run Interactive**:

1. The extension creates a container from that image.
2. It starts it with an interactive TTY.
3. It opens a terminal panel inside VSCode attached to that container.
4. The container appears in the tree, running.

So a Python image gives you a Python prompt, and an Ubuntu image gives you a shell - the image's default command decides, exactly as it did in session 05. The difference is only where the terminal lives.

The generated container gets the usual random name, which the panel shows. Rename it with `--name` when you care, or address it by ID.

---

## 6. How Do I Attach to a Running Container?

Two paths, and they differ in what they do to the container.

| Action | Effect | CLI equivalent |
| --- | --- | --- |
| **Attach** | Connects to the existing main process's stdio | `docker attach <container>` |
| **Attach Shell** | Starts a new shell process inside | `docker exec -it <container> sh` |
| **Run Interactive** | Creates and starts a new container | `docker run -it <image>` |

The distinction matters: attaching to a container whose main process is not a shell gives you a stream you cannot type into, and detaching can stop the container. `exec` starts a second process and leaves the first alone.

**In practice, attach a shell, not the process.** It is what the CLI habit `docker exec -it <name> bash` encodes, and it is the safe default.

> ⚠️ Verify: Whether `bash` exists inside depends on the image; Alpine has `sh` and no bash. `docker exec -it <name> sh` is the portable form.

---

## 7. How Do I Delete Containers and Images?

This is the part of the session with a real command worth learning.

List only the IDs:

```bash
docker image ls -q
```

Feed them to `rm`:

```bash
docker image rm $(docker image ls -q)
```

The shell expands the command substitution into a list of IDs, so one call removes every image. The instructor demonstrates capturing the output in a variable first, which is the same idea written out step by step.

Two caveats that turn this from a trick into a trap:

- **Images in use cannot be removed.** If a container - running or stopped - references an image, `rm` fails for that image and the rest of the list still gets removed.
- **It removes everything, including images you wanted.** There is no confirmation and no undo; the next pull downloads them again.

The safer equivalents:

```bash
docker image prune          # dangling images only
docker image prune -a       # all unused images
docker container prune      # all stopped containers
```

In the VSCode panel the same operations are **Remove** and **Prune**, with a confirmation dialog.

---

## 8. Which Linux Skills Does Docker Assume?

The instructor interrupts the Docker material to say something he clearly means: this stack assumes you can work in a Linux shell.

| Skill | Where it shows up in Docker |
| --- | --- |
| Files and directories | `COPY`, volumes, bind mounts |
| Users and groups | The `docker` group, `USER` in a Dockerfile, file ownership |
| Permissions | Why a mounted file is unreadable inside the container |
| Processes and signals | PID 1, `SIGTERM`, `docker stop` |
| Environment variables | `ENV`, `-e`, configuration |
| Pipes and redirection | `docker logs`, `docker exec`, the `$(...)` above |

He names data engineering as the reason: containers are the delivery vehicle for that work, and the Linux layer is not optional. He also offers to record a separate video on the commands, which tells you how often this gap shows up.

The practical reading: if `docker` commands feel like memorised incantations, the missing knowledge is usually the shell, not Docker.

---

## 9. Where Do the Image Commands Stand?

The session closes with an inventory, which is a useful checkpoint before the containers chapter.

| Command | Covered in | Purpose |
| --- | --- | --- |
| `docker image pull` | 04, 07 | Download layers |
| `docker image ls` | 04, 07 | List with tags and sizes |
| `docker image inspect` | 07 | Config, history, ports |
| `docker image rm` | 08 | Delete, or delete in bulk |
| `docker manifest inspect` | 07 | The platform table behind a tag |
| `docker buildx` | later | Multi-platform builds |

Most of the image toolkit is now on the table. The build commands arrive with the Dockerfile chapter, which is where the course stops consuming images and starts producing them.

---

## Related

- **[Images Deep Dive](07-images-deep-dive.md)** - the image model this UI is a window onto
- **[Container = Application](05-container-is-application.md)** - why "Run Interactive" gives you the image's default command
- **[Docker track index](README.md)** - all sessions in order

## 📌 Summary

- The VSCode Docker extension is a GUI over the same daemon API; it adds convenience, not capability.
- It needs a running engine and socket access, the same requirements as the CLI.
- The Docker panel lists containers by state, images by tag, plus registries, networks, and volumes.
- Hovering an image shows its exposed ports and base image without opening JSON.
- **Run Interactive** is `docker run -it`, with the terminal inside the editor.
- **Attach Shell** is `docker exec -it`, which is safer than attaching to the main process.
- `docker image rm $(docker image ls -q)` removes all images at once and fails on ones in use.
- `prune` is the safer bulk operation, and it exists for containers, images, networks, and volumes.
- Docker assumes working knowledge of Linux files, users, permissions, processes, and pipes.
- The image toolset is nearly complete; `buildx` and the build commands come with the Dockerfile chapter.
