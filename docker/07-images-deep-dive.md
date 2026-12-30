---
title: Images Deep Dive
aliases:
  - Docker images explained
  - Tags, registries, manifest lists
track: docker
session: "01:51:17 - 02:37:17"
source: Docker and Kubernetes course (Arabic)
tags:
  - docker
  - images
  - registries
  - layers
  - containers
---

# Images Deep Dive

[Docker track](README.md) · **Previous:** [Docker Engine Architecture](06-docker-engine-architecture.md) · **Next:** [Docker in VSCode](08-docker-in-vscode.md)

## 1. What Is an Image, Exactly?

The course has used the word since session 02. This chapter defines it precisely, and the definition has two halves.

**An image is a description plus a stack of files.**

| Half | What it holds | Where it lives |
| --- | --- | --- |
| **Metadata** | The base it started from, what was installed, which files were copied, which port to expose, which command to run | The image config and manifest |
| **Layers** | The actual filesystem content: files added, changed, or deleted | The layer blobs |

The metadata is what makes the image reproducible. The layers are what make it usable. Neither is the image on its own.

The instructor's phrasing is that the image is "the description of the template" - it records the steps that produced the filesystem, and the layers hold the result of those steps.

> ⚠️ Verify: The transcript calls the description "the image file". Technically it is the image **config** (a JSON document) plus a **manifest** that lists the layer digests. `docker image inspect` shows the config; `docker manifest inspect` shows the manifest.

---

## 2. What Is the Difference Between Buildtime and Runtime?

This is the distinction the chapter returns to most often, and it explains a lot of later behaviour.

| Phase | When | What happens | Where it ends up |
| --- | --- | --- | --- |
| **Buildtime** | While the image is being built | Packages installed, files copied, users created, ports declared | Baked into a new layer |
| **Runtime** | While a container from that image runs | Processes start, files change, services listen | The container's writable layer, then discarded |

Anything in the first column becomes part of the image and ships with it. Anything in the second exists only for the life of that container.

The practical rule that follows: **do at buildtime everything that can be known in advance**, because runtime work is repeated on every start and lost on every removal.

---

## 3. Why Should Images Be Small?

Because you are not supposed to work inside the base image at all.

The instructor's argument, in his own order:

1. A base image is a starting point, not a workplace.
2. You pull it, build on it, and produce your own image.
3. So the base should carry the minimum needed, not a full desktop.

His analogy is the Windows VM template: nobody installs a full Windows system with every tool just to have Windows. You take the base install, add what the workload needs, and keep the template clean.

| Image | Approximate size | Character |
| --- | --- | --- |
| `alpine` | ~5 MB | Minimal userland, built to be small |
| `ubuntu` | ~30-80 MB | Full distribution userland |
| `fedora` | ~150-200 MB | Full distribution userland |
| Language and platform images | hundreds of MB to GB | Base plus runtime, toolchain, libraries |

The range is the point. Image size is a design choice you make at the base layer, and everything above it inherits that choice.

> ⚠️ Verify: Sizes move with tags and versions; the figures above are orders of magnitude, not current measurements. `docker image ls` on your host is the only number that matters.

---

## 4. What Is a Base Image For?

A base image supplies the userland the application expects, without the kernel, which comes from the host.

| Base image | Use it when |
| --- | --- |
| `alpine` | You want the smallest possible result and can live with musl libc |
| `ubuntu` / `debian` | You need glibc, apt, and familiar tooling |
| `fedora` / `centos` | Your application targets the RHEL family |
| Language images (`python`, `node`, `openjdk`) | You want the runtime preinstalled and versioned |

The choice is not cosmetic. It decides the package manager, the libc, the available binaries, and the final size - and switching later means rebuilding everything above it.

---

## 5. How Do Repository, Tag, and Image Name Relate?

This is the vocabulary that makes the rest of the chapter readable.

| Term | Meaning | Example |
| --- | --- | --- |
| **Registry** | A server that stores many repositories | Docker Hub, GHCR, a private registry |
| **Repository** | All versions of one image | `ubuntu` |
| **Tag** | A label pointing at one version in that repository | `20.04`, `latest` |
| **Image name** | Repository plus tag | `ubuntu:20.04` |

The repository is the git-repository analogy the instructor uses: one project, many commits, and a tag is the label you put on a specific commit so you can find it again.

```
registry/account/repository:tag
docker.io/library/ubuntu:22.04
```

