---
title: Storage
aliases:
  - Volumes and bind mounts
  - Persistent data in Docker
track: docker
session: "03:47:31 - 04:22:22"
source: Docker and Kubernetes course (Arabic)
tags:
  - docker
  - storage
  - volumes
  - bind-mounts
  - images
---

# Storage

[Docker track](README.md) · **Previous:** [Networking](10-networking.md) · **Next:** [Containerizing an Application](12-containerizing-an-application.md)

## 1. What Are the Two Kinds of Data in a Container?

The chapter opens with a distinction that decides everything else:

| Kind | Lives | Survives the container? | Example |
| --- | --- | --- | --- |
| **Non-persistent** | The container's writable layer | No | Logs, temp files, anything you `cp` in |
| **Persistent** | Outside the container | Yes | Database files, user uploads, source code |

The first kind is what containers are designed around. The second is what real applications need, and it is the problem this chapter solves.

---

## 2. Where Does the Writable Layer Live?

It is a directory on the Docker host, not a file inside the container.

The image is read-only layers; when a container starts, Docker adds one more layer on top, writable. That layer is what you modify: install packages, write files, produce logs.

```
/var/lib/docker/overlay2/<layer-id>/diff
```

![Terminal inside /var/lib/docker/overlay2 showing a layer directory with diff and link at 03:53:20](../notes/images/docker-11-overlay2-layer.png)

*Video frame at 03:53:20: the overlay2 layer directory on the host contains `diff` and `link`.*

The demo makes it concrete: create a file inside the container's `/tmp`, then look at that directory on the host and find the same file.

| Action | Effect on the layer |
| --- | --- |
| `docker container stop` | Still there |
| `docker container start` | Still there, changes preserved |
| `docker container rm` | Deleted with the container |

**The layer's lifetime is exactly the container's lifetime.** It is created with the container and removed with it, which is why nothing you do inside a container survives a `rm`.

> ⚠️ Verify: The exact path depends on the storage driver - `overlay2` uses `overlay2/<id>/diff`, while `btrfs`, `zfs`, and `devicemapper` lay it out differently. Reading it requires root, and editing it by hand is not supported.

---

## 3. Why Is That Layer Not Enough?

Two cases the instructor names, and they cover most real systems:

- **A data container.** A database writes its files to the filesystem. If removing the container removes the database, the container is unusable.
- **Shared data between containers.** A web container and a database container that must see the same files, or several containers that must read the same uploads.

Neither works if the data lives only in one container's private layer. The data has to live somewhere with a life of its own.

---

## 4. What Is a Bind Mount?

A bind mount maps a host directory into a container.

```bash
docker container run -it \
  -v "$HOME/docker-work/code:/app/code" \
  python
```

| Part | Meaning |
| --- | --- |
| `$HOME/docker-work/code` | Absolute path on the host |
| `/app/code` | Path inside the container |
| `-v` | The mount flag, `host:container` |

It is a mount, not a copy:

- A file created inside the container appears on the host immediately.
- A file changed on the host appears inside the container immediately.
- Removing the container leaves the host directory untouched.

That last property is the fix for the `docker cp` loop from the networking chapter: edit the file on the host, run it in the container, see the change, with no copy step.

> ⚠️ Verify: `-v` with a relative path fails; the host side must be absolute. `--mount type=bind,source=...,target=...` is the more explicit form and gives better errors. Docker creates the container-side directory if it does not exist, but not the host-side one.

---

## 5. When Should I Use a Bind Mount?

| Situation | Bind mount fits |
| --- | --- |
| Editing code while a container runs it | Yes - the classic development loop |
| Configuration files from the host | Yes - drop a config in, restart the container |
| Host paths that already exist | Yes - logs, certificates, data directories |
| Data that must move between hosts | No - use a volume with a driver |
| Anything you want Docker to manage | No - use a volume |

The trade-off is honesty about coupling: a bind mount ties the container to a path on this specific host. That is fine for development and fragile in production.

---

## 6. What Is a Volume?

A volume is a directory that Docker creates and manages.

```bash
docker volume create myvol
docker container run -it -v myvol:/app/code python
```

The difference from a bind mount is where it lives:

| | Bind mount | Volume |
| --- | --- | --- |
| Location on host | Any path you choose | Docker's own directory |
| Path known in advance | Yes | Abstracted; use `inspect` |
| Created by | You | Docker |
| Lifetime | Independent of containers | Independent of containers |
| Backed by | The host filesystem | A driver - local, NFS, SAN, cloud |

Under the default driver, a volume is a directory under `/var/lib/docker/volumes/<name>/_data`. You are not supposed to care: the volume has a name, and the name is the handle.

**The key property:** a volume outlives every container that mounts it. Remove all the containers, and the volume and its data are still there.

---

## 7. How Do Bind Mounts and Volumes Compare?

| Question | Bind mount | Volume |
| --- | --- | --- |
| Do I need to know a host path? | Yes | No |
| Does Docker manage it? | No | Yes |
| Works with `docker volume ls` | No | Yes |
| Backup | Copy the directory | Copy the volume |
| Portable across hosts | No | With a driver, yes |
| Best for | Development, config, host data | Application data, databases, shared state |

