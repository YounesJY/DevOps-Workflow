---
title: Docker Swarm
aliases:
  - Swarm mode
  - Docker orchestration
  - Swarm cluster
track: swarm
session: "07:04:52 - 08:04:17"
source: Docker and Kubernetes course (Arabic)
tags:
  - docker
  - swarm
  - orchestration
  - clustering
---

# Docker Swarm

[Swarm track](README.md) · **Previous:** [Docker Compose](../docker-compose/01-docker-compose.md) · **Next:** [Docker Stack](02-docker-stack.md)

## 1. Why Is One Host Not Enough?

Compose solved the multi-container problem on a single Docker host. The next problem starts when one host runs out of CPU, memory, or failure domains. At that point the application has to be spread across several machines.

The instructor's framing is broader than load. Moving to several hosts is also what lets you treat a group of engines as one logical host, with one network, one set of service names, and one control plane.

| One host | Several hosts |
| --- | --- |
| Compose brings up every container | An orchestrator schedules them |
| One failure domain | A node can fail without stopping the service |
| One engine's CPU and memory | Pooled capacity |
| Networks are local | Overlay networks span nodes |

The famous answer is Kubernetes. The course looks at Docker's own answer first, because it ships with the engine and uses the vocabulary already built in the Docker chapters.

---

## 2. What Is Docker Swarm?

Swarm is Docker's built-in orchestrator. It is not a separate download; the `docker swarm`, `docker node`, and `docker service` commands are part of the Docker CLI, and the control plane runs inside Docker Engine on the manager nodes.

It does two jobs:

| Job | What it means |
| --- | --- |
| Make a cluster | Turn independent Docker hosts into nodes of one swarm |
| Orchestrate | Decide where services run, keep the requested number alive, and wire the network |

A **node** is a Docker host that has joined the swarm. The machine is still a normal Docker host; membership adds a role and a shared control plane.

Docker's documentation calls the built-in feature **Swarm mode**, to distinguish it from the older standalone product also named Docker Swarm. That product was retired, and tutorials about it do not apply to the commands in this chapter. The CLI keeps the short name, which is why the course can call the whole thing Docker Swarm without much confusion.

---

## 3. What Is the Difference Between a Manager and a Worker?

Every node has one of two roles.

| Manager | Worker |
| --- | --- |
| Runs the control plane | Runs tasks |
| Stores the swarm state in a Raft log | Holds no cluster state |
| Accepts `docker service`, `docker node`, `docker swarm` commands | Rejects them |
| Can also run tasks by default | Runs tasks only |

The manager is not a separate machine type. It is a Docker Engine with extra responsibilities. By default a manager also accepts tasks, which is why the five-node demo spreads five replicas across three managers and two workers.

The split is a safety property. If every node could change the cluster state, two partitions could disagree about how many replicas exist. Raft gives the managers one ordered log, and a majority, called a **quorum**, has to agree before a change is committed.

```bash
# On a manager
docker node ls
docker service ls

# On a worker
docker service ls
# Error response from daemon: This node is not a swarm manager.
```

That error is the quickest way to tell which role the shell is talking to.

---

## 4. How Many Managers Does a Swarm Need?

One manager is enough to learn on. Production wants an odd number, because a majority must survive.

| Managers | Quorum | Can lose |
| --- | --- | --- |
| 1 | 1 | 0 |
| 3 | 2 | 1 |
| 5 | 3 | 2 |
| 7 | 4 | 3 |

The instructor gives the practical rule: 1, 3, 5, or 7, never an even number. Docker's documentation recommends a maximum of seven managers, for the reason the table makes obvious: every extra manager has to acknowledge every write, and past seven the added fault tolerance costs more than it buys.

Workers have no such limit. The instructor's exaggeration is a thousand; the real constraint is the capacity of the machines, not a quorum.

A swarm that loses quorum does not stop its running tasks, but it cannot schedule, scale, update, or accept membership changes. That is the failure mode the odd number protects against.

---

## 5. How Do I Create the Swarm?

Run `docker swarm init` on the machine that should become the first manager.

```bash
docker swarm init \
  --advertise-addr 192.168.128.10 \
  --listen-addr 192.168.128.10:2377
```

The flags answer two different questions:

| Flag | Question |
| --- | --- |
| `--advertise-addr` | Which address do other nodes use to reach me? |
| `--listen-addr` | Which local address and port do I listen on? |

The advertise address is the one that matters. A host can have several interfaces, and Docker cannot guess which one the other nodes can reach. The instructor uses the same address for both on a flat lab network. The listen address defaults to `0.0.0.0:2377`, so it is optional unless the host has an unusual interface layout.

