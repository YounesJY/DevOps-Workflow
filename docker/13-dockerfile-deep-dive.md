---
title: Dockerfile Deep Dive
aliases:
  - Dockerfile instructions
  - ENTRYPOINT vs CMD
  - Docker build arguments
track: docker
session: "04:55:23 - 06:05:38"
source: Docker and Kubernetes course (Arabic)
tags:
  - docker
  - dockerfile
  - build
  - entrypoint
  - build-args
---

# Dockerfile Deep Dive

[Docker track](README.md) · **Previous:** [Containerizing an Application](12-containerizing-an-application.md) · **Next:** [Image Registries](14-image-registries.md)

## 1. What Did the First Dockerfile Leave Out?

The previous chapter built a Flask image with seven instructions: `FROM`, `WORKDIR`, `COPY`, `RUN`, `EXPOSE`, and `CMD`. That is enough to ship a small application, and it is not the whole language.

This chapter fills the gaps, then applies them to a Dockerfile that installs a real distributed system.

| Instruction | First pass | This chapter |
| --- | --- | --- |
| `FROM` | "Choose a base image" | Tags, registries, and the empty base |
| `COPY` | "Copy from the context" | `ADD`, wildcards, trailing slashes, ignore rules |
| `WORKDIR` | "Change directory" | How relative paths accumulate |
| `ENV` | Not covered | Variables that persist into every later step |
| `USER` | Not covered | Running as a non-root account |
| `ENTRYPOINT` | Mentioned only | The other half of `CMD` |
| `ARG` | Not covered | Variables that exist only during the build |
| `SHELL` | Not covered | Which shell executes a `RUN` |
| `LABEL` | Not covered | Metadata with no runtime effect |
| `RUN` | "Execute and commit" | Input, output, and cleanup |

The order below is the order of the questions, not the order of the lecture. The lecture opens with `FROM`, walks every instruction, and ends with the Hadoop build.

---

## 2. `FROM` in Full: Tags, Registries, and `scratch`

`FROM` accepts more than an image name. It accepts a name, an optional tag, an optional registry, or a digest.

```dockerfile
FROM python
FROM python:3.11
FROM ghcr.io/owner/image:1.4
FROM registry.example.com/team/api:2026-11
FROM python@sha256:9f2c1f0a7c5e4b3d2a1f0e9d8c7b6a5f4e3d2c1b0a9f8e7d6c5b4a3f2e1d0c9b
```

| Form | Resolves to |
| --- | --- |
| `python` | `docker.io/library/python:latest` |
| `python:3.11` | That tag in Docker Hub's official library |
| `ghcr.io/owner/image:1.4` | An image in the GitHub Container Registry |
| `registry.example.com/team/api:2026-11` | A private registry, with its host in the name |
| `python@sha256:...` | An exact digest, independent of tags |

The registry host is the first path component when it contains a dot or a colon. That is how Docker distinguishes `ghcr.io/owner/image` from `owner/image` on Docker Hub.

### What is `FROM scratch`?

`scratch` is a reserved name, not an image you can pull. It means an empty base: no layers, no filesystem, no shell, no package manager.

```dockerfile
FROM scratch
COPY app /app
ENTRYPOINT ["/app"]
```

| Property | Consequence |
| --- | --- |
| No filesystem | You supply every file the program needs |
| No shell | `RUN` in shell form is unavailable; `COPY`, `ADD`, `WORKDIR`, `ARG`, `ENV`, `LABEL`, `USER`, `EXPOSE`, `ENTRYPOINT`, and `CMD` still work |
| No libc | The binary must be statically linked, or you must copy the libraries yourself |
| No kernel | The kernel is never in the image; every container uses the host's kernel |

**As taught:** `scratch` is an image with no layers, and all it contains is the kernel of the operating system.

**Current:** `scratch` has no layers and no filesystem, and it contains no kernel. No image contains a kernel: every container runs on the host's kernel. What `scratch` lacks is the userland, which is why a binary copied into it must be statically linked.

**`scratch` is for one static binary and nothing else.** A Go or Rust binary built with `CGO_ENABLED=0` is the typical case. Anything that needs a shell, certificates, or a dynamic loader needs a real base.

> ⚠️ Verify: A dynamically linked binary copied into `scratch` fails at start with `no such file or directory`, which is the loader complaining rather than the binary. Run `ldd app` on the host; `not a dynamic executable` is the answer you want.

