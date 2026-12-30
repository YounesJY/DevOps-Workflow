---
title: Kubernetes High Level Architecture
aliases:
  - Kubernetes architecture
  - Control plane
  - Worker node components
track: kubernetes
session: "08:41:25 - 08:56:10"
source: Docker and Kubernetes course (Arabic)
tags:
  - kubernetes
  - architecture
  - control-plane
  - kubelet
---

# Kubernetes High Level Architecture

[Kubernetes track](README.md) · **Previous:** [Introduction to Kubernetes](01-kubernetes-introduction.md) · **Next:** [Installing Minikube](03-installing-minikube.md)

## 1. What Does the Control Plane Do?

It is the part of the cluster that accepts requests, stores the desired state, and decides what should happen. The containers run on the workers; the decisions are made here.

The instructor picks up the comparison from the introduction: a Swarm manager is the control plane of a swarm, and a Kubernetes control plane node is the same idea with more components. He also allows more than one, as Swarm does, so the control plane is not a single point of failure by design.

| Control plane component | Question it answers |
| --- | --- |
| API server | How do clients talk to the cluster? |
| etcd | Where is the cluster state stored? |
| Scheduler | Which node should run this workload? |
| Controller manager | Is the actual state still the desired state? |
| Cloud controller manager | How does the cluster talk to a cloud provider? |

Only the first four are always present. The cloud controller manager appears when the cluster runs on a cloud that needs it.

**A control plane node does not run your application containers.** It runs the components that decide where they go.

---

## 2. What Is the API Server?

The API server is the front door of the cluster. Every request, from `kubectl`, from a dashboard, or from a program, arrives here.

The instructor's analogy is the Docker engine. When you type `docker container run`, the CLI sends the request to the daemon, and the daemon decides what to do. In Kubernetes, the client sends the request to the API server, and the API server validates it, stores it, and lets the rest of the control plane react.

| Docker | Kubernetes |
| --- | --- |
| `docker` CLI | `kubectl` |
| Docker daemon socket | API server |
| Daemon executes the command | Controllers and kubelets execute the request |

Kubernetes does not require a particular client. The instructor lists several ways to reach the same API:

| Client | What it is |
| --- | --- |
| `kubectl` | The official CLI and the one the course uses |
| Dashboard | A web UI, often shipped by a distribution |
| REST calls | Plain HTTP against the API |
| Client libraries | Python, Go, Java, and others |

Everything is a client of the same REST API. `kubectl` is not privileged; it is a convenience wrapper over HTTP requests. That is why a Python script, a CI job, and a dashboard can all do the same things.

```bash
kubectl version --client
kubectl cluster-info
```

The first command prints the client version. The second asks the API server for the cluster endpoints, which is the simplest proof that the front door is reachable.

---

## 3. Where Is the Cluster State Stored?

In `etcd`, a distributed key-value store that holds the configuration of the whole cluster.

Every object you create is written there: the service definitions, the deployment specs, the secrets, the node registrations. The API server is the only component that talks to `etcd` directly; everything else goes through the API server.

| Fact | Consequence |
| --- | --- |
| `etcd` is the source of truth | If it is lost, the cluster's state is lost |
| It is a distributed store | It needs an odd number of members for quorum |
| It holds secrets | It must be encrypted and backed up |
| It runs on the control plane | Losing the control plane loses the store |

The practical rule is the one the instructor gives: back up `etcd`. A backup of the store plus the manifests is a recoverable cluster; a backup of the nodes is not.

```bash
kubectl get pods -n kube-system
```

On a self-managed cluster, the `etcd` pod appears in `kube-system`. On a managed cluster, the provider hides it, which is one of the things you pay for.

---

## 4. Who Decides Where Work Runs?

The scheduler. It watches for workloads that have no node assigned and picks one.

It does not start the container. It writes a binding that says "this workload belongs on that node", and the agent on the node does the rest.

The scheduler's decision is a fit problem: does the node have enough CPU and memory, does it match the selector or affinity rules, does it tolerate the node's taints, and is the node healthy? When no node fits, the workload stays pending and the reason is reported in its events.

| Scheduler input | Example |
| --- | --- |
| Resource requests | 500m CPU and 512Mi memory |
| Node selectors and affinity | Run only on nodes with an SSD label |
| Taints and tolerations | Avoid nodes reserved for a different team |
| Topology | Spread replicas across zones |

The scheduler is part of the control plane, and it is replaceable: a cluster can run a different scheduler implementation, as long as it writes the same bindings.

**As taught:** The scheduler's job is to create deployments, pods, and containers whenever a deployment is created or a ReplicaSet changes.