When the registry and account are omitted, Docker fills them in: `ubuntu` means `docker.io/library/ubuntu`, and the tag defaults to `latest`.

> ⚠️ Verify: The transcript says a tag is a version number you choose freely. That is true - tags are just strings - but registry conventions matter: `latest` has a specific default meaning, and some tooling assumes semantic versions.

---

## 6. What Does `latest` Mean, and What Is an Official Image?

Two separate conventions that both live in the name.

**`latest`:** when you omit the tag, Docker adds `latest`. The instructor describes it as "the last version in the repository", which is the intended convention, not a guarantee.

**Official images:** `python`, `ubuntu`, `nginx` with no account prefix are maintained by Docker or the vendor. Anything else needs the account name:

| Name | Resolves to | Meaning |
| --- | --- | --- |
| `python` | `library/python` | Official image |
| `alpine` | `library/alpine` | Official image |
| `asami76/hadoop-sudo` | That user's repository | Community image, maintained by its author |

Typing `docker image pull hadoop-sudo` does not find the community image, because the account prefix is part of the address. `asami76/hadoop-sudo` does.

> ⚠️ Verify: `latest` is simply the default tag. It can point at an old build, and many official images keep it in sync with their newest stable release only by policy. Pin a specific tag or digest when reproducibility matters.

---

## 7. What Is a Registry?

A registry is the server side of image distribution.

| Registry | Who runs it | Typical use |
| --- | --- | --- |
| Docker Hub | Docker, Inc. | Public images, the default |
| GitHub Container Registry (GHCR) | GitHub | Images next to source code |
| Cloud registries (ECR, GCR, ACR) | Cloud providers | Private images inside one cloud |
| Self-hosted (`registry:2`) | You | Air-gapped or internal distribution |

The structure inside a registry mirrors the name: registry → repositories → tags → image manifests → layers.

![Xournal sketch of the hub.docker.com registry drawn as a box containing repositories such as ubuntu at 01:59:40](../notes/images/docker-07-registry-repos.png)

*Video frame at 01:59:40: the whiteboard draws `hub.docker.com` as a registry box holding repositories.*

The instructor's demo is Docker Hub itself: searching, opening a repository, reading its README (a Markdown file, rendered like a GitHub README), and checking the tag list and the pull counts. The pull count is a rough proxy for how widely an image is trusted.

---

## 8. What Is a Manifest List, and Why Does `docker pull` Know My Architecture?

This is the most interesting mechanism in the chapter, and the one that answers a question people rarely ask: how does `docker pull python` know whether you want Linux or Windows, amd64 or arm64?

**A manifest list (an OCI index) is a table of platform-specific manifests.**

```
python:3.11  (manifest list)
├── linux/amd64    → manifest → config + layers
├── linux/arm64    → manifest → config + layers
├── linux/s390x    → manifest → config + layers
└── windows/amd64  → manifest → config + layers
```

When you pull a tag, the registry returns the list. The engine reads your host's OS and architecture, picks the matching entry, and only then downloads that platform's config and layers.

Consequences worth knowing:

- The image you pull is not one blob; it is a selection made per host.
- Layers can be shared between platforms where the content is identical.
- A tag that has no entry for your platform fails at pull time, not at run time.

> ⚠️ Verify: The transcript describes the manifest list as a "manifest file" with several images. That is the right idea. The exact format is the OCI image index, and `docker manifest inspect <image>` prints it.

---

## 9. How Do Layers Combine Into One Filesystem?

The chapter revisits layers with a concrete arithmetic example.

Take three layers:

| Layer | Content | Change |
| --- | --- | --- |
| 1 | Files 1, 2, 3 | Base userland |
| 2 | Files 4, 5, 6 | Added on top |
| 3 | File 7, and a modified version of file 5 | Added and modified |

The container sees the **union** of all three, with the topmost version of each path winning:

```
/  1  2  3  4  5*  6  7
```

`5*` is the version from layer 3, not layer 2. The lower copy still exists in its layer, but it is hidden.

Rules that follow:

- A layer never modifies the layer below it; it shadows it.
- Deletion is also a kind of shadowing - a whiteout entry hides the file.
- Order matters, so the same files applied in a different order produce a different filesystem.

The instructor maps this back to the VM world one more time: base disk, then differencing disk, then another differencing disk, each a delta on the one before.

---

## 10. Can One Container Run Several Services?

The chapter's second half is a demo that appears to break the "one process per container" rule, and the instructor addresses it directly.

**The demo:** a Hadoop image, pulled from Docker Hub.