---

## 3. `WORKDIR` and Relative Paths

`WORKDIR` sets the directory for the instructions that follow, and persists into the container. It also accumulates.

```dockerfile
WORKDIR /app
WORKDIR src
# now at /app/src
```

| Form | Result from `/app` |
| --- | --- |
| `WORKDIR sub` | `/app/sub` |
| `WORKDIR ./sub` | `/app/sub` |
| `WORKDIR /sub` | `/sub`, because a leading slash resets the path |
| `WORKDIR ..` | `/` |

The rule is ordinary path resolution. A relative path is appended to the current working directory; an absolute path replaces it. The directory is created if it does not exist, including parents.

The instruction that does not work is `RUN cd`:

```dockerfile
RUN cd /app        # changes directory in a shell that exits immediately
WORKDIR /app       # changes the state of the image
```

`RUN cd` costs a layer and leaves nothing behind. `WORKDIR` is the only instruction that moves the build.

---

## 4. `COPY` vs `ADD`

Both copy into the image. `ADD` has two extra behaviors, and both are reasons to prefer `COPY` for ordinary files.

| Behavior | `COPY` | `ADD` |
| --- | --- | --- |
| Copy a local file or directory | Yes | Yes |
| Read from the build context | Yes | Yes |
| Fetch an HTTP or HTTPS URL | No | Yes |
| Extract a local tar archive | No | Yes, for `tar`, `gzip`, `bzip2`, and `xz` |
| Extract a remote tar archive | No | No; the URL is downloaded as a file |
| Predictable result | Yes | Only if you know the two exceptions |

For local files they are the same instruction. That is why `COPY` is the default: there is nothing to remember.

### What does the trailing slash do?

The destination matters when there is more than one source.

```dockerfile
COPY requirements.txt hello.py /app/     # two files into /app
COPY requirements.txt hello.py /app      # error if /app does not exist
COPY src/ /app/src/                      # contents of src, not the directory itself
```

**As taught:** when you copy several files into a directory, add the trailing slash; without it Docker treats the destination as a file name and renames the files.

**Current:** the slash matters, but the behavior depends on the number of sources. With one source, a destination that does not end in a slash is treated as a file name, so the file is written under that name. With several sources, the destination must be a directory, and Docker rejects the build when it does not exist and the path does not end in a slash. A missing directory is created when the destination ends in a slash, including its parents. A trailing slash on the **source** changes nothing: `COPY src /app` and `COPY src/ /app` both copy the contents of `src` into `/app`, not the directory `src` itself.

The wildcard forms follow the same rules:

```dockerfile
COPY *.py /app/           # every Python file in the context root
COPY src/*.json /app/src/ # JSON files one level down
COPY src/ /app/src/       # the whole tree
```

### When is `ADD` justified?

**As taught:** `ADD` copies files that are not in the build context.

**Current:** no instruction can read a local path outside the context. `ADD` can fetch an HTTP or HTTPS URL, and it can extract a local tar archive. Those are the two cases it exists for. A URL that points at a tarball is still downloaded as a file, not extracted, so `ADD https://example.com/app.tar.gz /tmp/` followed by `RUN tar -xzf` is the usual shape.

For downloads, `RUN curl` is usually clearer: you can verify a checksum, and the layer cache is keyed on the command rather than on an unchecked remote file.

---

## 5. What Goes in `.dockerignore`?

The build context is uploaded before the first instruction runs. A `.dockerignore` at the context root removes files from that upload and from every `COPY`.

```gitignore
.git
.gitignore
node_modules
__pycache__
*.pyc
.env
.venv
build/
dist/
Dockerfile
.dockerignore
```

| Pattern | Effect |
| --- | --- |
| `node_modules` | That directory at the context root |
| `**/node_modules` | Every occurrence, at any depth |
| `*.log` | Every log file in the root |
| `!important.log` | Re-include a file excluded by an earlier pattern |
| `temp?` | One-character wildcard, matching `temp1`, `tempa` |

The syntax is the same family as `.gitignore`, with `!` for exceptions. Docker documents the exact grammar; the common patterns above cover most files.

