---
title: Image Registries
aliases:
  - Docker Hub
  - Pushing images
  - Registry and repository
track: docker
session: "06:05:38 - 06:16:10"
source: Docker and Kubernetes course (Arabic)
tags:
  - docker
  - registry
  - docker-hub
  - images
---

# Image Registries

[Docker track](README.md) · **Previous:** [Dockerfile Deep Dive](13-dockerfile-deep-dive.md) · **Next:** [Docker Compose](../docker-compose/01-docker-compose.md)

## 1. Where Does an Image Go After the Build?

A Dockerfile produces an image on one machine. That is useful for the person who ran the build and useless for everyone else.

The missing step is distribution. The image has to live somewhere the other machines can reach, and that place is a **registry**.

| Local | Registry |
| --- | --- |
| `docker build` creates the image | `docker push` uploads it |
| `docker image ls` lists it | The registry lists repositories and tags |
| Only this machine can run it | Any machine with access can pull it |
| Lost when the disk is lost | Survives the machine |

The rest of the chapter is the four commands that move an image from one side of that table to the other: `login`, `tag`, `push`, and `pull`.

---

## 2. What Is a Registry?

A registry is a storage service for images. It stores layers, manifests, and tags, and it serves them over HTTP.

| Part | What the registry stores |
| --- | --- |
| Blobs | The compressed layers, addressed by digest |
| Manifest | The list of layers and the image configuration |
| Tag | A name that points at one manifest |
| Repository | The namespace that holds a set of tags |

A registry does not run anything. It does not build, scan, or deploy by itself. It stores bytes and answers requests, which is why a registry can be a small service or a large hosted product.

**The registry is the distribution layer, not the runtime.** A pulled image runs on the local Docker daemon exactly as a locally built one does.

---

## 3. Which Registries Exist?

Docker Hub is the default, and it is not the only one.

| Registry | Host name | Notes |
| --- | --- | --- |
| Docker Hub | `docker.io` | The default; official images and the largest public catalogue |
| Amazon Elastic Container Registry | `<account>.dkr.ecr.<region>.amazonaws.com` | Private by default, integrated with AWS IAM |
| Azure Container Registry | `<name>.azurecr.io` | Private, integrated with Azure |
| Google Artifact Registry | `<region>-docker.pkg.dev` | Replaces the older Container Registry |
| GitHub Container Registry | `ghcr.io` | Tied to a GitHub account or organisation |
| Self-hosted | `registry.example.com:5000` | A private registry you run yourself |

The lecture names Docker Hub, Amazon ECR, Azure Container Registry, and Google's registry, and divides all of them into public and private. That division is the one that matters:

- **Public** registries let anyone pull. Docker Hub's official images are the common example.
- **Private** registries require authentication for pulls as well as pushes. A company registry is usually private.

**A registry host in the image name selects the registry.** With no host, Docker uses Docker Hub. That single rule explains most of the naming confusion in the next sections.

---

## 4. What Is a Repository, and What Is a Tag?

A repository is a named collection of images. A tag is one version inside it.

```text
docker.io / asami76 / pshdpdeb : v1.1
   |         |        |        |
registry   account  repository tag
```

| Term | Meaning | Example |
| --- | --- | --- |
| Image | The artifact: layers plus metadata | The bytes behind `v1.1` |
| Repository | The name shared by all versions | `asami76/pshdpdeb` |
| Tag | A human-readable pointer to one image | `v1.1`, `latest`, `db` |
| Digest | The content hash of the manifest | `sha256:9f2c...` |

The same repository can hold many tags, and the same image can carry several tags. The tag is a label, not a copy.

```bash
docker image ls --digests asami76/pshdpdeb
```

That command shows the digest next to each tag. Two tags with the same digest are two names for one image.

---

## 5. How Do I Log In?

Pushing requires an account on the registry, and the command line has to authenticate before it can upload.

```bash
docker login
```

It prompts for a username and a password, and stores the result for later commands.

| Command | Use |
| --- | --- |
| `docker login` | Docker Hub, interactive |
| `docker login -u asami76` | Prompt for the password only |
| `docker login registry.example.com` | A registry other than Docker Hub |
| `docker logout` | Remove the stored credentials |

The credentials are written to `~/.docker/config.json`, which is convenient and worth understanding: the file stores them base64-encoded, not encrypted. A credential helper such as `docker-credential-pass` or the desktop app's keychain integration is the safer setup on a shared machine.