On a real cluster, keep this traffic on a dedicated network. Management and Raft traffic is not application traffic, and separating it makes the cluster easier to firewall and reason about.

The default management port is **2377**. The command prints the join command and a token:

```text
Swarm initialized: current node (dxn1zf6l61qsb1josjja83ngz) is now a manager.

To add a worker to this swarm, run the following command:

    docker swarm join --token SWMTKN-1-49nj1...-8vxv8rss... 192.168.128.10:2377

To add a manager to this swarm, run 'docker swarm join-token manager' and follow the instructions.
```

`docker info` changes after initialization. Before it reports only the client and the local engine; after it adds a `Swarm` block:

```text
Swarm: active
 NodeID: dxn1zf6l61qsb1josjja83ngz
 Is Manager: true
 Managers: 1
 Nodes: 1
```

Use a fixed IP for a manager's advertise address. If a manager reboots with a new address, the other nodes keep trying the old one, and a full-cluster restart can leave the swarm unable to find itself.

---

## 6. How Do I Add Workers and Managers?

The token decides the role. A worker token produces workers; a manager token produces managers.

```bash
# On any manager: print the worker join command again
docker swarm join-token worker

# On the new machine
docker swarm join --token SWMTKN-1-... 192.168.128.10:2377
# This node joined a swarm as a worker.
```

```bash
# A manager token, for a node that should join the control plane
docker swarm join-token manager
```

The token is a secret. Anyone who has it and can reach port 2377 can join the swarm. It is not a password you paste into a public ticket; `docker swarm join-token --rotate` replaces it without disturbing nodes that already joined.

The demo cluster uses five machines:

| Host | Role |
| --- | --- |
| Apollo | Manager, leader |
| Jupiter | Manager |
| Poseidon | Manager |
| Juno | Worker |
| Hera | Worker |

After joining, `docker info` on a manager reports `Managers: 3` and `Nodes: 5`. On a worker it reports the same counts with `Is Manager: false`.

**Version alignment:** install the same Docker Engine release across the cluster. Mixed versions are a common reason a node joins but behaves oddly, and the manager is the version the others should match.

> ⚠️ Verify: The instructor only opens port 2377 in his lab. A firewalled swarm also needs 7946 TCP and UDP between nodes for node-to-node communication, and 4789 UDP for the overlay network. Confirm these rules before blaming the token.

---

## 7. What Does `docker node ls` Show?

```bash
docker node ls
```

```text
ID                            HOSTNAME   STATUS   AVAILABILITY   MANAGER STATUS
x1... *                       apollo     Ready    Active         Leader
x2...                         jupiter    Ready    Active         Reachable
x3...                         poseidon   Ready    Active         Reachable
x4...                         juno       Ready    Active
x5...                         hera       Ready    Active
```

| Column | Meaning |
| --- | --- |
| `*` | The node the command is running on |
| `STATUS` | Whether the node is up (`Ready`, `Down`) |
| `AVAILABILITY` | Whether the scheduler may place tasks (`Active`, `Pause`, `Drain`) |
| `MANAGER STATUS` | `Leader`, `Reachable`, or blank for a worker |

Only one manager is the leader at a time. The leader is the manager that currently runs the orchestration loop; if it fails, the remaining managers elect another. In the demo the leader is Apollo because it was initialized first, not because the role is fixed.

`AVAILABILITY` is the useful operational switch. `Drain` stops new tasks from being scheduled on a node and moves existing tasks elsewhere; it is how you take a manager out of task duty or prepare a node for maintenance.

```bash
docker node update --availability drain apollo
```

---

## 8. Why Services Instead of Containers?

On a swarm node you can still run a standalone container:

```bash
docker run -d --name lone nginx
```

It will run, and the swarm will ignore it. It is not replicated, not rescheduled, and not part of any service definition. The instructor is explicit that this is not the path he wants: once the host is a node, the unit of configuration is the **service**, not the container.

| `docker run` | `docker service create` |
| --- | --- |
| One container, one host | A service definition, many tasks |
| You choose the name and host | The scheduler chooses placement |
| No desired-state loop | Swarm recreates failed tasks |
| Manual cleanup | `docker service rm` removes the service and its tasks |

A service can consist of a single container. The word does not imply scale; it implies a declaration. The declaration includes the image, the number of replicas, published ports, networks, volumes, and placement constraints. Swarm compares that declaration with reality and closes the gap.

This is the same service idea Compose introduced, moved from one engine to a cluster.