**Exclude what the image does not need.** A context containing `node_modules`, a virtual environment, or a data directory makes every build slower, and `COPY . .` puts all of it into a layer whether the application uses it or not. Excluding `Dockerfile` and `.dockerignore` is allowed: the builder still reads them, but `COPY . .` will not copy them into the image.

> ⚠️ Verify: The file must sit at the root of the context, not next to the Dockerfile. With `docker build -f docker/Dockerfile .`, the context is `.`, so `.dockerignore` belongs in `.`, not in `docker/`.

---

## 6. `LABEL`: Metadata With No Runtime Effect

`LABEL` writes key-value pairs into the image metadata. It does not change the filesystem, does not start anything, and does not affect the container.

```dockerfile
LABEL org.opencontainers.image.title="pyflask"
LABEL org.opencontainers.image.version="1.1"
LABEL org.opencontainers.image.source="https://github.com/example/pyflask"
LABEL org.opencontainers.image.licenses="MIT"
```

| Use | Command |
| --- | --- |
| Read every label | `docker image inspect pyflask:1.1` |
| Read one label | `docker image inspect -f '{{ index .Config.Labels "org.opencontainers.image.version" }}' pyflask:1.1` |
| Filter images by label | `docker images --filter "label=org.opencontainers.image.version=1.1"` |
| Filter containers by label | `docker ps --filter "label=com.example.tier=web"` |

The `org.opencontainers.image.*` keys are the OCI standard, and registries and scanners understand them. A free-form label such as `LABEL owner="platform-team"` is fine for internal filtering.

**Labels are for machines and for people reading `inspect`.** A label is not an environment variable, is not visible to the process, and cannot be used in a `RUN`. Use `ENV` for anything the program reads.

---

## 7. `ENV`: Variables That Travel With the Image

`ENV` sets an environment variable in the image metadata. Every later instruction sees it, and so does the process that starts in the container.

```dockerfile
ENV APP_HOME=/app
ENV APP_PORT=5000
ENV PATH=$PATH:$APP_HOME/bin
```

| Mechanism | Visible during build | Visible at runtime | Survives the step |
| --- | --- | --- | --- |
| `ENV` | Yes, from that line onward | Yes | Yes, stored in `Config.Env` |
| `ARG` | Yes, from that line onward | No | No |
| `RUN export FOO=bar` | Only inside that one shell | No | No |
| `docker run -e FOO=bar` | No | Yes | Only that container |
| `--env-file` | No | Yes | Only that container |

### Why does `export` not work?

Each `RUN` starts a fresh shell. A variable exported in one step dies when that shell exits, so the next step starts without it.

```dockerfile
RUN export APP_MODE=production   # gone when this step ends
RUN echo "$APP_MODE"             # empty
```

`ENV` is different because it is metadata, not process state. It is written into the image, copied through every layer, and applied to the container's environment at start.

### Why does `PATH` need `$PATH`?

The base image already has a `PATH`, and the programs in it depend on that value. Replacing it breaks the image.

```dockerfile
ENV PATH=/opt/hadoop/bin          # replaces PATH; python, apt, and ls may disappear
ENV PATH=$PATH:/opt/hadoop/bin    # appends; the base image's entries remain
```

The same expansion works in later instructions:

```dockerfile
ENV APP_HOME=/app
WORKDIR $APP_HOME
COPY . $APP_HOME
```

Expansion is textual and happens at the point of use. A variable referenced before its `ENV` line expands to an empty string, which is why the definition comes first.

The current syntax is `ENV KEY=value`, which allows several pairs on one line. Quote values that contain spaces.

---

## 8. `USER`: Why Every Container So Far Ran as Root

Every container in the course so far ran as `root`. That is the default, and it is convenient for a demo and wrong for a service.

`USER` sets the account for the rest of the build and for the container process.

```dockerfile
RUN groupadd --system app \
 && useradd --system --gid app --create-home app

COPY --chown=app:app . /app

USER app
CMD ["python", "/app/hello.py"]
```

| Detail | Behavior |
| --- | --- |
| Applies to later `RUN` | Those commands execute as the new user |
| Applies to the runtime | The container's main process starts as that user |
| Does not affect `COPY` | `COPY` still runs as root; use `--chown` to set ownership |
| Requires the account to exist | `USER app` fails at start if `app` was never created |
| Numeric form is safer | `USER 1000:1000` works without `/etc/passwd` and satisfies Kubernetes `runAsNonRoot` |

