---
title: Containers - Introduction
aliases:
  - What is a container
  - Container Introduction
track: docker
session: "00:00:00 - 00:19:49"
source: Docker and Kubernetes course (Arabic)
tags:
  - docker
  - containers
  - fundamentals
---

# Containers: Introduction

[Docker track](README.md) · **Next:** [Container Architecture](02-container-architecture.md)

## 1. What Does This Course Cover?

The course walks from the problem containers solve, through Docker, to orchestrating containers with Swarm and Kubernetes. The instructor states the path up front:

| Part | Topic                         | Timestamp |
| ---- | ----------------------------- | --------- |
| 1    | Containers in general         | 00:00:30  |
| 2    | Container architecture        | 00:19:49  |
| 3    | Docker                        | 00:50:14  |
| 4    | Working with containers       | 02:48:28  |
| 5    | Working with images           | 01:51:17  |
| 6    | Networking and storage        | 03:03:40  |
| 7    | Docker Compose                | 06:16:10  |
| 8    | Docker Swarm and Docker Stack | 07:04:52  |
| 9    | Introduction to Kubernetes    | 08:36:37  |

The closing line of the intro sets the goal: "how we can put the snakes in the box" - **containers first**, **orchestration second**.

---

## 2. What Is a Container?

The instructor's first definition is deliberately loose, and he says so: the idea **may raise more questions** than it answers at this stage.

**A container is a fast, lightweight way to bundle an application together with everything it requires, and to deploy that bundle efficiently.**

Breaking the definition down:

| Element                  | Meaning                                                                           |
| ------------------------ | --------------------------------------------------------------------------------- |
| **Bundle**               | The application plus its requirements and dependencies                            |
| **Box**                  | The artefact you move around and run                                              |
| **Efficient deployment** | Run more than one copy of the same application without repeating the installation |

> ⚠️ Verify: The transcript of the definition itself is noisy ("طريقة سهلة سريعة خفيفة الوزن"). The wording above is reconciled with the explanation that follows it, not read word for word.

---

## 3. Why Compare Containers With Virtual Machines?

The course returns to virtual machines constantly, and the instructor explains why the comparison is not a contest:

- **Containers are easiest to understand by contrast.** Naming what a VM does, and what it costs, makes the container's boundaries visible.
- **The goal is choosing the right tool.** Not proving that one replaces the other.

He is explicit about this: "We are not saying containers are better." Later chapters show workloads where a VM is the correct choice.

---

## 4. What Did Deployment Look Like Before Virtualization?

The starting point is a physical server:

1. Buy a server: CPU, RAM, disks, network.
2. Install an operating system on it.
3. Install your applications and their dependencies on that OS.

This works until you need a second application. The obvious move is a second physical server, with its own OS, its own installation, and its own maintenance. **The pattern repeats for every new application**, and for every application that needs a different OS.

The waste shows up when the hardware is large:

- A machine with 16 or more cores sits **mostly idle** because **one workload cannot consume it**.
- Different applications **need different** operating systems, so you buy a separate machine for each.
- Security and performance isolation push you toward one dedicated server per role: one for the web tier, one for the database.

> ⚠️ Verify: The transcript gives "16 cores" and then a second, much larger figure that came through as "238 cores". The exact number is unreliable; **the point** is that physical servers are routinely far larger than the single workload they host.

---

## 5. What Is a Hypervisor?

Virtualization puts a layer between the hardware and the operating systems, so one physical server can host many virtual machines.

**The hypervisor is the layer that virtualizes the hardware** and makes each guest OS believe it is talking to real hardware directly.

Two components are involved, and the instructor separates them:

| Component               | Job                                                    |
| ----------------------- | ------------------------------------------------------ |
| **Hypervisor**          | Virtualizes the hardware and runs the guest machines   |
| **Management software** | Lets you create, start, stop, and configure the guests |

When you allocate 4 cores and 8 GB of RAM to a VM, the hypervisor carves them out of the physical machine. A 256-core host can hand 4 cores to one guest and a slice of cores to another.

![Xournal diagram of app, OS, and hardware stacks, a hypervisor layer, a DevOps build-and-ops split, and separate web, app, and database VMs at 00:14:11](../notes/images/docker-01-vm-hypervisor.png)

*Video frame at 00:14:11: the whiteboard links the hypervisor layer to the VM stacks and the DevOps build-versus-ops split.*

