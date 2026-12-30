---
title: Containerizing an Application
aliases:
  - Dockerfile basics
  - Build an image from a Dockerfile
track: docker
session: "04:22:22 - 04:55:23"
source: Docker and Kubernetes course (Arabic)
tags:
  - docker
  - dockerfile
  - images
  - build
  - layers
---

# Containerizing an Application

[Docker track](README.md) · **Previous:** [Storage](11-storage.md) · **Next:** [Dockerfile Deep Dive](13-dockerfile-deep-dive.md)

## 1. Why Is `docker commit` Not Enough?

The storage chapter ended with a working Flask container and a `docker commit` that turned it into an image. It works, and it cannot be maintained.

| Problem with `commit` | What it costs |
| --- | --- |
| No record of the steps | Nobody can review the build or repeat it |
| Depends on manual order | Two people produce two different images |
| Changes accumulate invisibly | The image drifts and there is no diff |
| Every update is another snapshot | The history becomes a pile of opaque layers |

The missing artifact is not a better command. It is a **file that describes the steps**, so the image can be rebuilt from source instead of copied from a container.

`commit` answers "what does this container contain". A Dockerfile answers "how was it made", and only the second question has a reproducible answer.

---

## 2. What Is a Dockerfile?

A plain text file named `Dockerfile`, with no extension, that lists instructions in the order Docker should perform them.

```dockerfile
FROM python
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY hello.py .
EXPOSE 5000
CMD ["python", "hello.py"]
```

| Property | Detail |
| --- | --- |
| Name | `Dockerfile`, capital D, no suffix. The name is case-sensitive on Linux |
| Content | One instruction per line, with its arguments |
| Comments | Lines starting with `#`, and blank lines, are ignored |
| Order | Executed top to bottom; the order changes the result and the cache |
| Editing | Any text editor; there is no schema and no compile step |

It is closer to a build script than to a configuration file: it says what to do, not what the end state should be.

> ⚠️ Verify: The file must be named `Dockerfile` for `docker build .` to find it. A different name is allowed with `-f`, such as `Dockerfile.dev`, and that is the usual way to keep several variants.

---

## 3. Which Instructions Run at Build Time?

The instructions split into two phases, and the split explains most of the confusion around images.

| Instruction | Phase | Effect |
| --- | --- | --- |
| `FROM` | Build | Chooses the base image and its layers |
| `WORKDIR` | Build | Sets the working directory, creating it if needed |
| `COPY` | Build | Adds files from the build context |
| `RUN` | Build | Executes a command and records the result |
| `EXPOSE` | Metadata | Documents a port; publishes nothing |
| `CMD` | Metadata | Sets the default command for a container started from the image |

`EXPOSE` and `CMD` do not run during the build. They are written into the image's metadata and take effect when a container starts. That is why he puts them at the end: they describe the runtime, and the runtime does not exist yet.

---

## 4. What Does `FROM` Do?

It selects the base image. Every instruction after it operates on that image's filesystem, and every layer it contributes is inherited by the result.

```dockerfile
FROM python
```

The demo uses the unversioned `python` image, which means whatever tag `latest` points to on the day of the build.

| Form | Meaning |
| --- | --- |
| `FROM python` | Whatever `python:latest` resolves to |
| `FROM python:3.11` | A specific minor version |
| `FROM python:3.11-slim` | A specific, smaller variant |
| `FROM python@sha256:...` | An exact digest, the only fully reproducible form |

**As taught:** the demo builds on `python`, with no tag.

**Current:** an untagged name resolves to `latest` at build time, so the image changes whenever the base image does. Pin at least a minor version, use a digest when the build must be reproducible, and prefer a `-slim` variant unless build tools are needed at run time. An unpinned base is the most common reason a build that worked last month fails today.

---

## 5. What Does `WORKDIR` Do?

It changes directory for everything that follows, and it persists into the running container.

```dockerfile
WORKDIR /app
```

| Behaviour | Detail |
| --- | --- |
| Creates the path | Equivalent to `mkdir -p /app` followed by `cd /app` |
| Applies to later instructions | `COPY`, `RUN`, and `CMD` resolve relative paths from here |
| Applies to the container | A shell in the container starts in this directory |
| Repeats cumulatively | `WORKDIR /app` then `WORKDIR src` ends in `/app/src` |