**As taught:** log in with the Docker Hub account username and password.

**Current:** Docker Hub accepts a personal access token in place of the password, and requires one once two-factor authentication is enabled. The command is unchanged; the secret is a token. Use `--password-stdin` so the token does not land in the shell history:

```bash
echo "$DOCKERHUB_TOKEN" | docker login --username asami76 --password-stdin
```

> ⚠️ Verify: On Linux, `docker login` warns that the password is stored unencrypted in `~/.docker/config.json`. That warning is accurate. Configure a credential helper if the machine is shared.

---

## 6. Why Does the Push Fail Without My Account Name?

Because the name decides the namespace, and you do not own the one Docker assumes.

```bash
docker push pshdpdeb:v1.1
# denied: requested access to the resource is denied
```

With no account in the name, Docker resolves the target to `docker.io/library/pshdpdeb:v1.1`. That is the namespace for official images, and only Docker Inc. can push there.

The fix is the account name:

```bash
docker push asami76/pshdpdeb:v1.1
```

| Image name | Resolves to | Who can push |
| --- | --- | --- |
| `pshdpdeb:v1.1` | `docker.io/library/pshdpdeb:v1.1` | Docker Inc. |
| `asami76/pshdpdeb:v1.1` | `docker.io/asami76/pshdpdeb:v1.1` | The account `asami76` |
| `registry.example.com/team/app:1.0` | That private registry | Whoever the registry allows |

**The account name is part of the image name, not a setting.** Renaming the local image is therefore the step before the first push, and that is what `docker tag` does.

---

## 7. How Do I Rename an Image?

`docker tag` creates a new name for an existing image. It does not copy the layers.

```bash
docker tag pshadoopdeb:latest asami76/pshdpdeb:v1.1
docker tag pshadoopdeb:latest asami76/pshdpdeb:latest
```

| Before | After | What changed |
| --- | --- | --- |
| `pshadoopdeb:latest` | `asami76/pshdpdeb:v1.1` | A second name for the same image |
| One entry in `docker image ls` | Two entries, one `IMAGE ID` | Nothing but the reference |

```bash
docker image ls
# REPOSITORY              TAG       IMAGE ID       SIZE
# pshadoopdeb             latest    4f2c9a1b7d3e   1.8GB
# asami76/pshdpdeb        v1.1      4f2c9a1b7d3e   1.8GB
```

The repeated `IMAGE ID` is the proof. A tag is a pointer, and two pointers to the same image cost nothing.

---

## 8. How Do I Push It?

Push the name that includes the account:

```bash
docker push asami76/pshdpdeb:v1.1
```

The output lists each layer as it uploads, then the digest of the manifest.

```text
The push refers to repository [docker.io/asami76/pshdpdeb]
5f70bf18a086: Pushed
8d3e5c1a2b4f: Pushed
v1.1: digest: sha256:... size: 1789
```

| Flag | Effect |
| --- | --- |
| `docker push asami76/pshdpdeb:v1.1` | Push that one tag |
| `docker push asami76/pshdpdeb` | Push `:latest`, because that is the default tag |
| `docker push --all-tags asami76/pshdpdeb` | Push every tag in the repository |

Pushing one tag does not push the others. If a repository has `v1.1` and `latest`, either push both or use `--all-tags`.

---

## 9. What Happens on the First Push?

Docker Hub creates the repository if it does not exist, and the image appears under the account.

| Step | Result |
| --- | --- |
| `docker login` | The CLI holds a credential for the registry |
| `docker tag` | The local image has a name in the account's namespace |
| `docker push` | Layers upload; the manifest is written last |
| Open the repository page | The new repository, its tags, and its compressed size |

![VSCode terminal showing docker login succeeded, docker tag pshadoopdeb:latest asami76/pshdpdeb:v1.1, and docker image push asami76/pshdpdeb:v1.1 at 06:12:17](../notes/images/docker-14-login-tag-push.png)

*Video frame at 06:12:17: `docker login`, `docker tag`, and `docker image push` in sequence.*

The manifest is written after the layers, so an interrupted push does not leave a tag pointing at an incomplete image. Push again and the registry resumes from the layers it already has.