---

## 9. How Do I Create a Service?

```bash
docker service create \
  --name web \
  --publish 80:80 \
  --replicas 5 \
  nginx
```

The CLI reports progress and waits for the service to converge:

```text
overall progress: 5 out of 5 tasks
1/5: running   [==================================================>]
...
verify: Service converged
```

**Converged** is the word to watch. It means every requested task has been scheduled, its image has been pulled, and its container is running. It does not mean the application inside is healthy; that distinction returns in section 16.

```bash
docker service ls
```

```text
ID             NAME   MODE         REPLICAS   IMAGE          PORTS
abc123def456   web    replicated   5/5        nginx:latest   *:80->80/tcp
```

| Column | Meaning |
| --- | --- |
| `MODE` | `replicated` (a fixed count) or `global` (one task per node) |
| `REPLICAS` | Running tasks out of desired tasks |
| `PORTS` | The published port on the routing mesh |

The short `--publish 80:80` form is the one the instructor uses and it still works. Docker's current documentation prefers `--publish published=80,target=80`, which is unambiguous and leaves room for `protocol` and `mode` without a second syntax.

To remove the service:

```bash
docker service rm web
```

That removes the service and its tasks, not the `nginx` image.

---

## 10. Where Are the Containers Actually Running?

`docker service ps` shows the tasks that make up a service.

```bash
docker service ps web
```

```text
ID       NAME      IMAGE          NODE       DESIRED STATE   CURRENT STATE            ERROR   PORTS
a1...    web.1     nginx:latest   apollo     Running         Running 2 minutes ago
a2...    web.2     nginx:latest   jupiter    Running         Running 2 minutes ago
a3...    web.3     nginx:latest   poseidon   Running         Running 2 minutes ago
a4...    web.4     nginx:latest   juno       Running         Running 2 minutes ago
a5...    web.5     nginx:latest   hera       Running         Running 2 minutes ago
```

A **task** is one scheduled unit: one container plus the state Swarm tracks for it. The task name is `<service>.<slot>`. The first column is the task ID, and the container name on the node adds a unique suffix to the task name.

In the demo, five replicas on five equal nodes produce one task per node. The three managers are not excluded; managers run tasks by default.

The view is cluster-wide only from a manager. From a worker, `docker service ps` fails with the same "not a swarm manager" error. `docker container ls` is always local:

```bash
# On juno
docker container ls
# Shows only the tasks running on juno
```

That is the difference the ingress network fixes next: the container may be on one node, but the service is reachable from every node.

---

## 11. What Is the Ingress Network?

Creating a swarm creates an overlay network called `ingress`. An overlay network is a virtual network that spans the nodes; containers on different hosts can talk as if they were on one switch.

The ingress network also provides the **routing mesh**. When a service publishes a port, every node listens on that port, and the node forwards the connection to an active task somewhere in the swarm.

```bash
docker service create --name web --publish 80:80 --replicas 5 nginx
```

```text
Browser -> http://apollo:80 -> routing mesh -> a task on juno (or any node)
```

This is why the instructor can open `localhost` on Apollo and see nginx even when the container serving the request is on another host. It is also why the port is available on a node that runs no task for that service.

| Network | Created by | Purpose |
| --- | --- | --- |
| `ingress` | `docker swarm init` | Overlay for published ports and routing mesh |
| `docker_gwbridge` | Each node's engine | Bridge from the overlay to the node's external network |

The routing mesh is not magic; it is a listener on each node plus a forwarding rule. For a service that must bind only on nodes running a task, publish in `host` mode:

```bash
docker service create \
  --name web \
  --publish published=80,target=80,mode=host \
  --replicas 2 \
  nginx
```

`mode=host` bypasses the mesh. A request to a node without a task then fails, which is the trade-off.

---

## 12. How Do I See the Whole Cluster?

The course uses the Docker Samples visualizer, a small web application that draws the nodes and tasks. The canonical command from the project's README is:

```bash
docker service create \
  --name viz \
  --publish 8080:8080/tcp \
  --constraint node.role==manager \
  --mount type=bind,src=/var/run/docker.sock,dst=/var/run/docker.sock \
  dockersamples/visualizer
```

Open `http://<any-node>:8080`. The diagram shows each node, its role, its CPU and memory, and the tasks placed on it. Scaling the service changes the picture, which is the point: it makes the scheduler's decisions visible.

![Firefox showing the Docker Samples visualizer at localhost:8080 with five Swarm nodes and the viz and web tasks at 07:34:56](../notes/images/swarm-01-visualizer.png)