The important distinction is with `RUN cd`:

```dockerfile
RUN cd /app        # affects only this one command, then forgets it
WORKDIR /app       # changes the state of the image itself
```

`RUN cd` is a no-op that costs a layer. `WORKDIR` is the instruction that actually moves you.

---

## 6. What Does `COPY` Do?

It copies files from the build context into the image.

```dockerfile
COPY requirements.txt .
COPY hello.py .
```

| Part | Meaning |
| --- | --- |
| Source | A path inside the build context |
| Destination | A path inside the image, relative to `WORKDIR` if not absolute |
| `.` | The current working directory, which is `/app` here |

Paths are resolved against the **context**, not against the directory containing the Dockerfile. That matters as soon as the Dockerfile is not at the context root.

```dockerfile
COPY . .                 # everything in the context into WORKDIR
COPY app/ /app/          # a subdirectory
COPY --chown=1000:1000 f /app/f   # set ownership while copying
```

**As taught:** `COPY` will not create the destination directory, so create it before copying.

**Current:** Docker creates a missing destination directory, along with any missing parents. What does fail is a source path that does not exist, or a source outside the build context. His advice still holds in one case: the source must exist, and `COPY` will not invent it.

---

## 7. What Is the Build Context?

The context is the set of files sent to the Docker daemon at the start of a build.

```bash
docker build -t asami76/pyflask:v1.1 .
```

The final `.` is the context, not "the folder I happen to be in". It defines the boundary: `COPY` cannot reach outside it, so a parent directory is not available, and moving the Dockerfile does not move the boundary.

| Build form | Context |
| --- | --- |
| `docker build .` | The current directory |
| `docker build ./app` | A subdirectory |
| `docker build -f docker/Dockerfile app` | Dockerfile elsewhere, context still `app` |
| `docker build https://github.com/user/repo.git#main:app` | A git repository, with branch and subdirectory |

That last form is the interesting one: GitHub can hold the source and the Dockerfile, and the daemon can build straight from the URL without a local clone. It is also how CI systems build an image from a pull request.

**Keep the context small.** Everything in it is uploaded before the first instruction runs, so a context containing a virtual environment, `node_modules`, or a large data directory makes every build slow. That is what `.dockerignore` is for.

> ⚠️ Verify: Remote and git contexts are a BuildKit feature. The exact URL syntax is `#ref:subdir`, and the daemon needs network access to the repository.

---

## 8. Why Does the Order of Instructions Matter?

Because each instruction is cached, and a change invalidates that instruction and every instruction after it.

The demo installs dependencies before copying the application code:

```dockerfile
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY hello.py .
```

| What you change | What rebuilds |
| --- | --- |
| `hello.py` | `COPY hello.py` and anything after it |
| `requirements.txt` | `RUN pip install` and everything after |
| Base image tag | Every instruction |

Copying the code first would make one edit to `hello.py` reinstall every dependency, because the `RUN` layer would be invalidated too.

The lecture does not give the reason for the ordering. This is the rule behind it: **order instructions from least volatile to most volatile.** Dependencies change rarely, code changes constantly, and the cache should reflect that.

> ⚠️ Verify: Docker invalidates a cache entry when the instruction or the checksum of the files it copies changes, so a touched file with identical content usually still hits the cache. `docker build --no-cache` rebuilds everything, and `--pull` refreshes the base image.

---

## 9. What Does `RUN` Do?

It executes a command during the build, inside the image being assembled, and commits the result as a layer.

```dockerfile
RUN pip install -r requirements.txt
```

The command runs through a shell, so `RUN echo $HOME` works. The output is printed in the build log, which is how you debug a failing step.

| Form | Example | Behaviour |
| --- | --- | --- |
| Shell | `RUN pip install flask` | Runs as `/bin/sh -c "pip install flask"` |
| Exec | `RUN ["pip", "install", "flask"]` | Runs the binary directly, no shell |

Two consequences worth knowing:

- **Every `RUN` is a layer.** Three separate install commands leave three layers; one command joined with `&&` leaves one. Layers are cheap to keep and expensive to clean up later.
- **A `RUN` that fails stops the build.** The error is in the log at that step, and the layer is discarded.