The lecture compares `USER app` to `su app`. It is simpler than that: it does not start a login shell or read a profile. It changes the identity used for subsequent steps and for the container.

**Create the user before you switch to it.** The account is part of the image, so the `RUN groupadd` and `useradd` lines belong above `USER`, and they cost one layer.

**As taught:** many base images arrive without the user subsystem, so creating a user is not always possible.

**Current:** the mainstream Debian, Ubuntu, and Alpine bases include `useradd` or `adduser`. Only minimal images such as distroless and `scratch` lack them, and there you set a numeric UID because there is no account database to add to.

> ⚠️ Verify: A non-root user cannot bind a port below 1024 unless the process has `CAP_NET_BIND_SERVICE` or the kernel allows unprivileged ports. That is one reason applications in containers listen on 8080 or 5000 rather than 80.

---

## 9. `ENTRYPOINT` and `CMD`: One Command, Two Halves

The two instructions are usually introduced as alternatives. They are not. They combine.

| Instruction | Role |
| --- | --- |
| `ENTRYPOINT` | The executable that always runs |
| `CMD` | The default arguments for that executable, or the default command when there is no `ENTRYPOINT` |

```dockerfile
ENTRYPOINT ["python"]
CMD ["app.py"]
```

A container from that image runs `python app.py`. The pieces concatenate.

| `ENTRYPOINT` | `CMD` | `docker run image` executes |
| --- | --- | --- |
| none | `["python", "app.py"]` | `python app.py` |
| `["python"]` | `["app.py"]` | `python app.py` |
| `["python", "app.py"]` | none | `python app.py` |
| `["/bin/bash", "-c"]` | `["./start.sh"]` | `/bin/bash -c ./start.sh` |

Three rules cover most of the confusion:

- **Only the last `ENTRYPOINT` and the last `CMD` count.** An earlier one in the same Dockerfile is ignored.
- **Neither runs during the build.** They are metadata until a container starts.
- **The shell form of `ENTRYPOINT` ignores `CMD`.** `/bin/sh -c "python app.py"` has no place to append arguments, so use the exec form when the two are meant to combine.

> ⚠️ Verify: Setting `ENTRYPOINT` in a child image clears a `CMD` inherited from the base image. Define `CMD` in the same Dockerfile if you need default arguments.

---

## 10. How Do `docker run` Arguments Interact With Them?

Arguments after the image name replace `CMD`, and they are appended to `ENTRYPOINT`.

```bash
docker run image                    # python app.py
docker run image other.py           # python other.py
docker run image app.py --debug     # python app.py --debug
docker run image bash               # python bash, not a shell
```

The last line surprises people. `bash` did not replace `python`; it replaced `app.py` and became the next argument to the entry point. To replace the executable, use `--entrypoint` and supply the arguments explicitly:

```bash
docker run --entrypoint /bin/bash -it image -c 'echo hello'
```

That explains a command from earlier chapters:

```bash
docker run -it python
```

The Python image's `CMD` is a Python interpreter. `-it` attaches a terminal, so the interpreter starts interactively instead of exiting, and with a TTY it presents a REPL. Nothing overrode anything; the image's default command is simply interactive when it has a terminal.

`CMD` is therefore the part you override for a one-off task, and `ENTRYPOINT` is the part you override only when you mean to change what the image is.

---

## 11. `SHELL`: Which Shell Executes a `RUN`?

The default shell for the shell form is `/bin/sh -c`. `SHELL` changes it for the rest of the build.

```dockerfile
SHELL ["/bin/bash", "-o", "pipefail", "-c"]

RUN curl -fsSL https://example.com/install.sh | bash
```

| Form | Shell used |
| --- | --- |
| `RUN apt-get update` | `/bin/sh -c "apt-get update"` |
| `RUN ["apt-get", "update"]` | No shell; the binary runs directly |
| `SHELL ["/bin/bash", "-c"]` then `RUN ...` | `/bin/bash -c "..."` |

`SHELL` affects every later shell-form instruction, including shell-form `CMD` and `ENTRYPOINT`. The exec form bypasses it entirely.

**As taught:** with `/bin/sh`, a pipeline succeeds if its last command succeeds; with bash, a failure anywhere in the pipeline fails the whole command.