**Current:** The scheduler only chooses a node for pods that have no node yet, and records that choice as a binding. The objects are created by controllers: the Deployment controller creates ReplicaSets, the ReplicaSet controller creates pods, and the kubelet on the chosen node asks the runtime to start the containers. Keeping the two roles apart matters when a pod stays `Pending`: the scheduler had no node to choose, so the creation never became a running container.

---

## 5. Who Keeps the Desired State?

The controller manager. It runs a set of controllers, and each controller watches one kind of object and compares the desired state with the actual state.

The pattern is always the same: observe, compare, act. If a deployment asks for three replicas and only two exist, the controller creates one. If a node stops reporting, the node controller marks it unhealthy, and the replacement workloads are scheduled elsewhere.

| Controller | What it reconciles |
| --- | --- |
| Node controller | Node health and eviction |
| ReplicaSet controller | The number of running copies |
| Deployment controller | Rollouts and rollbacks between ReplicaSets |
| Endpoint controller | Which pods back a service |
| Job controller | Run-to-completion workloads |

The instructor describes this as the component that continuously asks whether the cluster still matches the configuration. That is the reconciliation loop, and it is what "declarative" means in practice: you write the target once, and controllers keep walking toward it.

**Nothing in this loop needs you to run a command.** A failed pod is replaced because a controller noticed, not because someone typed `docker start`.

---

## 6. What Is the Cloud Controller Manager?

It is the optional component that connects Kubernetes to a cloud provider's API.

A cluster on bare metal does not need it. A cluster on AWS, Azure, or Google Cloud uses it to create load balancers, attach routes, and manage node lifecycle through the provider instead of through the cluster alone.

| Without it | With it |
| --- | --- |
| Nodes are machines you manage | Nodes can be created and removed by the provider |
| A service of type LoadBalancer stays pending | The cloud provisions a real load balancer |
| Storage is whatever you install | The provider's block storage can be requested |

It is the seam between the portable part of Kubernetes and the provider-specific part, which is why the course treats it as a detail rather than a core component.

---

## 7. What Runs on a Worker Node?

Two agents, and the container runtime they drive.

| Component | Role |
| --- | --- |
| `kubelet` | The node agent; talks to the API server, starts and stops containers, reports status |
| `kube-proxy` | Implements service networking and load balancing on the node |
| Container runtime | Actually runs the containers (containerd, CRI-O, Docker in older clusters) |

The `kubelet` is the component that makes a node a node. It registers the node with the API server, watches for workloads assigned to it, asks the runtime to start the containers, and reports back what happened. If the kubelet stops, the node stops accepting work even if the machine is still up.

The `kube-proxy` is about addresses. A service gets a stable virtual IP, and the proxy programs the node's networking so traffic to that IP reaches one of the pods behind it. The implementation is usually iptables or IPVS rules.

**The instructor groups name resolution under the proxy. That is where the explanation needs a correction.**

**As taught:** `kube-proxy` handles pod and service IPs, name translation, and load balancing.

**Current:** `kube-proxy` implements Service routing and load balancing. Cluster DNS is a separate component, CoreDNS, which resolves service names to the service IP. Some newer clusters replace `kube-proxy` entirely with an eBPF-based data plane, but the Service abstraction is the same.

---

## 8. How Do the Components Fit Together?

Follow one request from a client to a running container.

| Step | What happens |
| --- | --- |
| 1 | `kubectl apply` sends the object to the API server |
| 2 | The API server validates it and writes it to `etcd` |
| 3 | A controller notices the new desired state and creates the workload objects |
| 4 | The scheduler picks a node and binds the workload to it |
| 5 | The `kubelet` on that node sees the assignment and calls the runtime |
| 6 | The runtime pulls the image and starts the container |
| 7 | The `kubelet` reports the result back to the API server |
| 8 | Controllers keep comparing and correcting from there |

![Xournal sketch of a Kubernetes manager and workers: API server connected to kubectl, the dashboard, and a Python API, with etcd below at 08:46:46](../notes/images/k8s-02-control-plane.png)

*Video frame at 08:46:46: the control-plane sketch - manager with API server and `etcd`, clients (`kubectl`, dashboard, Python REST), and three worker boxes.*

Two things are worth noticing.

First, no component does everything. The API server does not schedule, the scheduler does not start containers, and the kubelet does not decide placement. Each one has one job, and the handoffs are the architecture.

Second, the loop is asynchronous. `kubectl apply` returns when the object is stored, not when the container is running. The state you see afterwards is the result of the controllers catching up.

---

## 9. How Do I Install a Cluster?

There are two families of installation, and the course uses the second.

| Family | Examples | Who manages the control plane |
| --- | --- | --- |
| Managed | GKE, EKS, AKS | The cloud provider |
| Self-managed | kubeadm, k3s, Minikube | You |

