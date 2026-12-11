---
title: Introduction to Kubernetes
aliases:
  - Kubernetes
  - K8s
  - Kubernetes introduction
track: kubernetes
session: "08:36:37 - 08:41:25"
source: Docker and Kubernetes course (Arabic)
tags:
  - kubernetes
  - orchestration
  - introduction
---

# Introduction to Kubernetes

[Kubernetes track](README.md) · **Previous:** [Portainer](../swarm/03-portainer.md) · **Next:** [High Level Architecture](02-kubernetes-high-level.md)

## 1. Where Does Kubernetes Pick Up?

It picks up exactly where Swarm stopped: with services and replicas.

The previous chapters ended with a service that declares five replicas, and a scheduler that keeps five containers running. The instructor repeats that idea at the start of this session to make the continuity explicit: five replicas of a container, managed together, are a service, and a service is the unit with a desired state.

Kubernetes is built on the same idea. What changes is the amount of machinery around it.

| Question | Swarm's answer | Kubernetes' answer |
| --- | --- | --- |
| How many copies? | `replicas` on a service | A declared replica count |
| Who places them? | The Swarm scheduler | The Kubernetes scheduler |
| What runs them? | Tasks on worker nodes | Workloads on worker nodes |
| How is it declared? | `docker service` or a stack file | YAML applied to the API |

**This session is the bridge, not the architecture.** It establishes why Kubernetes exists, where it came from, and what the rest of the track will cover. The components come next.

---

## 2. What Is Kubernetes?

The official definition is worth keeping close, because it names the two ideas the course keeps returning to:

> Kubernetes is a portable, extensible, open source platform for managing containerized workloads and services, that facilitates both declarative configuration and automation.

Unpacked, that is four claims:

| Claim | Meaning |
| --- | --- |
| Portable | The same workloads run on a laptop, on-premises, and in any major cloud |
| Extensible | New capabilities are added through APIs and controllers, not by forking the core |
| Declarative | You describe the desired state, and controllers move the actual state toward it |
| Automated | Scheduling, restarts, scaling, and rollouts happen without a human issuing each step |

It is not a PaaS and it is not a build system. It does not compile your code or provide your database. It runs containers and manages the resources around them, and it leaves the application choices to you.

The course uses "container orchestration platform" as the short version. That is accurate as far as it goes; the declarative part is what separates Kubernetes from a script that starts containers.

---

## 3. Where Did It Come From?

Kubernetes grew out of Google's internal container system, Borg, and was released as open source in 2014.

| Year | Event |
| --- | --- |
| Early 2000s | Google builds Borg to schedule its internal workloads |
| 2013 | The Kubernetes repository starts |
| 2014 | Google open-sources Kubernetes |
| 2016 | CNCF accepts Kubernetes as an incubating project |
| 2018 | CNCF marks Kubernetes as graduated |

Google donated the project to the Cloud Native Computing Foundation, the organization that hosts and governs cloud-native projects. That transfer is why Kubernetes is not a Google product with a community license: it belongs to a vendor-neutral foundation, and the major clouds implement and sell it without owning it.

The instructor describes it as a project about twenty years old that began at Google. The twenty-year figure fits the lineage, not the project.

**As taught:** Kubernetes is a project of about twenty years, started at Google under the name Borg, then donated to the CNCF.

**Current:** Kubernetes was open-sourced in 2014. Borg is the older internal system that inspired it, and Kubernetes' own documentation describes the project as combining "over 15 years of Google's experience" rather than as a twenty-year-old codebase.

The distinction matters when you read histories: Borg is the ancestor, Kubernetes is the open-source descendant, and the CNCF is the owner of the descendant.

---

## 4. Why the Name?

Kubernetes comes from a Greek word for the person who steers a ship: a helmsman or pilot.

The metaphor is deliberate. Containers are cargo, the cluster is the ship, and Kubernetes is the thing that steers. The instructor uses the same image, and it explains the logo as well: a ship's wheel.

The abbreviation is mechanical. There are eight letters between the `K` and the `s` in "Kubernetes", so it becomes `K8s`:

```text
K u b e r n e t e s
K 8 s
```

Both names are used interchangeably in documentation and job listings. The full name is the project; `K8s` is the shorthand.

---

## 5. Why Is It the Center of the Cloud?

Every major cloud sells a managed Kubernetes service:

| Cloud | Managed service |
| --- | --- |
| Google Cloud | Google Kubernetes Engine (GKE) |
| Amazon Web Services | Elastic Kubernetes Service (EKS) |
| Microsoft Azure | Azure Kubernetes Service (AKS) |

The instructor's claim is stronger than that: he says there is no cloud without Kubernetes, and that the orchestration component inside the big clouds is Kubernetes. The first half is a fair description of the market. The second half needs a qualifier.

**Every major cloud offers Kubernetes, and many of their container platforms are built on it. Not every service inside a cloud runs on Kubernetes.** A managed database, an object store, or a serverless function may use entirely different infrastructure. The instructor makes a similar clarification himself: he is not saying Kubernetes is installed in every corner of every cloud, but that it is the orchestration layer the cloud platforms expose.