> ⚠️ Verify: Docker Hub creates a missing repository on the first push. Some private registries, including ECR, require the repository to be created first, and the push fails with a different error if it is missing.

---

## 10. What Does `latest` Actually Mean?

It is the tag Docker applies when you do not give one. It is not a promise about which build is newest.

```bash
docker build -t asami76/pshdpdeb .          # same as :latest
docker pull asami76/pshdpdeb                # same as :latest
```

**As taught:** when a new version is ready, tag it `latest` so the repository points at the newest build.

**Current:** `latest` is an ordinary tag that happens to be the default. Docker does not move it when you push a new version, and a repository can have `latest` pointing at an old image for months. Tag it deliberately, and pin a version or digest in anything that must be reproducible:

```bash
docker tag asami76/pshdpdeb:v1.1 asami76/pshdpdeb:latest
docker push asami76/pshdpdeb:latest
```

| Reference | What it means |
| --- | --- |
| `asami76/pshdpdeb` | `asami76/pshdpdeb:latest` |
| `asami76/pshdpdeb:latest` | Whatever that tag currently points at |
| `asami76/pshdpdeb:v1.1` | A named version, still mutable |
| `asami76/pshdpdeb@sha256:...` | An immutable digest |

**A tag can move; a digest cannot.** Use tags for humans and digests for deployment.

---

## 11. Why Does the Second Push Take Less Time?

Because layers are content-addressed. The registry already has a layer whose digest matches, so it does not need the bytes again.

```bash
docker push asami76/pshdpdeb:v1.1
# ...
# Layer already exists
```

| Situation | What the registry does |
| --- | --- |
| Layer digest is new | Accepts and stores the blob |
| Layer digest already exists | Skips the upload and reuses the blob |
| Two tags point at one image | Stores one set of layers, two manifests |

That is why adding a `latest` tag to an existing image does not double the storage. The layers are shared; only the manifest is new.

The same logic makes a rebuild fast when only the last instructions changed: the earlier layers are unchanged, so the push only carries the new ones.

**This is also why the order of instructions matters after the image leaves the machine.** A Dockerfile that reinstalls dependencies on every code change uploads those layers on every push, not just on every build.

---

## 12. Where Does This Leave the Docker Track?

The Docker track is complete. The image is built from a Dockerfile, tagged with a name that includes an account, pushed to a registry, and pulled wherever it is needed.

That is the whole lifecycle for one container:

| Step | Command |
| --- | --- |
| Describe | `Dockerfile` |
| Build | `docker build -t name:tag .` |
| Run locally | `docker run name:tag` |
| Authenticate | `docker login` |
| Name for the registry | `docker tag name:tag account/name:tag` |
| Upload | `docker push account/name:tag` |
| Download elsewhere | `docker pull account/name:tag` |

One container is still one process. A real application is several containers that have to find each other, share a network, and start in the right order. That is the next problem, and it is what Docker Compose solves.

---

## Related

- **[Dockerfile Deep Dive](13-dockerfile-deep-dive.md)** - how the image being pushed is built
- **[Images Deep Dive](07-images-deep-dive.md)** - layers, tags, and digests in more detail
- **[Installing Docker](04-installing-docker.md)** - the daemon and CLI that `docker login` talks to
- **[Docker Compose track](../docker-compose/README.md)** - the next step, once one image is not enough
- **[Docker track index](README.md)** - all sessions in order

## 📌 Summary

- A registry stores and serves images; it does not build or run them.
- Docker Hub is the default registry, and the image name can select another one.
- A repository is a named set of images; a tag is one label inside it; a digest is the immutable content hash.
- `docker login` authenticates the CLI and stores a credential for the registry.
- Docker Hub accepts a personal access token in place of a password, and requires one with two-factor authentication.
- An image name without an account resolves to the official `library` namespace, where a normal account cannot push.
- `docker tag` creates a new name for the same image; it does not copy layers.
- `docker push account/name:tag` uploads the missing layers and then the manifest.
- Docker Hub creates a missing repository on the first push; some private registries require it to exist first.
- `latest` is the default tag, not an automatic pointer to the newest build.
- Layers are content-addressed, so a layer already present in the registry is not uploaded again.
- Two tags on one image share every layer; only the manifest differs.
- The Docker track ends with the full lifecycle: describe, build, run, tag, push, pull.
- A multi-container application is the next problem, and Docker Compose is the next chapter.