For learning, the course uses **Minikube**: an installer that puts every Kubernetes component on one machine. It is not a production topology. It is a complete cluster in a VM or a container, small enough to run on a laptop.

| Requirement | Value |
| --- | --- |
| CPU | 2 cores |
| Memory | 2 GB free |
| Disk | 20 GB free |
| Driver | Docker, Podman, VirtualBox, Hyper-V, or another VM/container manager |
| OS | Linux, macOS, or Windows |

The driver is the layer Minikube uses to create the machine that holds the cluster. On Linux it can use Docker or Podman directly; on macOS it often uses a VM driver; on Windows it uses Hyper-V or Docker.

One platform detail from the session is still true: the control plane components run on Linux. Worker nodes can be Linux or Windows. A Windows machine can host workers, but the managers are Linux.

> ⚠️ Verify: Minikube's driver names, minimum versions, and default runtime change between releases and differ by platform. The values above are the course's 2022 baseline; check `minikube start --help` and the current docs before installing. Session 03 covers the actual installation.

---

## 10. What About Container Runtimes?

Kubernetes does not care which runtime you use, as long as it implements the Container Runtime Interface (CRI).

The runtime is the piece that pulls the image and starts the process. Kubernetes talks to it through CRI, so containerd, CRI-O, and the older Docker integration are interchangeable from the cluster's point of view.

| Runtime | Status in the course's era | Status now |
| --- | --- | --- |
| Docker | The common default | Removed from the core through `dockershim` in v1.24 |
| containerd | Available through CRI | The common default in managed clusters and Minikube |
| CRI-O | Available through CRI | Common on OpenShift and other distributions |

**As taught:** Docker is the default runtime, and the choice of runtime does not matter much.

**Current:** Kubernetes removed the built-in Docker integration (`dockershim`) in v1.24. Docker-built images still run, because they follow the OCI image format, but the runtime on the node is usually containerd or CRI-O. The instructor's larger point survives: the container concept is the same, and the cluster does not depend on which CRI implementation you choose.

```bash
kubectl get nodes -o wide
```

The `CONTAINER-RUNTIME` column shows what each node actually uses. On a current Minikube cluster it is usually `containerd://...`.

---

## 11. How Often Does Kubernetes Change?

Faster than most platforms, and the course is honest about the maintenance cost.

The instructor says a new version arrives every three months. That is close to the old cadence, but the schedule has settled since.

**As taught:** Kubernetes releases a new version every three months.

**Current:** The project ships roughly three minor releases a year, about every fifteen weeks. Each release carries deprecations, and the API deprecation policy gives you a defined window before a removed API stops working. Upgrade planning is part of running a cluster, not an optional chore.

| Consequence | What to do |
| --- | --- |
| Frequent minor releases | Read the release notes and deprecation guide |
| API removals | Test manifests against the target version before upgrading |
| Managed clusters | Let the provider handle the control plane, plan the node pools |
| Self-managed clusters | Upgrade the control plane, then the kubelets, then the workloads |

This is also why the course keeps returning to the official documentation: a tutorial ages quickly, but the component model and the API conventions change much more slowly.

---

## Related

- **[Introduction to Kubernetes](01-kubernetes-introduction.md)** - the definition and the track plan this session fills in
- **[Docker Swarm](../swarm/01-docker-swarm.md)** - the manager/worker model the control plane mirrors
- **[Docker Engine Architecture](../docker/06-docker-engine-architecture.md)** - the client-daemon split behind the API server analogy
- **[Kubernetes track](README.md)** - the sessions that follow this architecture

## 📌 Summary

- A control plane node stores state and makes decisions; application containers run on worker nodes.
- The API server is the front door: `kubectl`, dashboards, REST calls, and client libraries all use it.
- `etcd` is the source of truth for cluster state and must be backed up and encrypted.
- The scheduler binds workloads to nodes that fit their resource requests and constraints; it does not start containers.
- The controller manager reconciles desired and actual state through controllers such as Node, ReplicaSet, and Deployment.
- The cloud controller manager is optional and connects the cluster to a provider's load balancers, routes, and node lifecycle.
- The `kubelet` is the node agent: it registers the node, runs assigned workloads, and reports status.
- `kube-proxy` implements Service routing and load balancing; cluster DNS is CoreDNS, not the proxy.
- A request flows from the API server to `etcd`, through controllers and the scheduler, to the kubelet and the runtime.
- `kubectl apply` returns when the object is stored, not when the container is running.
- Managed clusters (GKE, EKS, AKS) hide the control plane; self-managed clusters expose it.
- Minikube puts every component on one machine and is the course's local install; the control plane remains Linux-only.
- Docker was the default runtime in 2022; `dockershim` was removed in v1.24, and containerd is the common default now.
- Kubernetes ships about three minor releases a year, so upgrade and deprecation planning are part of operations.