**Current:** neither shell enables `pipefail` by default. The difference he describes appears only when `pipefail` is switched on, which you must do explicitly, as in the example above. Choose bash for its syntax and its options, not for a pipeline guarantee it does not provide by default.

That matters in a build because a pipeline reports the wrong status silently:

```dockerfile
# Reports success if `tar` succeeds, even when the download failed
RUN curl -fsSL https://example.com/app.tar.gz | tar -xz -C /opt

# Fails when either side fails
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
RUN curl -fsSL https://example.com/app.tar.gz | tar -xz -C /opt
```

> ⚠️ Verify: `SHELL` is a build-time instruction. It does not change the container's login shell, and it has no effect on an exec-form `CMD` or `ENTRYPOINT`.

---

## 12. `RUN` Revisited: Layers, Logs, and No Input

`RUN` executes during the build, inside a new layer, and its output goes to the build log. It has one hard limitation and several habits that follow from it.

| Rule | Reason |
| --- | --- |
| No interactive input | There is no terminal during a build; a prompt hangs or fails |
| Every `RUN` is a layer | Split commands cost layers; joined commands cost one |
| A failed `RUN` stops the build | The layer is discarded and the exit code is reported |
| Output is in the log | That is where a missing package or a bad path appears |

The no-input rule is why install commands carry their own answers:

```dockerfile
RUN apt-get update \
 && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends curl \
 && rm -rf /var/lib/apt/lists/*
```

That single line updates the index, installs without prompting, and removes the index in the same layer. Splitting it into three `RUN` lines keeps the index in an earlier layer, where removing it later does not shrink the image.

### How do I debug a failing step?

Put a command that prints the fact you need immediately before the one that fails:

```dockerfile
RUN which java && java -version
RUN /usr/local/hdpbootstrap.sh
```

The output appears in the build log. If `java` is missing, the first line says so, and the failure is no longer ambiguous.

**As taught:** `docker build` starts a temporary container for each step, runs the instruction inside it, commits the container, and removes it.

**Current:** that is the legacy builder. BuildKit, the default since Docker 23.0, uses snapshots instead of temporary containers. The layer model and the cache rules are unchanged; the mechanism is not. `DOCKER_BUILDKIT=0` selects the old builder if you need to see it.

---

## 13. `ARG`: Variables for the Build, Not the Image

`ARG` declares a variable that exists while the image is being built. It is not stored in the image and is not visible to the running container.

```dockerfile
ARG PYTHON_VERSION=3.11
FROM python:${PYTHON_VERSION}

WORKDIR /app
ARG APP_VERSION=dev
RUN echo "$APP_VERSION" > /app/version.txt
```

| Property | `ARG` | `ENV` |
| --- | --- | --- |
| Available during build | Yes, after its line | Yes, after its line |
| Available at runtime | No | Yes |
| Stored in image metadata | No | Yes |
| Can be set at build time | `--build-arg` | No |
| Can be set at run time | No | `-e` or `--env-file` |
| Suitable for secrets | No | No |

A default makes the argument optional:

```bash
docker build -t app:1.2 --build-arg APP_VERSION=1.2 .
docker build -t app:dev .                     # uses the default
```

An `ARG` before the first `FROM` is global and can be used in `FROM` itself. To use it inside a stage, declare it again in that stage. That rule matters once multi-stage builds arrive; in a single-stage file the first declaration is enough.

### Can `ARG` hold a password?

It can, and it should not.

**As taught:** a password in `ARG` is exposed because anyone who reads the Dockerfile can see it.

**Current:** it is also written into the build log and into the image history of any `RUN` that expands it, and it appears on the `docker build` command line, where the process list can see it. Keeping it out of the Dockerfile is not enough. Use a BuildKit secret mount, or inject the value at run time:

```dockerfile
# syntax=docker/dockerfile:1
RUN --mount=type=secret,id=db_password \
    cat /run/secrets/db_password > /dev/null
```

```bash
docker build --secret id=db_password,src=./db_password .
```

A secret mount is available only to that one `RUN` and is not committed to a layer. That is the difference between hiding a value in a file and keeping it out of the image.

> ⚠️ Verify: The legacy builder has no secret mount. On a pre-BuildKit setup, pass credentials at run time through `-e` or a mounted file, and never through `ARG`.

---

## 14. A Real Dockerfile: Hadoop on Ubuntu