For a learner, the practical reading is the first one: Kubernetes is the common interface to running containers on someone else's machines, which is why the same manifests work across providers.

---

## 6. Why Does It Feel Hard?

Because the architecture has many components, and they are all introduced at once.

The instructor is direct about this. The concepts are not the hard part; the component map is. A Kubernetes cluster has a control plane, a set of worker nodes, a scheduler, an API server, a store for cluster state, networking pieces, and a CLI, and each one has a name and a role.

He also sets the expectation for the course: you do not need every detail. You need the basic components and the way they fit together, because that is what you will use and troubleshoot.

| Learn deeply | Learn at the level of "what it does" |
| --- | --- |
| How to declare a workload | Every controller and its edge cases |
| How services find each other | Every networking plugin |
| How a rollout and a rollback work | Every storage driver |
| Where to look when a workload is stuck | The full API surface of the control plane |

The official documentation is the reference for the parts the course skips. The course is a map, not an encyclopedia.

---

## 7. How Does It Compare to Swarm?

The shape is the same: a cluster with manager nodes and worker nodes.

The instructor compares the two directly. Like Swarm, Kubernetes has a control plane, and like Swarm, it has workers that run the containers. The number of workers is not fixed; you add nodes as the workload grows.

| Piece | Swarm | Kubernetes |
| --- | --- | --- |
| Cluster | A swarm | A cluster |
| Control plane | Manager nodes | Control plane nodes |
| Workers | Worker nodes | Worker nodes |
| Unit of work | Service and task | Workload (named later) |
| Declared state | Service spec | Object spec applied to the API |
| Client | `docker` | `kubectl` |

The last two rows are where the tracks separate. Swarm's client is the Docker CLI, and its declared state is a service or a stack file. Kubernetes exposes an API, and everything, including the CLI, is a client of that API.

**The vocabulary transfer is the point of this session.** If the Swarm chapters made sense, the Kubernetes chapters describe the same problem with more parts and different names.

---

## 8. What Is the Plan for This Track?

Four steps, stated in the session:

| Step | What it covers |
| --- | --- |
| 1. High-level architecture | The cluster, the control plane, and the workers |
| 2. A small installation | A local cluster you can run on one machine |
| 3. The basic components | The pieces inside the control plane and the nodes |
| 4. A sample deployment | Apply a workload, expose it, and watch it run |

The order is deliberate. The architecture explains the installation, the components explain the behavior, and the deployment proves the whole thing works.

The course does not attempt a production cluster. It installs a small local one, which is enough to see the objects and the feedback loop. The next sessions fill in each step.

---

## 9. What Do I Need Before Starting?

Three things from the earlier tracks:

| Prerequisite | Why it matters |
| --- | --- |
| Containers and images | Kubernetes schedules containers; an image is the thing it runs |
| A container runtime | The nodes need something to run the image |
| Orchestration vocabulary | Services, replicas, scheduling, and desired state carry over from Swarm |

The instructor adds a broader argument for learning it at all. He cites a Google figure of billions of containers created every day, and says that even if you never become a DevOps engineer, a microservices architecture forces you to understand containers, runtimes, and the orchestrator above them.

> ⚠️ Verify: The "billions of containers per day" figure is quoted from the lecture. Google's published numbers vary by year and by whether they count containers, pods, or tasks, so treat the figure as an order of magnitude rather than a current statistic.

The honest prerequisite is smaller than the list suggests: if you can build an image and explain why a service has replicas, you are ready for the architecture.

## Related

- **[Docker Swarm](../swarm/01-docker-swarm.md)** - the cluster, services, and replicas this session builds on
- **[Docker Stack](../swarm/02-docker-stack.md)** - the declarative file model that Kubernetes replaces with an API
- **[Portainer](../swarm/03-portainer.md)** - the UI view of the swarm this track leaves behind
- **[Kubernetes track](README.md)** - the sessions that follow this introduction

## 📌 Summary

- Kubernetes continues the Swarm story: services, replicas, and a scheduler that closes the gap to the desired state.
- The official definition calls it a portable, extensible, open-source platform for containerized workloads, with declarative configuration and automation.
- It does not build images or provide a database; it runs containers and manages the resources around them.
- Google open-sourced Kubernetes in 2014; Borg is the older internal system that inspired it.
- The CNCF accepted Kubernetes in 2016 and graduated it in 2018, which is why no single vendor owns it.
- The name is Greek for helmsman or pilot; `K8s` abbreviates the eight letters between `K` and `s`.
- Every major cloud sells managed Kubernetes (GKE, EKS, AKS), but not every cloud service runs on it.
- The hard part is the component map, not the idea; the course teaches the basic components and skips the rest.
- A cluster has control plane nodes and worker nodes, the same shape as a Swarm.
- The track follows four steps: architecture, local install, basic components, sample deployment.
- Containers, images, and the Swarm vocabulary are the real prerequisites.
- The "billions of containers a day" figure is an order of magnitude, not a precise current number.