The demo puts `pip install flask` in `requirements.txt` instead of the Dockerfile. That is dependency management, not Docker: the versions live in a file a developer can edit without touching the build definition.

---

## 10. What Does `EXPOSE` Do?

It documents a port. Nothing more.

```dockerfile
EXPOSE 5000
```

| | `EXPOSE 5000` | `-p 5000:5000` |
| --- | --- | --- |
| Where | Dockerfile, baked into the image | `docker run`, at start time |
| Effect | Metadata and documentation | An actual host-to-container mapping |
| Required to reach the app | No | Yes, unless the host network is used |

`docker image inspect` shows the value under `Config.ExposedPorts`, which is why the instructor checks it there. It is a hint to the next person and to tooling, not a firewall rule.

---

## 11. What Does `CMD` Do?

It sets the command that runs when a container starts from the image, if `docker run` does not supply one.

```dockerfile
CMD ["python", "hello.py"]
```

| Rule | Detail |
| --- | --- |
| Runs at start, not build | It is metadata until a container exists |
| Only one per Dockerfile | The last `CMD` wins; earlier ones are ignored |
| Overridden by arguments | `docker run image bash` replaces `CMD` entirely |
| Not a shell script | It is one command with arguments |

Two forms:

```dockerfile
CMD ["python", "hello.py"]   # exec form: python is PID 1
CMD python hello.py          # shell form: /bin/sh -c is PID 1, python is its child
```

**As taught:** the lecture uses the shell form only.

**Current:** the exec form is preferred, because the application receives signals directly. With the shell form, `docker stop` sends `SIGTERM` to the shell, which may not forward it, and the container waits for the timeout before being killed.

That connects to the rule from earlier chapters: **a container runs one process**. `CMD` is the declaration of which process that is.

> ⚠️ Verify: `ENTRYPOINT` is the companion instruction and is not covered in this chapter. Use `ENTRYPOINT` for the fixed executable and `CMD` for default arguments; `docker run` arguments override `CMD`, not `ENTRYPOINT`.

---

## 12. How Do I Build and Run It?

From the directory containing the Dockerfile:

```bash
docker build -t asami76/pyflask:v1.1 .
docker container run -d -p 5000:5000 --name pyflask asami76/pyflask:v1.1
```

| Flag | Meaning |
| --- | --- |
| `-t name:tag` | Names the image; without it the image is untagged and hard to find |
| `.` | The build context |
| `-d` | Detached, so the terminal returns |
| `-p 5000:5000` | Publishes the port; `EXPOSE` alone does not |

The demo then edits `hello.py`, rebuilds with a new tag (`v1.2`), removes the running container, and starts a new one from the new image. The page changes.

That loop is the point of the chapter. The rebuild is fast because only the instructions after the edited file are re-executed.

A working sequence in full:

```bash
# change code
vim hello.py

# rebuild, new tag
docker build -t asami76/pyflask:v1.2 .

# replace the container
docker container rm -f pyflask
docker container run -d -p 5000:5000 --name pyflask asami76/pyflask:v1.2
```

---

## 13. What Happens During a Build?

The build log reports one step per instruction, and the step numbers are the Dockerfile's lines in order.

```
Step 1/7 : FROM python
Step 2/7 : WORKDIR /app
Step 3/7 : COPY requirements.txt .
Step 4/7 : RUN pip install -r requirements.txt
Step 5/7 : COPY hello.py .
Step 6/7 : EXPOSE 5000
Step 7/7 : CMD ["python", "hello.py"]
```

That is the classic builder's output. BuildKit prints numbered blocks such as `#4 [2/4] RUN pip install -r requirements.txt` instead, but the steps and the order are the same.

![VSCode with Dockerfile and terminal showing docker build Step 4/7 RUN pip install -r requirements.txt and pyflask image tags in the sidebar at 04:39:43](../notes/images/docker-12-build-step-4.png)

*Video frame at 04:39:43: `docker build` at Step 4/7 installs Flask into `pyflask`, with the v1.1 and v1.0 tags listed in the Docker sidebar.*

Each instruction that changes the filesystem produces a layer. The rest produce metadata.