The lecture ends with a Dockerfile that installs Hadoop, and it is the first file in the course that looks like production work rather than a demo.

The repository has a `containers` directory with several examples. The one used here is `pseudo-dist`, and its Dockerfile does six things: start from Ubuntu, copy a bootstrap script, copy the configuration tree, define the Java and Hadoop environment, run the bootstrap, and set the command that starts the services.

```dockerfile
FROM ubuntu:latest

WORKDIR /usr/local

COPY hdpbootstrap.sh .
COPY ./src ./src

ENV JAVA_HOME="/usr/local/java"
ENV PATH="/usr/local/java/bin:${PATH}"
ENV HADOOP_HOME=/usr/local/hadoop
ENV HADOOP_CONF_DIR=/usr/local/hadoop/etc/hadoop
ENV HADOOP_MAPRED_HOME=/usr/local/hadoop
ENV HADOOP_COMMON_HOME=/usr/local/hadoop
ENV HADOOP_HDFS_HOME=/usr/local/hadoop
ENV YARN_HOME=/usr/local/hadoop
ENV PATH="/usr/local/hadoop/bin:${PATH}"
ENV PATH="/usr/local/hadoop/sbin:${PATH}"
ENV HADOOP_COMMON_LIB_NATIVE_DIR=$HADOOP_HOME/lib/native
ENV HADOOP_OPTS="-Djava.library.path=$HADOOP_HOME/lib"

RUN chmod +x hdpbootstrap.sh
RUN ./hdpbootstrap.sh

ENTRYPOINT ["/bin/bash", "-c"]
CMD ["/usr/local/src/start-hadoop.sh"]
```

| Instruction | What it contributes |
| --- | --- |
| `FROM ubuntu` | A base with a package manager and a shell |
| `WORKDIR /usr/local` | The directory the rest of the file assumes |
| `COPY hdpbootstrap.sh .` | The install script from the build context into `/usr/local` |
| `COPY ./src ./src` | Hadoop configuration files, already edited, into `/usr/local/src` |
| `ENV JAVA_HOME`, `ENV PATH` | The JVM path and the Java `bin` directory |
| `ENV HADOOP_HOME` | The path Hadoop's own scripts read |
| `ENV HADOOP_CONF_DIR` | The configuration directory the Hadoop daemons read |
| `ENV HADOOP_MAPRED_HOME`, `HADOOP_COMMON_HOME`, `HADOOP_HDFS_HOME`, `YARN_HOME` | The Hadoop and YARN component paths |
| `ENV PATH` | Appends the Hadoop `bin` and `sbin` directories without losing the base image's `PATH` |
| `ENV HADOOP_COMMON_LIB_NATIVE_DIR`, `HADOOP_OPTS` | The native-library directory and the JVM option that points at it |
| `RUN chmod +x` | Makes the script executable |
| `RUN ./hdpbootstrap.sh` | Does the installation once, at build time |
| `ENTRYPOINT` + `CMD` | Starts the services once, at run time |

![VSCode Dockerfile for the pseudo-dist Hadoop image with FROM ubuntu:latest, Hadoop environment variables, and chmod on the bootstrap script at 05:42:17](../notes/images/docker-13-hadoop-dockerfile.png)

*Video frame at 05:42:17: the Hadoop Dockerfile in `containers/pseudo-dist` - `FROM ubuntu:latest`, the `HADOOP_*` environment block, and `RUN chmod +x hdpbootstrap.sh`.*

### What does the bootstrap script do?

The script is the part that would be tedious by hand, and every step is a filesystem change that belongs in a layer.

| Step | Why it is in the script |
| --- | --- |
| `apt-get update` and `upgrade` | Brings the base packages to a known state |
| Install `curl`, `openssh-server`, `software-properties-common` | Prerequisites for the download and for the SSH-based startup |
| Accept the repository warning | The base image's package source is not signed the way `apt` expects |
| Download and extract the JDK | Java is a Hadoop dependency |
| Rename and link the JDK directory | Keeps `JAVA_HOME` stable across versions |
| Download and extract Hadoop | The distribution itself |
| Edit the Hadoop configuration files | The files copied from `src/` need host-specific values |
| Disable IPv6 in `sysctl` | A Hadoop and SSH networking quirk in this setup |
| Set Hadoop's environment variables | The scripts read them from the profile |
| Format the NameNode | A one-time initialization of the Hadoop filesystem |

