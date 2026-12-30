---
title: Portainer
aliases:
  - Portainer CE
  - Docker GUI
  - Swarm UI
track: swarm
session: "08:27:15 - 08:36:37"
source: Docker and Kubernetes course (Arabic)
tags:
  - docker
  - swarm
  - portainer
  - tooling
---

# Portainer

[Swarm track](README.md) · **Previous:** [Docker Stack](02-docker-stack.md) · **Next:** [Introduction to Kubernetes](../kubernetes/01-kubernetes-introduction.md)

## 1. What Is Portainer?

Portainer is a web interface for Docker. It shows the same objects the CLI shows — containers, images, networks, volumes, stacks, services, and secrets — and lets you act on them from a browser instead of a terminal.

The instructor introduces it at the end of the Swarm track, after the cluster and the stack are already working, because that is when a UI has something worth displaying. He calls it a graphical layer over Docker, and he is explicit that it adds no new capability:

| Without Portainer | With Portainer |
| --- | --- |
| `docker container ls` | A container list with state and actions |
| `docker image ls` and `inspect` | Image list plus a readable inspect panel |
| `docker stack services` | The stack and its services as a tree |
| `docker exec -it ... sh` | A console button |
| `docker run` flags | A form with the same options |

It runs as a container itself. On a swarm it is deployed like any other application, which makes the previous chapter the prerequisite: the same stack file format, the same service, the same overlay network.

```bash
docker version
docker info
```

If those work, Portainer has something to talk to. It is a client of the Docker API, not an engine, and it cannot manage a daemon it cannot reach.

---

## 2. Why Deploy It as a Stack?

Because the course already has a swarm, and Portainer ships a stack file for exactly that case.

The Portainer documentation offers several installation targets: Docker Standalone, Docker Swarm, Kubernetes, and Edge. The instructor's choice is Swarm, and his reasoning is practical: the swarm exists, the stack workflow exists, and the installation becomes one `docker stack deploy` instead of a long `docker run`.

| Environment | Install shape |
| --- | --- |
| Docker Standalone | One `docker run` with the socket and a data volume |
| Docker Swarm | A stack file with a server and a global agent |
| Kubernetes | Manifests or Helm |
| Edge | A Portainer server plus edge agents |

The instructor notes the other path too: if you have no swarm, you install Portainer on a standalone Docker host, without Stack. That is a valid install. It just manages one engine instead of a cluster.

**The stack install is not a different product.** It is the same Portainer server, deployed as a Swarm service, with an agent on every node so the server can reach all of them.

---

## 3. How Do I Deploy It?

Fetch the manifest from Portainer, then deploy it with the command from the Stack chapter:

```bash
curl -L https://downloads.portainer.io/ce-lts/portainer-agent-stack.yml \
  -o portainer-agent-stack.yml

docker stack deploy -c portainer-agent-stack.yml portainer
```

The stack name is `portainer`, so the objects are prefixed the same way `seastack` was:

```bash
docker stack services portainer
docker stack ps portainer
```

The manifest creates four things:

| Object | What it is |
| --- | --- |
| `portainer_agent` | A global service, one task per Linux node |
| `portainer_portainer` | One server task, constrained to a manager |
| `portainer_agent_network` | An attachable overlay the two talk over |
| `portainer_portainer_data` | The named volume that holds Portainer's database |

The server talks to the local agent over `tcp://tasks.agent:9001`. The agent is what actually talks to each node's Docker socket, which is why it has to run everywhere. On a single-node swarm, "everywhere" is one task.

The ports come from the manifest:

| Port | Purpose |
| --- | --- |
| `9443` | The web UI over HTTPS |
| `9000` | The legacy HTTP UI |
| `8000` | The TCP tunnel for Edge agents |

The instructor only uses `9443`. The other two are in the file whether you need them or not.

**As taught:** The course deploys the stack manifest Portainer published in 2022, whose services used `portainer/portainer-ce` and `portainer/agent` with the then-current version tag.

**Current:** The CE documentation now serves a `ce-lts` manifest with `:lts` tags on both images. `docker stack deploy` still reads it the same way. In a long-lived environment, pin an explicit version instead of a floating tag; `lts` moves when Portainer promotes a release.

The install is one command, but the result is still a stack. The same inspection commands from the previous chapter answer whether it came up:

```text
$ docker stack services portainer
ID             NAME                  MODE         REPLICAS   IMAGE
x1...          portainer_agent       global       5/5        portainer/agent:lts
x2...          portainer_portainer   replicated   1/1        portainer/portainer-ce:lts
```

`5/5` on the agent is the number of Linux nodes in the instructor's cluster. `1/1` on the server is the replica count.

> ⚠️ Verify: Portainer's manifest URL, image tags, and required ports change between releases. The command above is from the current CE documentation (`ce-lts` manifest, `:lts` tags). Check `docs.portainer.io` before installing, and pin a version instead of following `lts` blindly in a long-lived environment.

---

## 4. How Do I Log In?

Open the manager's address on port `9443`:

```text
https://192.168.128.10:9443
```

The certificate is self-signed, so the browser warns before the login page appears. That is the same warning the AtSea reverse proxy produced, and the same answer: accept it for a lab, replace it with a trusted certificate for anything real.

On the first visit, Portainer asks you to create the administrator. The username defaults to `admin`, and the video lands on the dashboard after that.

**As taught:** The first visit creates the `admin` account and opens the dashboard; no token is involved.

**Current:** A new instance requires a first administrator with a password of at least 12 characters, and it asks for a setup token that it prints in the server logs:

```bash
docker service logs portainer_portainer | grep setup_token
```

After the account exists, the wizard offers Edge Compute setup; it can be skipped. The screens differ from the 2022 video, but the model is the same: one local environment is detected automatically, and you are ready.

The login screen is the only part of the flow that changed materially. If you are following the video and see a setup-token field, that is not a broken install; it is the newer first-run flow.

---

## 5. What Does the UI Show?

The left sidebar is the object model from the Docker track, arranged as pages.

| Page | What it lists | CLI equivalent |
| --- | --- | --- |
| Stacks | Every deployed stack, including `seastack` and `portainer` | `docker stack ls` |
| Containers | Running and stopped containers on the selected environment | `docker container ls -a` |
| Images | Local images, with tags and sizes | `docker image ls` |
| Networks | Bridge, overlay, and the stack networks | `docker network ls` |
| Volumes | Named volumes, including `portainer_portainer_data` | `docker volume ls` |
| Secrets | Secret metadata, not values | `docker secret ls` |

![Portainer Stacks list showing the portainer and seastack stacks with the full left navigation at 08:30:55](../notes/images/swarm-03-portainer-stacks.png)

*Video frame at 08:30:55: Portainer's Stacks list with `portainer` and `seastack`, and the object pages in the left sidebar.*

The instructor opens the `seastack` stack and walks down it. The five services appear, and under them the tasks: `appserver` has two containers because the file asked for two replicas; `database`, `payment_gateway`, and `reverse_proxy` have one each.

He points at the visualizer and repeats the note from the previous chapter: it is not part of the shop, it is there to draw the swarm, and a UI makes it redundant.

Clicking an object opens its inspect view. For an image, that is the environment variables, the entrypoint, the exposed ports, and the layers — the same JSON as `docker image inspect`, formatted as a page. For a container, it is the state, the mounts, the network attachments, and the environment. This is the feature that makes Portainer useful while learning: the field you would otherwise hunt for in a wall of JSON is on one screen.

The container page also has **Stats** and **Console**. Stats is the live CPU, memory, and network graph that `docker stats` prints as a table. Console is `docker exec` with a terminal in the browser.

---

## 6. How Do I Create a Container From the UI?

**Add container** opens a form, and the form is a map of the `docker run` flags.

| Form field | Flag it replaces |
| --- | --- |
| Name | `--name` |
| Image | The image reference |
| Port mapping | `-p host:container` |
| Environment variables | `-e KEY=value` |
| Volumes | `-v` |
| Networks | `--network` |
| Restart policy | `--restart` |
| Command and entrypoint | The command after the image |

The UI can search Docker Hub for images, which is the visual version of `docker search`, and pull the one you pick, like `docker pull`. The instructor demonstrates the shape of the form rather than finishing a deployment: name the container, pick the image, set the options, and create.

The result is an ordinary container. `docker container ls` shows it, `docker inspect` describes it, and Portainer did not use a private API to create it. **Anything you can do in the form, you can do with a command; anything the form omits, you can still do with a command.**

That equivalence runs both ways. A container started from the CLI appears in the UI on the next refresh, because both are reading the same daemon.

---

## 7. Is the UI a Replacement for the CLI?

No, and the instructor says so directly.

His position, in order:

- The UI is convenient, and it is popular, but it is optional.
- Everything it does maps to a Docker command.
- The concepts are what matter; the interface is a preference.
- The VS Code extension from the Docker track is another interface over the same API.
- He shows Portainer so you know it exists, not because the rest of the course depends on it.

| Interface | Good for | Weak at |
| --- | --- | --- |
| CLI | Precision, scripts, remote hosts, documentation | Discovery while learning |
| VS Code extension | Editing files and containers in one window | Cluster-wide views |
| Portainer | Seeing a whole swarm, browsing objects, quick actions | Reproducible, reviewable change |

The last row is the important one. A change made by clicking is not in version control, cannot be reviewed as a diff, and is not replayed on the next deploy. The Stack file from the previous chapter is the opposite: every service, replica, and constraint is written down.

**Use the UI to look, and the file to change.** That rule keeps the convenience without losing the declarative state.

---

## 8. What Are the Limits?

Portainer is a management layer, so its limits are the limits of what it manages, plus a few of its own.

| Limit | Consequence |
| --- | --- |
| It talks to the Docker socket | Whoever controls Portainer can control the engine |
| The server runs on a manager | A failed manager can move the task, but not its data |
| The data lives in a named volume | The volume is node-local, like every Swarm volume |
| One server per environment | It is not a highly available control plane |
| It adds no scheduler | Placement, replicas, and updates still come from Swarm |

The socket access is the one to take seriously. The agent mounts `/var/run/docker.sock` and `/var/lib/docker/volumes` on every node. That is root-equivalent access to each engine. The UI should be behind TLS with a real certificate, on a management network, with a strong administrator password, and it should not be exposed to the internet.

The named volume is the second limit, and it is the Stack lesson again. Portainer's database lives in `portainer_portainer_data` on whichever node created it. If the task is rescheduled, it starts with an empty volume on the new node and the old users and settings stay behind. Back the volume up, or pin the service to a node with durable storage; do not assume Swarm moves the data with the task.

The instructor's verdict matches the Stack chapter: Docker Swarm is a learning platform, and Portainer is a comfortable window onto it, not a production control plane.

---

## 9. Where Does the Swarm Track End?

With Portainer, the track has shown the whole Docker orchestration story the course tells:

| Chapter | Question it answered |
| --- | --- |
| Docker Swarm | How do several engines act as one cluster? |
| Docker Stack | How do I declare the whole application once? |
| Portainer | How do I see and operate it without the terminal? |

The three build on each other. Swarm supplies the services and scheduling, Stack supplies the file that describes them, and Portainer supplies a view. None of them changes the underlying model: a manager stores desired state, workers run tasks, and the scheduler closes the gap.

The instructor closes the session by naming the next topic, Kubernetes, as a harder but related orchestration platform: the same ideas of cluster, service, and replicas, with a larger control plane around them. That is the next track.

## Related

- **[Docker Stack](02-docker-stack.md)** - the stack file Portainer deploys and then displays
- **[Docker Swarm](01-docker-swarm.md)** - the services, tasks, and managers behind every screen in the UI
- **[Docker in VSCode](../docker/08-docker-in-vscode.md)** - the other graphical interface over the same daemon
- **[Swarm track](README.md)** - the sessions in this track

## 📌 Summary

- Portainer is a web UI over the Docker API; it adds convenience, not capability.
- On a swarm it is installed as a stack: `docker stack deploy -c portainer-agent-stack.yml portainer`.
- The manifest runs the agent globally on every Linux node and one server task on a manager.
- The UI is on `https://<manager>:9443` with a self-signed certificate by default.
- Current releases require a first-run administrator, a 12-character password, and a setup token from the server logs.
- The sidebar mirrors the object model: stacks, containers, images, networks, volumes, and secrets.
- The inspect view formats the same data as `docker inspect`, which makes it a good learning aid.
- **Add container** is a form over `docker run`; the result is an ordinary container visible to the CLI.
- Stats and Console are `docker stats` and `docker exec` with a browser in front.
- The UI is optional: the instructor treats it as a convenience, not the way to run Docker.
- Changes made by clicking are not in version control; keep the stack file as the source of truth.
- The agent's socket mount is root-equivalent access to every node; treat the UI as an admin surface.
- Portainer's data volume is node-local, like every Swarm volume, and needs a backup plan.
- With Portainer, the Swarm track is complete; Kubernetes is the next orchestration platform.