```bash
docker image pull asami76/hadoop-sudo
docker container run -it asami76/hadoop-sudo bash
```

The pull output is the lesson in itself:

1. Each layer downloads, with its own progress bar.
2. Each layer extracts.
3. The pull completes, and only then can a container start.

The layers are large because the image carries a JVM, a Hadoop installation, and its configuration - the same stack that took hours to install on a VM in the Hadoop course.

**Inside the container:**

```bash
jps      # Java processes
ip addr  # network address
```

`jps` lists the Hadoop daemons: NameNode, DataNode, ResourceManager, NodeManager, SecondaryNameNode. All of them, in one container.

How does that square with "a container is one application"? The entry process is not a daemon at all - it is a bootstrap script:

```bash
bash /bootstrap.sh
```

The script starts the daemons, then stays in the foreground. So the container still has one entry process, and that process happens to be a supervisor. The instructor calls this a common practice for images that need several services, and he is right that it is common - it is also the pattern that pushes people toward Compose and Kubernetes.

> ⚠️ Verify: A shell script that starts daemons is a workaround, not a design goal. If the script does not `wait` or `exec`, signals will not reach the daemons and the container will not shut down cleanly. Separate containers per service are the supported pattern; the Hadoop image predates that convention.

---

## 11. What Does `inspect` Show?

`docker image inspect` prints the image's config as JSON.

| Field | What it tells you |
| --- | --- |
| `Id` | The image digest |
| `Created` | When the image was built |
| `Config.ExposedPorts` | Ports the image declares |
| `Config.Env` | Environment variables baked in |
| `Config.Cmd` | The default command |
| `RootFS.Layers` | The layer digests, in order |
| `History` | The build steps and their comments |

Two things are worth reading carefully:

- **`ExposedPorts` is documentation.** It does not publish anything. `-p` does. The port declaration tells the next person which port matters.
- **`History` is the audit trail.** Each entry is a build step with a `created_by` line, which is how you find out what the image actually did.

`docker container inspect` returns the same style of JSON for a container, plus runtime state:

| Field | What it tells you |
| --- | --- |
| `State.Status` | `running`, `exited`, `created`, `paused` |
| `Config.Image` | Which image it came from |
| `NetworkSettings.IPAddress` | Its address on the bridge network |
| `HostConfig.PortBindings` | What was published, and where |
| `GraphDriver` | The storage driver in use |

Both commands accept a name or a short ID, and both output JSON - which is why they pipe into `jq` so easily.

---

## 12. What Did the Hadoop Demo Prove?

Four things, and they set up the next chapters:

| Observation | Lesson |
| --- | --- |
| The container got `172.17.x.x` by default | The default bridge network assigns addresses automatically |
| The HDFS UI answered on port 9870 at that address | A service inside a container is reachable if you can route to it |
| Files created through HDFS lived inside the container | Data written at runtime is not part of the image |
| Removing the container destroyed it | Persistence needs volumes, which is the storage chapter |

The instructor checks the last one explicitly: stop the container and the data is still there; remove it and the data is gone. The image is unchanged either way, because it was never writable.

That is also why the HDFS demo matters beyond Hadoop: it is the cleanest demonstration in the course that **a container is disposable and its state is not**.

---

## Related

- **[Container = Application](05-container-is-application.md)** - the PID 1 rule this chapter's Hadoop image bends
- **[Docker Engine Architecture](06-docker-engine-architecture.md)** - containerd is what pulls and unpacks these layers
- **[Docker track index](README.md)** - all sessions in order

## 📌 Summary

- An image is metadata (config and manifest) plus a stack of filesystem layers.
- Buildtime changes are baked into layers; runtime changes live in the container and die with it.
- Small base images matter because you build on them, not inside them.
- A registry holds repositories; a repository holds tags; a tag points at one image.
- Image names follow `registry/account/repository:tag`, with defaults filled in when omitted.
- `latest` is the default tag, not a guarantee of recency; official images omit the account prefix.
- A manifest list maps platforms to manifests, which is how a pull selects linux/amd64 or windows/amd64.
- Layers stack by shadowing: a changed file hides the lower copy, and deletions are hidden the same way.
- One entry process can be a bootstrap script that starts several daemons - common, and a known workaround.
- `docker image inspect` exposes config and history; `docker container inspect` adds state, network, and driver.
- `EXPOSE` documents a port; `-p` publishes it.
- Anything written inside a container is lost when the container is removed, which is why storage is the next chapter.
