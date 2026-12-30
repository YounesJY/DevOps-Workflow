---
title: Jupyter in Containers
aliases:
  - Jupyter Docker Stacks
  - JupyterLab in Docker
  - jovyan
track: kubernetes
session: "10:05:52 - 10:18:41"
source: Docker and Kubernetes course (Arabic)
tags:
  - jupyter
  - docker
  - containers
  - data-science
  - jupyterlab
---

# Jupyter in Containers

[Kubernetes track](README.md) · **Previous:** [Kubernetes in VSCode](06-kubernetes-in-vscode.md)

## 1. Why Run Jupyter in a Container?

Jupyter is the course's final example of a rule it has repeated since the first Docker chapter: install the tool inside an image, not on the host.

A notebook is not one program. It needs a Python or R kernel, a web server, a browser front end, and the scientific libraries the notebook imports. Installing that stack by hand means choosing versions, resolving conflicts, and repeating the work on every machine. The official Jupyter images ship a tested combination instead.

The instructor's argument is practical: the image already contains what you need, so you pull it and run it. You do not start from conda, install NumPy, and discover a version conflict three packages later. The container also keeps the stack away from the host, so two projects can use different versions without fighting.

| | Installed on the host | Run from an image |
| --- | --- | --- |
| Setup | Install each package | Pull one image |
| Versions | Shared by every project | Fixed inside the image |
| Cleanup | Uninstall by hand | Remove the container |
| Reproducibility | Depends on the machine | Same image everywhere |

This session contains no Kubernetes commands. It sits in the Kubernetes track because it is the last chapter of the course, not because it deploys a pod. The topic is containers, and the tool is Jupyter.

---

## 2. Which Images Does Project Jupyter Publish?

The images are called **Jupyter Docker Stacks**, maintained in the `jupyter/docker-stacks` repository. They form a build tree: each image starts from the one above it and adds packages.

```text
docker-stacks-foundation
└── base-notebook
    └── minimal-notebook
        ├── scipy-notebook
        │   ├── tensorflow-notebook
        │   ├── pytorch-notebook
        │   ├── datascience-notebook
        │   └── pyspark-notebook
        │       └── all-spark-notebook
        ├── r-notebook
        └── julia-notebook
```

| Image | What it adds | Typical use |
| --- | --- | --- |
| `base-notebook` | JupyterLab, Notebook, JupyterHub, NBClassic | A minimal Jupyter server |
| `minimal-notebook` | Command-line tools: git, curl, TeX Live | A small base to extend |
| `scipy-notebook` | NumPy, SciPy, pandas, Matplotlib, scikit-learn | Scientific Python |
| `r-notebook` | R and the IRkernel | R notebooks |
| `julia-notebook` | Julia and the IJulia kernel | Julia notebooks |
| `tensorflow-notebook` | TensorFlow and Keras | Deep learning |
| `pytorch-notebook` | PyTorch | Deep learning |
| `datascience-notebook` | Python, R, and Julia | Mixed-language analysis |
| `pyspark-notebook` | Spark and PySpark | Distributed data processing |
| `all-spark-notebook` | Spark with Python and R support | Full Spark environment |

The instructor lists the first group by name: base, minimal, R, SciPy, TensorFlow, data science, and the Spark variants. The Julia and PyTorch images extend the same family; they do not change the idea, they extend the menu.

Each image has its own Dockerfile in the GitHub repository. That is the useful part for a developer: you can read exactly which packages and versions are inside, then build a child image that adds your own.

**As taught:** The images are pulled from Docker Hub as `jupyter/<image>`, for example `jupyter/scipy-notebook`.

**Current:** Since 20 October 2023, the Jupyter team publishes new images only to Quay.io as `quay.io/jupyter/<image>`. The Docker Hub repositories still exist, but their tags are frozen at that date. Use the Quay.io names for anything current; pulling them is public and needs no account.

> ⚠️ Verify: The stack is rebuilt weekly and tags are date-stamped. Pin a dated tag in anything you need to reproduce, and check the current image list and login flow in the Jupyter Docker Stacks documentation before copying these commands.

---

## 3. How Do You Start JupyterLab?

Pull and run the SciPy image with a port mapping:

```bash
docker run -it --rm -p 8888:8888 quay.io/jupyter/scipy-notebook
```

The container listens on port `8888`. The `-p 8888:8888` maps that container port to the same port on the host. When the server starts, the log prints a URL with a token:

```text
http://127.0.0.1:8888/lab?token=<token>
```

Open that URL. The token is the password for this run; without it, the server refuses the browser. Copy the whole URL from the terminal rather than typing the host and port alone.

| Flag | Effect |
| --- | --- |
| `-it` | Interactive terminal, so the server log is visible |
| `--rm` | Delete the container when the server stops |
| `-p 8888:8888` | Host port 8888 to container port 8888 |
| `-d` | Run in the background instead of the foreground |

If port 8888 is already taken, change only the host side: `-p 8889:8888`, then open `http://127.0.0.1:8889/lab?token=<token>`. The container's internal port stays 8888.

This matters when you run more than one image. Every Jupyter image listens on 8888 inside its own container, so two containers cannot both publish host port 8888. Give each one a different host port:

```bash
docker run -d --name jupyter-scipy -p 8888:8888 quay.io/jupyter/scipy-notebook
docker run -d --name jupyter-r     -p 8889:8888 quay.io/jupyter/r-notebook
```

For a detached container, read the token from the logs:

```bash
docker logs jupyter-scipy
```

Pressing `Ctrl-C` twice stops a foreground server. Without `--rm`, the stopped container remains on disk and can be started again; with `--rm`, it is removed and its writable layer goes with it. That distinction is the next section.

---

## 4. Where Do the Notebooks Live?

Inside the image, the default user is `jovyan`, and the home directory is `/home/jovyan`. Jupyter starts with that directory as its root, so a notebook created in the file browser is written under `/home/jovyan` unless you open a subdirectory first.

That path is inside the container's writable layer. It survives a stop and start, but it does not survive `docker rm`. The fix is the same bind mount from the Docker storage chapter:

```bash
mkdir -p "$HOME/jupyter-work"

docker run -it --rm \
  -p 8888:8888 \
  -v "$HOME/jupyter-work:/home/jovyan/work" \
  quay.io/jupyter/scipy-notebook
```

Now `/home/jovyan/work` in the container is `$HOME/jupyter-work` on the host. A notebook saved there is a normal file on the host, owned by you, and it outlives every container built from the image.

![VSCode showing docker-compose.yaml with minimal and scipy Jupyter services mounting ./notebooks to /home/jovyan/work at 10:11:04](../notes/images/k8s-07-jupyter-compose.png)

*Video frame at 10:11:04: the instructor's notebooks project maps `./notebooks` to `/home/jovyan/work` for the minimal and SciPy Jupyter services.*

The subtlety is the default root. A notebook created at the top of the file browser lands in `/home/jovyan`, which is not mounted. Open the `work` folder before creating the notebook, or start the server with that folder as its root:

```bash
docker run -it --rm -p 8888:8888 \
  -v "$HOME/jupyter-work:/home/jovyan/work" \
  quay.io/jupyter/scipy-notebook \
  start-notebook.py --ServerApp.root_dir=/home/jovyan/work
```

The instructor warns about this directly: if the notebook exists only inside the container, it disappears when the container is removed. Autosave does not rescue it. Autosave writes to the container's filesystem, so it protects against a closed browser tab, not against `docker rm`.

> ⚠️ Verify: Recent images set the server root to `/home/jovyan` by default, so the `work` folder is not automatically the root. Confirm the current default and the `start-notebook.py` arguments if the file browser opens somewhere unexpected.

---

## 5. What If the Image Lacks a Package?

The minimal image is deliberately small. The instructor demonstrates the consequence: `import matplotlib` fails because Matplotlib is not installed. The SciPy image has it, along with NumPy and the rest of the scientific stack.

The wrong fix is to `pip install` into a running container and keep working. That change lives in the writable layer and disappears with the container. The right fix is to change the image:

| Need | Image or action |
| --- | --- |
| Scientific Python | `scipy-notebook` |
| R | `r-notebook` |
| TensorFlow or Keras | `tensorflow-notebook` |
| Python, R, and Julia | `datascience-notebook` |
| Spark | `pyspark-notebook` |
| One extra package | Build a child image with a Dockerfile |

A child image is a two-line Dockerfile:

```dockerfile
FROM quay.io/jupyter/scipy-notebook
RUN pip install --no-cache-dir extra-package
```

Build it, push it, and run it like any other image. The package is now part of the image, so every container starts with it. The Dockerfile chapter covers the build and registry steps.

For a local setup, Compose keeps the command and the mount in a file:

```yaml
services:
  notebook:
    image: quay.io/jupyter/scipy-notebook
    ports:
      - "8888:8888"
    volumes:
      - ./work:/home/jovyan/work
```

```bash
docker compose up -d
docker compose logs -f notebook
```

The instructor's broader point is that this pattern is not special to Jupyter. For data engineering, he says, the component map is too large to install one tool at a time: databases, Spark, Kafka, and the rest each bring their own dependencies. Running each as an image turns the installation problem into a configuration problem.

---

## 6. What Does the Instructor Say to Take Away?

The last minutes are advice, not new material. He frames it as his personal opinion, and it should be read that way.

His three rules are about knowledge rather than commands:

1. **Know the concept.** You do not need every flag and every specification memorised.
2. **Know what can be done and what cannot.** That is what lets you choose a tool instead of guessing.
3. **Know where to find the answer.** Documentation and search are part of the skill.

He repeats the claim from the previous session: containers are the common layer of modern work. A company may not use Docker, but if it runs containers at scale it will usually use Kubernetes. The exact percentage he gives is his estimate, not a syllabus.

He also makes a career argument. The container ecosystem moves quickly, and the people who keep learning new components are the ones who stay useful. The course is a starting point: the components change, the pattern of pulling an image, running it, and connecting it to the others does not.

The closing image is a clean workspace: you need a tool, you run its container; you finish, you remove it. The host stays clean, and the next tool does not inherit the previous one's dependencies.

---

## 7. The Course at a Glance

The written course is complete. Counting the session documents:

| Track | Documents | Range |
| --- | --- | --- |
| Docker | 14 | 00:00:00 - 06:16:10 |
| Docker Compose | 1 | 06:16:10 - 07:04:52 |
| Swarm | 3 | 07:04:52 - 08:36:37 |
| Kubernetes | 7 | 08:36:37 - 10:18:41 |
| **Total** | **25** | **00:00:00 - 10:18:41** |

The through-line is one object seen at different scales:

```text
image -> container -> registry -> Compose -> Swarm -> Kubernetes
      -> pod -> Deployment -> Service -> Ingress -> volume
```

By the end, the course has covered enough to run a container, build and push an image, describe a multi-service application, deploy it to a local cluster, scale it, update it, and run a data tool inside it. That is a working vocabulary, not production mastery.

What the course does not cover is worth naming: RBAC, network policies, ingress controllers in depth, Helm, operators, GitOps, observability, stateful production workloads, cluster upgrades, and managed Kubernetes in practice. Those are the next layer, and most of them assume the object model from sessions 04 and 05.

The practical next step is repetition: containerise one small application, push the image, run it with Compose, deploy the same image to Minikube, and apply the manifest from a file. The commands are in these documents; the fluency comes from typing them.

---

## Related

- **[Storage](../docker/11-storage.md)** - the writable layer and bind mounts that decide whether a notebook survives
- **[Containerizing an Application](../docker/12-containerizing-an-application.md)** - how to build a child image with an extra package
- **[Docker Compose](../docker-compose/01-docker-compose.md)** - the service file used for the local notebook
- **[Image Registries](../docker/14-image-registries.md)** - the registry concepts behind pulling the Jupyter image
- **[Kubernetes in VSCode](06-kubernetes-in-vscode.md)** - the previous session and the end of the Kubernetes basics
- **[Kubernetes track](README.md)** - the hub for all seven documents

## 📌 Summary

- Jupyter runs best from an official image because the notebook stack has many version-sensitive dependencies.
- The Jupyter Docker Stacks form a build tree from `base-notebook` through the language and framework variants.
- Current images are published on Quay.io as `quay.io/jupyter/<image>`; Docker Hub tags stopped updating in October 2023.
- The container listens on port 8888; map a free host port and open the tokenised `/lab?token=` URL on that host port.
- `jovyan` is the default user, and `/home/jovyan` is the default server root.
- Without a bind mount, notebooks live in the writable layer and disappear with `docker rm`; autosave does not change that.
- Mount a host folder at `/home/jovyan/work`, and open that folder before creating notebooks.
- If an image lacks a package, choose a fuller image or build a child image; do not install into a disposable container.
- The instructor's closing advice is conceptual: know the idea, know the limits, and know where to look things up.
- The course's 25 documents cover the container-to-orchestration path; production concerns such as RBAC, GitOps, and observability are the next layer.