*Video frame at 07:34:56: the visualizer at `localhost:8080` shows apollo, hera, juno, jupiter, and poseidon with the `viz` and scaled `web` tasks.*

The constraint keeps the visualizer on a manager, because that is where the Docker socket has the cluster view. The bind mount gives the container access to that socket.

> ⚠️ Verify: The visualizer is a sample application, not a production dashboard. It mounts the Docker socket, which is equivalent to root on the host, and its repository warns against production use. Run it on a lab swarm, or replace it with a read-only monitoring tool.

---

## 13. How Do I Scale a Service?

Change the replica count without deleting the service:

```bash
docker service scale web=9
```

Swarm adds four tasks, spreading them over the nodes with the fewest tasks. It does not restart the five that are already running. `docker service ls` reports `9/9`; `docker service ps web` shows all nine.

```bash
docker service scale web=3
```

Scaling down stops six tasks and leaves three. The service definition now says three, so a node failure will be repaired back to three, not back to nine.

`docker service scale` is shorthand for `docker service update --replicas`. The distinction matters when you script it:

```bash
docker service update --replicas 3 web
```

Both change the desired state. Neither recreates the service, and neither changes the image.

One scheduling detail: scaling up places new tasks on the least loaded nodes, but it does not rebalance tasks that are already running. That is the same design choice that explains what happens when a node comes back in section 14.

---

## 14. What Happens When a Node Dies?

A service is a desired state. Swarm runs a control loop that compares that state with reality and acts on the difference.

| Desired state | Actual state | Action |
| --- | --- | --- |
| 5 replicas | 4 running, 1 node down | Create a replacement task |
| 5 replicas | 6 running | Stop one task |
| Image `nginx:1.21` | Task running `nginx:1.19` | Replace during an update |
| Port 80 published | No listener | Recreate the routing-mesh rule |

In the demo, Hera is powered off. The task that was on Hera is marked `Shutdown`, and a new task appears on one of the surviving nodes. The service returns to its requested count without an operator doing anything.

When Hera comes back, the task does **not** move back. Swarm deliberately avoids disrupting a running task just to even out the load. The official documentation states this directly: a node that reconnects is not automatically given work.

```bash
# Show the redistribution and the old task
docker service ps web

# Force a rolling restart, which also rebalances
docker service update --force web
```

`--force` recreates every task, so it is disruptive. Use it when you actually want a rebalance or a clean restart, not as routine maintenance.

If the swarm loses quorum, running tasks keep running, but this control loop cannot make management changes. That is the boundary between "the application is up" and "the cluster is manageable".

---

## 15. How Do I Update the Image?

`docker service update` changes the service definition and rolls the change out.

```bash
docker service update --image nginx:1.21 web
```

The default update is a rolling update: one task at a time, wait for it to be running, then the next. The service stays available as long as the new image starts.

| Flag | Effect |
| --- | --- |
| `--update-parallelism 1` | Tasks replaced at once (default 1) |
| `--update-delay 10s` | Wait between batches |
| `--update-failure-action pause` | Stop the rollout on failure (default) |
| `--update-failure-action rollback` | Roll back automatically |
| `--update-order start-first` | Start the replacement before stopping the old task |

The instructor's demo scrolls the nginx tags on Docker Hub and points out that `latest` is just a tag. Pinning a version is what makes an update meaningful. `latest` is not a promise that the image changed; if `nginx:latest` and `nginx:1.21` resolve to the same digest, Swarm has nothing to replace. Use a version tag or a digest when you want the rollout to be predictable.

The instructor notes that the old containers remain stopped on their nodes, and `docker service ps` keeps the old tasks visible as `Shutdown`. They are the history you read to see what happened; the rollback itself uses the previous service specification, not the stopped containers.

If the update goes wrong:

```bash
docker service rollback web
```

Rollback restores that previous specification and rolls it out the same way.

---

## 16. Why Did the Ubuntu Service Never Converge?

The instructor creates a service from the `ubuntu` image with no long-running command:

```bash
docker service create --name ubuntu --replicas 2 ubuntu
```

The service never reaches `2/2`. `docker service ps ubuntu` shows tasks cycling through `Starting`, `Running`, and `Failed`.

The reason is the container lifecycle from the Docker chapters. A container lives as long as its PID 1 lives. The `ubuntu` image's default command is a shell that exits immediately when there is no terminal, so PID 1 exits, the container stops, and Swarm sees a task that is not running. It creates another. The loop repeats.