### 5.1 What are the hypervisor types?

| Type                    | Runs on                                         | Example given                           |
| ----------------------- | ----------------------------------------------- | --------------------------------------- |
| **Type 1 (bare metal)** | The hardware directly, no host OS underneath    | VMware ESXi-class hypervisors           |
| **Type 2 (hosted)**     | An existing operating system, as an application | VMware Workstation, VirtualBox, Hyper-V |

**The distinction matters** for what "the machine" means: with type 1, the first thing the server does at boot is **virtualize**; with type 2, **the host OS boots first** and the hypervisor is **just another program**.

### 5.2 Can VMs span machines?

Yes. You can add a second physical server, run more VMs on it, and cluster the two hosts together, so capacity and placement stop being tied to one box.

---

## 6. Where Does DevOps Fit in a Virtualized World?

The instructor splits the work in two, and the split is the reason the next chapter exists:

| Side    | Responsibility                                                   |
| ------- | ---------------------------------------------------------------- |
| **Dev** | Create the VM, install and configure what the application needs  |
| **Ops** | Manage the lifecycle: create, delete, back up, restore, snapshot |

Ops does not care what runs inside the machine. Ops cares that the machine can be created, moved, backed up, restored, and destroyed on demand.

---

## 7. What Is the "Operating System Tax"?

This is the central argument of the chapter.

**Every VM carries a complete operating system, and you pay for it whether or not the application uses it.**

| Cost                               | Detail                                                                |
| ---------------------------------- | --------------------------------------------------------------------- |
| **RAM and CPU**                    | The guest OS consumes memory and cycles before the application starts |
| **Disk**                           | A full OS image per VM, duplicated across every instance              |
| **Installation and configuration** | Time spent before the application is reachable                        |
| **Patching**                       | Every OS needs updates, and every update is a maintenance window      |
| **Licensing**                      | Non-Linux guests need licenses, and support contracts                 |
| **People**                         | Someone must understand the OS and keep it healthy                    |

The instructor calls this **the OS tax**: resources and effort spent on the operating system **rather than** on the application.

**The tax grows with scale**. A front end behind a load balancer that takes a thousand requests per second may need 40, 50, or 60 instances, plus the same count again on the back end. **Each instance repeats the full OS cost**, and the OS cost is often larger than the application itself.

---

## 8. Why Are VM Templates Not Enough?

Templates attack the installation time, and they help:

- Build a VM once, configure it fully, then convert it into a template.
- New environments start from a copy of that template instead of a fresh install.

But three problems remain:

1. **Someone has to understand the technology.** Templates do not remove the skill requirement; they assume an operator who knows how the VM should be configured.
2. **You still need a template per configuration.** Node, Hadoop, or a specific database setup each need their own prepared image.
3. **The application is still separate.** A template gives you a machine. The application bundle and its dependencies are a different concern, and they still have to be installed and kept in sync.

The instructor's test case is blunt: a developer should be able to hand over an application bundle and say "run any number of copies of this", without the receiver knowing how the installation works or what is inside the bundle. **A VM template cannot express that**.

---

## 9. So What Do Containers Change?

The chapter ends by pointing at the answer rather than proving it:

- You bundle the application with its dependencies, once.
- The bundle runs the same way wherever it lands.
- Running more copies costs no extra installation.
- The operator does not need to know what is inside.

The rest of the course fills in how that bundle is built, shipped, networked, stored, and orchestrated.

---

## Related

- **[Container Architecture](02-container-architecture.md)** - how sharing the host kernel works, and what namespaces and cgroups actually do
- **[Docker track index](README.md)** - all sessions in order

## 📌 Summary

- A container packages an application with its dependencies into a single lightweight unit.
- Virtual machines are the reference point: understanding what they cost explains why containers exist.
- The pre-virtualization pattern was one OS per application per physical server, with most of the hardware left idle.
- A hypervisor virtualizes the hardware; management software operates the guests. Type 1 runs on bare metal, type 2 runs on a host OS.
- Every VM pays an OS tax: RAM, CPU, disk, patching, licensing, and the people to maintain it.
- VM templates cut installation time but still require skill and one template per configuration, and they do not package the application.
- The course's target is a bundle that anyone can deploy, at any scale, without knowing what is inside it.
