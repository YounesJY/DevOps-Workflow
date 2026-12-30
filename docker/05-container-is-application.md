---
title: Container = Application
aliases:
  - Container is an application
  - One process per container
track: docker
session: "01:27:17 - 01:43:21"
source: Docker and Kubernetes course (Arabic)
tags:
  - docker
  - containers
  - fundamentals
  - lifecycle
---

# Container = Application

[Docker track](README.md) · **Previous:** [Installing Docker](04-installing-docker.md) · **Next:** [Docker Engine Architecture](06-docker-engine-architecture.md)

## 1. Why Does `docker run` Replace Three Commands?

The previous chapter separated `create` and `start`. This one collapses them.

```bash
docker container run -it python
```

`run` is a shortcut for three operations, in order:

| Step | Equivalent command | When it happens |
| --- | --- | --- |
| 1 | `docker image pull` | Only if the image is not on the host |
| 2 | `docker container create` | Always |
| 3 | `docker container start` | Always |

That is why `run` never failed with "image not found" in the earlier sessions: it pulled first, silently.

**The rule worth remembering:** `run` is the composite command, and `create` plus `start` are the two halves you can still call separately when you need the container to exist before it executes.

---

## 2. Why Does `docker run -it python` Land Me in Python?

Because the image declares what its main command is, and `python` declares the interpreter.

```bash
docker container run -it python
```

The prompt changes to `>>>`, the Python interactive prompt. Nothing was configured: the image's default command is `python3`, so that is what the container's entry process becomes.

This is the same mechanism as `docker run -it alpine` giving a shell - the image decides, not the flag.

> ⚠️ Verify: The default command comes from the image's `CMD` (or `ENTRYPOINT`). `docker image inspect <image>` shows it, and `docker run <image> <command>` overrides it. The transcript demonstrates the effect without naming the metadata.

---

## 3. What Does "Container = Application" Actually Mean?

This chapter's thesis, stated plainly:

**A container is a bundle of one application plus exactly the dependencies that application needs, and nothing else.**

Compare it with the virtual machine the course keeps using as the reference:

| | Virtual machine | Container |
| --- | --- | --- |
| Operating system | Full install: kernel, services, daemons, tools | Only the userland pieces the app calls |
| Extra software | Can hold several applications and services | Holds one application |
| Purpose | A machine you log into and use | A process you start and let run |
| If the application stops | The machine keeps running | The container is finished |

The instructor's phrasing is blunt: *the container is the application*. If the application is gone, the container has no reason to exist.

> ⚠️ Verify: "One application" is a design rule, not a kernel limit. A container can run several processes; the rule exists because a container's lifecycle is bound to its entry process, so extra background processes need deliberate handling.

---

## 4. How Is That Different From a VM With the App Installed?

In the VM, the layers are stacked but independent: the OS boots, then services start, then your application starts. Kill the application and the machine is still there, still booting, still patchable.

In the container, there is no separate machine underneath. The application **is** the running thing, and the filesystem is just what it stands on.

That is why the container's state tracks the application's state, and why `exit` from the shell stops a container whose entry process was that shell.

---

## 5. What Runs Inside a Container That Has No Application?

The `fedora` container from the previous chapter is the clean example: it has no application in it at all. Its content is a distribution's userland on top of the host kernel.

So what keeps it alive?

**A command.** In that case, `bash`.

```bash
docker container run -it fedora bash
```

The shell is not "the container's environment" - it is the container's application, for as long as it runs. That is the minimal case: a container always has a command, even when the command is only a shell.

If no command runs, nothing exists to keep the container in the running state, and the container moves to `exited`.

---

## 6. Which Process Is the Container?

Inside the container, look at the process list:

```bash
ps
```

You see one process, and it is `bash`. Its PID is **1**.

| Fact | Consequence |
| --- | --- |
| The entry command runs as PID 1 | It is the root of the container's process tree |
| PID 1 exiting ends the container | The container's lifetime is that process's lifetime |
| Children are optional | PID 1 can spawn anything, but nothing survives PID 1 |

This is the namespace rule from the architecture chapter, now visible: the container's first process sees itself as PID 1 because the PID namespace renumbers it, not because it is the first process on the host.

---

## 7. Can I Run a Second Process Inside the Container?

Yes, and the distinction it teaches is the important one.

Inside the running container's shell:

```bash
python3
```

Now `ps` shows two processes:

| PID | Command | Role |
| --- | --- | --- |
| 1 | `bash` | The entry process - the container |
| 7 | `python3` | A child, started by the shell |

Leaving the interpreter:

```python
exit()
```