| Standalone container | Swarm service |
| --- | --- |
| Exiting is normal | Exiting is a failed task |
| You see the exit code | Swarm restarts toward the desired count |
| One container | A loop that never converges |

A service needs a process that stays in the foreground:

```bash
docker service create --name ubuntu --replicas 2 ubuntu sleep infinity
```

The deeper limitation is that Swarm only checks whether the container is running. It does not know whether the process inside is doing its job. A database container can be `Running` while the database is down, and Swarm will report the service as converged.

A health check is the usual partial fix. This is an example, not a command from the video:

```bash
docker service create \
  --name db \
  --health-cmd "pg_isready -U postgres" \
  --health-interval 10s \
  --health-retries 3 \
  --replicas 1 \
  postgres
```

Health checks narrow the gap, but they are a check on a process, not a replacement for application monitoring.

---

## 17. What Does "Stateful" Mean Here?

The instructor draws a line: containers are stateless, services are stateful.

His definition of state is the condition of the service: whether it is up or down, how many replicas it should have, which network and volumes it uses. A container that is removed and recreated starts clean; it carries no memory of the previous one. A service remembers its declaration and keeps working toward it.

That is a useful way to think about the control loop, but the word is overloaded.

**As taught:** A container is stateless; a service is stateful.

**Current:** Docker uses "stateful" for an application that stores data across restarts, such as a database. What the instructor describes is **desired state**: the service declares a target, and Swarm reconciles. A stateless web service still has a desired state. The two ideas are different, and mixing them makes stateful workloads look easier than they are.

| Idea | Question it answers |
| --- | --- |
| Desired state | How many tasks should exist, and with what configuration? |
| Stateful application | Does the process need its data to survive a restart? |

Swarm can restart a database task, but it does not move the database's data to the new node. A named volume is local to the node unless you use a shared storage driver. That is why stateful services are the hard part of any orchestrator, and why the course moves to Kubernetes next.

---

## 18. Where Does Swarm Stop?

Swarm covers the orchestration basics: a cluster, manager quorum, services, replicas, rolling updates, and a routing mesh. For a small Docker-only deployment it is enough, and it has the advantage of using the same CLI and the same Compose vocabulary as the rest of the course.

Its limits are just as important:

- It orchestrates Docker containers only.
- Its scheduler has placement constraints and preferences, but no autoscaling and no operator model.
- It can attach a volume, but it does not provide shared storage or move data between nodes.
- The ecosystem and the training material are much smaller than Kubernetes'.
- Docker continues to maintain Swarm mode, but its feature development is smaller than Kubernetes'.

The next chapter is Docker Stack, which takes the Compose file from the previous track and deploys it as a set of swarm services. After that, Portainer adds a UI, and the course moves to Kubernetes.

---

## Related

- **[Docker Compose](../docker-compose/01-docker-compose.md)** - the single-host version of the service file that a stack deploys
- **[Networking](../docker/10-networking.md)** - bridge networks and port publishing, the local version of ingress
- **[Storage](../docker/11-storage.md)** - volumes and bind mounts, and why they are node-local
- **[Docker track](../docker/README.md)** - the primitives Swarm schedules
- **[Swarm track](README.md)** - the other sessions in this track

## 📌 Summary

- Swarm mode is built into Docker Engine; `docker swarm`, `docker node`, and `docker service` are part of the standard CLI.
- A swarm is a set of Docker hosts called nodes, each either a manager or a worker.
- Managers hold the Raft state and accept management commands; workers run tasks and reject those commands.
- Keep an odd number of managers, normally 1, 3, 5, or 7; a majority must agree before the state changes.
- `docker swarm init --advertise-addr` turns the first manager into the cluster; port 2377 is the management port.
- `docker swarm join-token worker` or `manager` prints the join command; the token is a secret and can be rotated.
- A service is the unit of declaration; a task is one scheduled container, and `docker service ps` shows both the desired and current state.
- `docker service create` waits for convergence by default; `--detach` returns before the tasks are running.
- The ingress overlay network and its routing mesh publish a port on every node and forward to an active task.
- `docker service scale` changes the replica count without recreating the service.
- Swarm replaces tasks when a node fails, but it does not rebalance tasks when the node returns; `docker service update --force` does.
- `docker service update --image` performs a rolling update; `docker service rollback` restores the previous specification.
- A service task must keep PID 1 alive; an image whose default command exits will loop forever and never converge.
- Swarm checks that a container is running, not that the application inside is healthy.
- The chapter uses "stateful" for desired state; in Docker's documentation, a stateful application is one that keeps data across restarts.