| Instruction | Layer | Why |
| --- | --- | --- |
| `FROM` | No | References existing layers from the base image |
| `WORKDIR` | Yes, when it creates the directory | Filesystem change |
| `COPY` | Yes | Files added |
| `RUN` | Yes | Whatever the command did to the filesystem |
| `EXPOSE` | No | Metadata only |
| `CMD` | No | Metadata only |

**As taught:** `docker build` starts a temporary container for each step, runs the instruction inside it, commits the container, and removes it. That is the "intermediate container" language in the lecture, and it is why early build logs mention containers that never appear in `docker ps`.

**Current:** BuildKit, the default builder since Docker 23.0 (2023), uses snapshots instead of temporary containers. It can be selected explicitly with `DOCKER_BUILDKIT=1` on older versions, and the legacy builder is still reachable with `DOCKER_BUILDKIT=0`. The layer model and the cache rules are unchanged; only the mechanism is.

---

## 14. What Does the Finished Image Look Like?

Two things are stored: layers, and metadata.

```bash
docker image inspect asami76/pyflask:v1.1
docker history asami76/pyflask:v1.1
```

`inspect` shows the metadata the Dockerfile produced:

| Field | Set by |
| --- | --- |
| `Config.Env` | `ENV` |
| `Config.WorkingDir` | `WORKDIR` |
| `Config.ExposedPorts` | `EXPOSE` |
| `Config.Cmd` | `CMD` |

`history` shows the layer stack, one line per filesystem change, with the base image's layers at the bottom.

In the demo, the base Python image contributes nine layers and the four filesystem-changing instructions add four more, for thirteen. The other two instructions, `EXPOSE` and `CMD`, appear as metadata with no size.

> ⚠️ Verify: The exact number of inherited layers depends on the base image and its tag, so the nine-plus-four count is specific to the image built in the video. What is stable is the rule: filesystem instructions add layers, metadata instructions do not.

---

## 15. Where Does This Leave the Workflow?

The chapter reduces containerizing an application to five moves, all of them files in a repository:

| Step | Artifact |
| --- | --- |
| Write the application | `hello.py`, `requirements.txt` |
| Describe the build | `Dockerfile` |
| Build and test locally | `docker build`, `docker run` |
| Tag and share | Image name and tag |
| Deploy elsewhere | `docker pull`, then run |

Because the Dockerfile is text, the whole build is code. Anyone who clones the repository can produce the same image, and the difference between two images is a diff in a file rather than a difference nobody can inspect.

That is the shift he describes: **stop treating the container as a machine you configure, and treat the image as a build artifact you produce.**

The next chapter goes through the remaining Dockerfile instructions, including the ones this first pass left out.

---

## Related

- **[Storage](11-storage.md)** - the `commit` demo this chapter replaces
- **[Images Deep Dive](07-images-deep-dive.md)** - layers, tags, and why the base image is a stack
- **[Containers Deep Dive](09-containers-deep-dive.md)** - one process per container, which is what `CMD` declares
- **[Docker track index](README.md)** - all sessions in order

## 📌 Summary

- `docker commit` preserves a result, not a process, so it cannot be reviewed or reproduced.
- A `Dockerfile` is a plain text file of instructions executed in order.
- `FROM` chooses the base image; pin a version or digest instead of relying on `latest`.
- `WORKDIR` changes directory for later instructions and persists into the container; `RUN cd` does not.
- `COPY` reads from the build context, which is everything sent to the daemon, not just the current folder.
- Instruction order controls the layer cache: install dependencies before copying application code.
- `RUN` executes during the build inside a new layer.
- `EXPOSE` documents a port and publishes nothing; `-p` still does the publishing.
- `CMD` sets the default runtime command, only one applies, and `docker run` arguments override it.
- Prefer the exec form of `CMD` so the application is PID 1 and receives signals.
- `docker build -t name:tag .` builds from the Dockerfile in the context.
- Filesystem instructions create layers; metadata instructions do not.
- BuildKit, the default builder since Docker 23, replaces intermediate containers with snapshots but keeps the layer model.
- The image is a build artifact: code plus Dockerfile plus a tag, reproducible by anyone who clones the repository.