You return to the container's shell. The container keeps running, because PID 1 is still `bash`.

Leaving the shell:

```bash
exit
```

Now PID 1 is gone and the container stops - even though a second process existed a moment ago.

**The lesson:** the container is not "the process count". It is the process tree rooted at PID 1. Extra processes are allowed; they simply do not extend the container's life.

> ⚠️ Verify: The transcript's session 04 reports exit code 127, which normally means *command not found* rather than a clean exit. What matters here is the mechanism - the container's exit status records the exit status of PID 1.

---

## 8. What Happens to Changes I Make Inside a Container?

This is where containers and VMs diverge in a way that surprises people.

Inside the container, run the normal maintenance commands:

```bash
apt-get update
apt-get upgrade
```

They work. The container has a package manager, network access, and a writable filesystem. New files appear, old files change.

![Terminal inside a container prompt root@bd8d14ee0dfa running apt upgrade and unpacking linux-libc-dev at 01:39:43](../notes/images/docker-05-apt-upgrade-in-container.png)

*Video frame at 01:39:43: `apt upgrade` runs inside the container `bd8d14ee0dfa`, fetching a Debian security package into the writable layer.*

But the changes land in a layer **on top of the image**, not in the image:

| Layer | Contents | Writable |
| --- | --- | --- |
| Image layers | The base userland and whatever the image build added | No |
| Container layer | Everything you changed since the container started | Yes |

It is the differencing disk from the architecture chapter, one more time. And it has the same consequence:

**Remove the container and every change goes with it.**

---

## 9. How Do I See What the Container Changed?

Docker can diff the container's writable layer against its image:

```bash
docker container diff <container-id>
```

Each line is a path with a one-letter marker:

| Marker | Meaning |
| --- | --- |
| `A` | Added |
| `C` | Changed |
| `D` | Deleted |

The output is the list of modifications - nothing more. It is a useful way to see what a package upgrade actually touched, and a reminder of how much state lives only in that layer.

---

## 10. Why Does Removing the Container Delete the Work?

Because the container is the application's runtime, not a machine you own.

```bash
docker container rm <container-id>
```

The writable layer is destroyed. The image is untouched, so a new container from the same image starts clean.

To keep the changes you would have to turn them into a new image:

```bash
docker container commit <container-id> my-image:snapshot
```

That is the container equivalent of exporting a configured VM as a template - the operation from the architecture chapter, now with a command.

> ⚠️ Verify: `commit` is taught here because it makes the model concrete. For real work, a Dockerfile is the supported way to build images, and `commit` is discouraged because the result is opaque and not reproducible. The Dockerfile chapter covers this.

---

## 11. Do Images Share Layers Between Them?

Yes, and this is why the second pull is fast.

```bash
docker image pull python
docker image pull python:alpine
```

If the second image is built on layers the host already has, Docker downloads only the layers that are missing. The layer list during the pull shows exactly that: some layers report `Already exists`.

| Situation | What the pull downloads |
| --- | --- |
| First image from a new base | Every layer |
| Image sharing a base with one already present | Only the new layers |
| Same image, already present | Nothing |

**Layers are content-addressed and immutable**, so sharing them is safe. Two images that share a base do not duplicate it on disk.

---

## 12. What Is the Practical Rule?

Everything in this chapter reduces to one sentence, and the instructor repeats it several times:

> A container is an application with its dependencies, and its life is the life of that application.

What follows from it:

- Start containers with `run`; use `create` and `start` when you need the halves.
- The image's default command decides what runs - and `run <image> <command>` overrides it.
- PID 1 is the container; children do not extend its life.
- Changes made inside a container are disposable by design.
- Images share layers, which is why pulling is cheap after the first time.

---

## Related

- **[Installing Docker](04-installing-docker.md)** - the commands and container states this chapter builds on
- **[Container Architecture](02-container-architecture.md)** - the PID namespace and layer model behind PID 1
- **[Docker track index](README.md)** - all sessions in order

## 📌 Summary

- `docker run` = `pull` (if needed) + `create` + `start`.
- An image's default command determines what the container runs; `python` opens the interpreter because that is its command.
- A container bundles one application with only the dependencies it needs - not a full OS.
- Unlike a VM, the container has no life of its own once the application stops.
- Even an "empty" container is running something: `bash` was the application in the Fedora example.
- The entry command runs as PID 1 and is the container; kill it and the container ends.
- Child processes are allowed but do not extend the container's lifetime.
- Changes made inside a container live in a writable layer and disappear with the container.
- `docker container diff` shows added, changed, and deleted files in that layer.
- Images share immutable layers, so a pull downloads only what is missing.