The instructor's recommendation is the conventional one: **volumes for data, bind mounts for code and configuration.**

---

## 8. How Do I Manage Volumes?

The volume commands mirror the other object types.

```bash
docker volume ls
docker volume inspect myvol
docker volume rm myvol
docker volume prune
```

| Command | Effect |
| --- | --- |
| `ls` | Lists volumes, including anonymous ones created by `-v /path` |
| `inspect` | Shows the mountpoint and driver |
| `rm` | Removes one volume; fails if a container uses it |
| `prune` | Removes all unused volumes |

`prune` deserves a warning: an unused volume is not the same as a useless one. A database volume is unused whenever its container is stopped and removed, and pruning it deletes the data.

> ⚠️ Verify: `docker volume prune` asks for confirmation unless `-f` is given, and it removes only volumes not referenced by any container. Anonymous volumes from `-v /path` are the ones it tends to collect.

---

## 9. Can a Volume Live Outside the Host?

Yes, and that is where the abstraction pays off.

The `local` driver stores data on the host. Others point a volume at storage that exists elsewhere:

| Driver type | Backing store |
| --- | --- |
| `local` | A directory on the host |
| NFS | A network share |
| Cloud block/file storage | EBS, Azure Disk, GCE PD, and similar |
| SAN | Enterprise storage arrays |

The container's view does not change: it sees a directory at the mount path and reads and writes normally. Where the bytes actually live is the driver's problem.

That is also the escape hatch from section 5's complaint: a volume with a network driver is not tied to one host, so it can follow a container that moves.

> ⚠️ Verify: Third-party volume plugins are installed as Docker plugins and are increasingly deprecated in favour of CSI drivers in Kubernetes. For Swarm, the volume must exist on every node that might schedule the task.

---

## 10. How Do I Turn a Container Into an Image?

The second half of the chapter is a different problem: not where data lives, but how to preserve a *configured* container.

The workflow:

1. Start from a base image.
2. Install what the application needs.
3. Write the application code.
4. Get it running.
5. Turn the container into an image.

The demo uses Flask, which the instructor admits he does not know well and takes straight from the official quickstart:

```bash
docker container run -it --name python-flask python bash
```

Inside:

```bash
pip install flask
cat > hello.py <<'EOF'
from flask import Flask
app = Flask(__name__)

@app.route("/")
def hello():
    return "Hello from Flask!"

app.run(host="0.0.0.0", port=5000)
EOF

python hello.py
```

Flask prints its development-server warning and listens on port 5000. That is the container running a real application.

Then, from the host:

```bash
docker container commit python-flask asami76/pyflask:v1.0
```

| Argument | Meaning |
| --- | --- |
| `python-flask` | The container to snapshot |
| `asami76/pyflask:v1.0` | The repository and tag to create |

The new image appears in `docker image ls`, and a container from it starts with Flask already installed and the code already present:

```bash
docker container run -it -p 5000:5000 asami76/pyflask:v1.0 python /app/hello.py
```

Browsing `localhost:5000` returns the page, served by the Flask dev server inside the container.

---

## 11. Why Is `commit` Not the Right Way to Build Images?

It works, and it is the wrong default. The instructor states the reason directly: **a commit records the result, not the process.**

| Problem | Consequence |
| --- | --- |
| No record of the steps | Nobody can review or reproduce the build |
| Depends on manual order | Two people get two different images |
| Changes accumulate invisibly | The image drifts with no diff |
| Updating means re-committing | Every change creates another opaque snapshot |

His example is concrete: someone else wants to change the page. They start a container from your committed image, edit the file inside, commit again, and now there are two images that differ in a way nobody can inspect.

The fix is a file that describes the build, which is the next chapter: the Dockerfile.

> ⚠️ Verify: `commit` does record a history entry and can accept `--change` flags, but it still cannot express the build reproducibly. It is documented for debugging and for saving state, not for building production images.

---

## Related

- **[Containers Deep Dive](09-containers-deep-dive.md)** - the writable layer and why `rm` loses everything
- **[Networking](10-networking.md)** - `docker cp` and the loop this chapter fixes
- **[Docker track index](README.md)** - all sessions in order

## 📌 Summary

- Container data is either in the writable layer (ephemeral) or outside the container (persistent).
- The writable layer is a directory on the host, created with the container and deleted with it.
- Databases and shared data need storage that outlives the container.
- A bind mount maps a host path into a container; changes sync both ways and survive removal.
- Bind mounts suit code, configuration, and host data; they tie the container to one host.
- A volume is Docker-managed storage under `/var/lib/docker/volumes`, addressed by name.
- Volumes outlive containers and are the recommended place for application data.
- `ls`, `inspect`, `rm`, and `prune` manage volumes; `prune` deletes unused data without mercy.
- Volume drivers let a volume point at NFS, SAN, or cloud storage, so it is not tied to one host.
- `docker commit` turns a container into an image, preserving everything you installed and wrote.
- `commit` records the result, not the steps, so it is not reproducible - which is what the Dockerfile replaces.