### Why is the service start in a separate script?

Because a service started during the build does not survive the build. The `RUN` step's shell exits, the step is finished, and the daemon dies with it.

```bash
#!/bin/bash
service ssh start
$HADOOP_HOME/sbin/start-all.sh
```

`start-all.sh` is Hadoop's own launcher: it starts the NameNode, the DataNodes, the ResourceManager, and the NodeManagers. `service ssh start` comes first because the Hadoop scripts reach the other daemons over SSH, even on a single machine.

The split is the general rule:

| Phase | What belongs there |
| --- | --- |
| Build time (`RUN`) | Install packages, download archives, write configuration, compile code |
| Run time (`CMD` or `ENTRYPOINT`) | Start the process that keeps the container alive |

> ⚠️ Verify: The instructor reads this Dockerfile from the repository rather than typing it, and the transcript mangles several names. The frame confirms the path `containers/pseudo-dist`, `FROM ubuntu:latest`, `hdpbootstrap.sh`, and the visible instructions; the final `RUN ./hdpbootstrap.sh`, `ENTRYPOINT`, and `CMD` lines sit below the fold and are reconstructed from the walkthrough.

> ⚠️ Verify: He recalls the base tag as `21.2`, while the frame shows `FROM ubuntu:latest`. Ubuntu has no 21.2 release; the October 2021 release was 21.10, which reached end of life in July 2022. A current build should use a supported LTS such as 22.04 or 24.04.

---

## 15. The Second Dockerfile: Start From a Better Base

While debugging the first build, the instructor runs `java -version` inside the base image and finds that Java is already installed. The Ubuntu base is Debian underneath, and that Debian image already carries a JDK.

The bootstrap script had been installing Java for no reason. The fix is not a smaller script; it is a different base.

```dockerfile
FROM openjdk:8

WORKDIR /usr/local

COPY hdpbootstrap.sh .
COPY ./src ./src

ENV HADOOP_HOME=/usr/local/hadoop
ENV PATH=$PATH:$HADOOP_HOME/bin

RUN chmod +x hdpbootstrap.sh
RUN ./hdpbootstrap.sh

ENTRYPOINT ["/bin/bash", "-c"]
CMD ["/usr/local/src/start-hadoop.sh"]
```

The Java download, extraction, rename, and `JAVA_HOME` setup are gone. The rest of the file is identical, and the second image is built from the same context with a different Dockerfile:

```bash
docker build -t pshadoopdeb -f Dockerfile.db .
```

### How do I know what a base image already contains?

Run it and look.

```bash
docker run --rm -it openjdk:8 bash
java -version
which java
env | grep JAVA
```

| Check | What it tells you |
| --- | --- |
| `java -version` | Whether the runtime is present, and which version |
| `which java` | Where it lives, which is what `JAVA_HOME` must point at |
| `env` | Whether the image already sets `JAVA_HOME` and `PATH` |
| `cat /etc/os-release` | Which distribution the image is built on |
| `docker history openjdk:8` | Which layers you are inheriting, and how large they are |

**Inspect before you install.** Every package you add is a package you have to patch, and a base image that already provides the runtime is both faster to build and smaller than one where you add it by hand.

The trade-off is not one-sided:

| Base | Advantage | Cost |
| --- | --- | --- |
| Official runtime image | Maintained, tested, smaller, already configured | Less control; may include tools you do not need |
| Your own base | Exact control over every package | You own the patching and the build time |
| `scratch` | Smallest possible, no unused packages | You supply the runtime, the certificates, and the user |

The lecture also names the case where the choice is not yours: a security team may require an approved base image, or may require building from `scratch` so every layer can be reviewed. That is a policy decision, and it overrides the convenience argument.

---

## 16. Build Output, and What It Tells You

The Hadoop build produces tens of thousands of lines, because the package manager and the Hadoop installer both print everything they do.

```bash
docker build -t pshadoop . > build.txt 2>&1
echo $?
```

| Redirection | What is captured |
| --- | --- |
| `> build.txt` | Standard output only; errors still appear in the terminal |
| `> build.txt 2>&1` | Both streams, in order |
| `2>&1 \| tee build.txt` | Both streams, still visible while the build runs |

