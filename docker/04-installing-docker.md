---
title: Installing Docker
aliases:
  - Docker installation
  - Docker Engine setup
track: docker
session: "01:07:38 - 01:27:17"
source: Docker and Kubernetes course (Arabic)
tags:
  - docker
  - installation
  - linux
---

# Installing Docker

[Docker track](README.md) · **Previous:** [Docker Introduction](03-docker-introduction.md) · **Next:** [Container = Application](05-container-is-application.md)

## 1. What Are the Installation Options?

Three paths, and the host decides which one applies:

| Host | What you install |
| --- | --- |
| macOS | Docker Desktop |
| Windows | Docker Desktop |
| Linux | Docker Engine, installed natively |

There is no Docker Desktop for Linux. On Linux you install the engine and the CLI directly, which is what this chapter does.

Docker Desktop is the bundled product: a VM (on macOS and Windows), the engine, the CLI, and a GUI. On Linux, each of those pieces is separate — and the GUI is optional.

---

## 2. How Do I Install Docker on Linux Without Docker Desktop?

Everything starts at `docs.docker.com`, then the **Docker for Linux** section. From there:

1. Pick your distribution.
2. Follow the distribution's steps - repository setup, then `apt`/`dnf`/`zypper install`.
3. Verify with `docker info`.

The instructor also shows a shortcut: a convenience script maintained by Docker.

```bash
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
```

What the script does:

- Detects the distribution and version.
- Checks the requirements.
- Adds the Docker repository.
- Downloads and installs the binaries.
- Prints anything that failed.

The instructor's framing is honest: the script is not magic, it just automates the manual steps. Reading the distribution-specific instructions once is still worthwhile, because when something breaks the script will not explain why.

> ⚠️ Verify: The convenience script URL and its behaviour change over time, and `get.docker.com` is explicitly documented as intended for development machines, not production. Check the current docs before using it on a server.

---

## 3. Why Does `docker` Need `sudo`?

After a clean install, the first command fails:

```console
$ docker info
Got permission denied while trying to connect to the Docker daemon socket
```

This is not a broken installation. It is the architecture showing itself.

Docker is two components:

| Component | Name | Role |
| --- | --- | --- |
| Client | `docker` | The CLI you type into; sends commands |
| Server | `dockerd` | The daemon; receives commands and does the work |

The client talks to the daemon over a Unix socket, `/var/run/docker.sock`. That socket is owned by `root` and writable only by `root` (and the `docker` group), so an ordinary user cannot send it commands.

With `sudo`, the client runs as root and the socket accepts the connection:

```bash
sudo docker info
```

The output confirms the client and server versions, the number of containers, images, and the storage driver.

![Terminal output from docker info showing containerd and runc versions, Ubuntu 21.10, kernel 5.13, 8 CPUs, and the Docker root directory at 01:15:01](../notes/images/docker-04-docker-info.png)

*Video frame at 01:15:01: the lower half of `docker info` - containerd and runc versions, Ubuntu 21.10, kernel 5.13, and `/var/lib/docker`.*

---

## 4. How Do I Run Docker Without sudo?

Two options, and the instructor covers both:

| Option | Effect |
| --- | --- |
| Work as `root` | Works, and is a bad idea for daily use |
| Add your user to the `docker` group | The intended approach |

The installer creates a `docker` group. Verify it exists:

```bash
getent group docker
```

Then add your account:

```bash
sudo usermod -aG docker $USER
```

`-aG` means *append* to the supplementary group list. Leaving out `-a` would replace your other groups, which is a classic way to break your own account.

The change applies to new login sessions, so log out and back in, or restart the session. Verify:

```bash
docker info
```

No `sudo`, no error.

> ⚠️ Verify: Membership of the `docker` group is equivalent to root on the host, because the daemon runs as root and can mount any path. Use `sudo docker` on shared machines, or a rootless installation. The instructor mentions the convenience, not the risk.

---

## 5. How Are Docker Commands Organised?

Docker groups commands by object type, and the pattern is consistent:

| Object | Command prefix | Examples |
| --- | --- | --- |
| Images | `docker image` | `ls`, `pull`, `push`, `rm`, `inspect` |
| Containers | `docker container` | `ls`, `run`, `start`, `stop`, `rm` |
| Volumes | `docker volume` | `ls`, `create`, `rm` |
| Networks | `docker network` | `ls`, `create`, `rm` |

Older, shorter forms still work (`docker ps`, `docker run`), but the object-first form is easier to remember and harder to misuse.

**The rule:** if the thing you are acting on is an image, the command starts with `docker image`. If it is a container, it starts with `docker container`.

---

## 6. What Does `docker image pull` Do?

```bash
docker image pull fedora
```

The daemon downloads the image layers it does not already have, and reports progress per layer. When it finishes:

```bash
docker image ls
```

| Column | Meaning |
| --- | --- |
| **Repository** | The image name, e.g. `fedora` |
| **Tag** | The variant, e.g. `latest` |
| **Image ID** | A short hash identifying the image |
| **Created** | When the image was built |
| **Size** | Compressed/unpacked size on disk, e.g. ~153 MB |

The full hash behind the short ID is the *digest* covered next.

---

## 7. What Is an Image Digest?

Every image has a cryptographic hash, and the instructor connects it to something you already know.

| System | Hash | Length |
| --- | --- | --- |
| Git | SHA-1 | 40 hex characters |
| Docker | SHA-256 | 64 hex characters |

The digest is content-addressed: it identifies the exact bytes of the image. Two consequences:

- `fedora:latest` can point to a different digest tomorrow, because the tag is a moving label.
- A digest never moves, so pinning by digest is how you get reproducible pulls.

```bash
docker image pull fedora@sha256:<64-hex-digest>
```

> ⚠️ Verify: Registries support both tags and digests, but not every image is multi-arch in the same way; the digest of a multi-arch image refers to the manifest list, not a single platform's layers. Check with `docker image inspect` when pinning matters.

---

## 8. How Do I Create a Container Without Starting It?

`run` is really two operations: create, then start. Docker exposes both.

```bash
docker container create -it fedora
```

| Flag | Meaning |
| --- | --- |
| `-i` | Interactive: keep stdin open |
| `-t` | Allocate a TTY |

This returns a container ID and does nothing else - the container exists but is not running.

```bash
docker container start -i <container-id>
```

`-i` attaches your terminal to the container's stdin, so you land in its shell.

Inside, two checks worth running:

```bash
hostname
cat /etc/hostname
```

Both return the container ID. The container's hostname *is* its ID, unless you override it with `--hostname`.

The instructor also points out what is missing: `ps` is not installed in a minimal Fedora image, so common tools are absent until you install them. The image is deliberately minimal.

---

## 9. What States Can a Container Be In?

| State | Meaning |
| --- | --- |
| `created` | Object exists, process never started |
| `running` | Main process is alive |
| `paused` | Processes frozen (cgroups freezer) |
| `exited` | Main process finished or was stopped |
| `dead` | Removed, pending cleanup |

```bash
docker container ls        # running only
docker container ls -a     # all states
```

This is why `ls` shows nothing after you exit a container, and why `-a` suddenly shows it. The object did not disappear; it changed state.

---

## 10. Why Did `exit` Stop the Container?

Because the shell **was** the container's main process.

```bash
exit
```

1. The shell process exits.
2. PID 1 is gone, so the container has nothing left to run.
3. The container moves to `exited`, and the `docker container start -i` session returns you to the host prompt.

This is the lifecycle rule from the architecture chapter, now visible in practice: a container lives as long as its entry process.

> ⚠️ Verify: The transcript reports an exit code of 127 for this case, which normally means *command not found*. A shell exiting normally returns 0. Confirm the actual code in your terminal with `docker container ls -a`, which shows the exit status.

---

## 11. How Does a Bigger Image Differ?

Pulling Python makes the layer count visible:

```bash
docker image pull python
docker image ls
```

| Image | Layers | Approximate size |
| --- | --- | --- |
| `fedora` | Few | ~153 MB |
| `python` | Many | ~900 MB |

The instructor's read is that the Python image is bigger because it is not a minimal base: it carries a full userland, the interpreter, and the build tooling.

**The layer count is the story.** Pulling a second image that shares layers with the first only downloads the layers it does not have, which is why the first pull is always the slow one.

---

## Related

- **[Docker Introduction](03-docker-introduction.md)** - the same commands run in a browser lab, before installing anything
- **[Container Architecture](02-container-architecture.md)** - why the daemon, the socket, and PID 1 behave this way
- **[Docker track index](README.md)** - all sessions in order

## 📌 Summary

- Linux installs Docker Engine directly; macOS and Windows use Docker Desktop, which includes a Linux VM.
- `get.docker.com` automates the repository setup, but it is a development convenience, not a production installer.
- `docker` is the client; `dockerd` is the daemon; they communicate over `/var/run/docker.sock`.
- The socket is root-owned, hence `sudo` until your user joins the `docker` group.
- Group membership is effectively root access - a trade-off worth knowing.
- Commands are grouped by object: `docker image`, `docker container`, `docker volume`, `docker network`.
- Images are identified by SHA-256 digests; tags are mutable labels, digests are not.
- `create` and `start` are separate operations, and `run` does both.
- Containers move through created, running, paused, exited, and dead; `ls -a` shows them all.
- Container lifecycle equals main-process lifecycle: `exit` from the shell ends the container.