With BuildKit, `--progress=plain` gives the full step output instead of the compact progress display:

```bash
docker build --progress=plain -t pshadoop . 2>&1 | tee build.txt
```

Then read the file instead of scrolling:

```bash
tail -n 40 build.txt
grep -n -i 'error\|failed\|not found' build.txt
```

The exit status is the reliable signal. A build that ends with `0` produced an image, even if the log is enormous; a build that ends with a non-zero status did not, and the last lines name the step that failed.

> ⚠️ Verify: If you pipe the build through `tee`, the pipeline's exit status is `tee`'s unless `pipefail` is set. Use `set -o pipefail` in the shell, or check `docker build` separately, or a failed build can look successful.

---

## 17. What Does the Dockerfile Now Cover?

The instruction set splits cleanly into things that change the image and things that describe the container.

| Build time | Effect |
| --- | --- |
| `FROM` | Chooses the base and its layers |
| `WORKDIR` | Moves the build directory and persists it |
| `COPY`, `ADD` | Add files from the context or a URL |
| `RUN` | Executes a command and records a layer |
| `ENV` | Writes environment variables into the image |
| `ARG` | Declares a variable that exists only during the build |
| `USER` | Sets the account for later steps and for the container |
| `SHELL` | Chooses the shell for shell-form instructions |
| `LABEL` | Writes metadata |
| `EXPOSE` | Documents a port; publishes nothing |

| Run time | Effect |
| --- | --- |
| `ENTRYPOINT` | The executable that always runs |
| `CMD` | Default arguments, or the default command |

Most of the first table is visible in `docker history` or `docker inspect`. `ARG` is deliberately absent from both, and `SHELL` affects only the build. Everything in the second table is metadata that takes effect when a container starts.

A few instructions are outside this chapter and outside the course's demos: `HEALTHCHECK`, `VOLUME`, `ONBUILD`, `STOPSIGNAL`, and multi-stage builds with `COPY --from`. They are worth learning, and none of them is needed to read the files built here.

The durable idea is smaller than the instruction list: **a Dockerfile turns an image into a text artifact.** The file, the build context, and the tag are enough for anyone to reproduce the result, and a change to the file is a reviewable diff rather than a difference in someone's shell history.

The next chapter leaves the machine and asks where the finished image goes.

---

## Related

- **[Containerizing an Application](12-containerizing-an-application.md)** - the first Dockerfile, and the `commit` workflow it replaced
- **[Images Deep Dive](07-images-deep-dive.md)** - layers, tags, and the metadata that `ENV` and `LABEL` write
- **[Containers Deep Dive](09-containers-deep-dive.md)** - one process per container, which is what `ENTRYPOINT` and `CMD` declare
- **[Storage](11-storage.md)** - why the container's writable layer is disposable, and why secrets do not belong in an image
- **[Docker track index](README.md)** - all sessions in order

## 📌 Summary

- `FROM` accepts a registry host and a tag or digest, not only an image name.
- `scratch` is an empty base with no filesystem; the kernel comes from the host for every container.
- A relative `WORKDIR` appends to the current directory; a leading slash resets it, and `RUN cd` persists nothing.
- `COPY` and `ADD` are the same for local files; `ADD` also fetches URLs and extracts local tar archives.
- A trailing slash matters on the destination with multiple sources; on the source it changes nothing.
- `.dockerignore` at the context root keeps files out of the upload and out of every `COPY`.
- `LABEL` writes searchable metadata and has no runtime effect.
- `ENV` is inherited through every layer and reaches the container; `export` inside a `RUN` dies with that shell.
- Append to `PATH` with `$PATH:...` instead of replacing it.
- `USER` changes the identity for later steps and for the container; create the account first and use `--chown` for copied files.
- `ENTRYPOINT` is the executable and `CMD` is its default arguments; only the last of each applies.
- Arguments after the image name replace `CMD` and are appended to `ENTRYPOINT`; `--entrypoint` replaces the executable.
- The default shell is `/bin/sh -c`; `SHELL` changes it, and `pipefail` must be enabled explicitly.
- `ARG` exists only during the build and is not stored in the image; never use it for secrets.
- Installation belongs in `RUN`; starting the service belongs in `CMD` or `ENTRYPOINT`.
- Inspect a base image before installing what it already contains; an official runtime image is often the better base.
