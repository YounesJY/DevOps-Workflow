---
title: Container Architecture
aliases:
  - How containers work
  - Kernel sharing
track: docker
session: "00:19:49 - 00:50:14"
source: Docker and Kubernetes course (Arabic)
tags:
  - docker
  - containers
  - architecture
  - cgroups
  - namespaces
---

# Container Architecture

[Docker track](README.md) · **Previous:** [Containers: Introduction](01-containers-introduction.md) · **Next:** [Docker Introduction](03-docker-introduction.md)

## 1. What Is the Core Problem With Virtual Machines?

The previous chapter ended on the OS tax. This chapter answers it directly.

**The problem is the complete operating system inside every virtual machine.** Strip that away and most of the cost disappears.

The instructor frames the fix as a question: what if you kept only the application and its dependencies, and dropped the operating system that carries them?

---

## 2. Which Parts of an OS Does an Application Actually Need?

An operating system is two very different halves, and the split is the whole argument.

| Half            | What it does                                       | Does the application need it?                   |
| --------------- | -------------------------------------------------- | ----------------------------------------------- |
| **Kernel mode** | Talks to the hardware: CPU, memory, disks, network | Yes, but one kernel can serve many applications |
| **User mode**   | Shell, GUI, system services, utilities, libraries  | Only the pieces the application actually calls  |

A virtual machine duplicates both halves for every guest. The kernel is the expensive, privileged part, and it is also the part that does not need duplicating: the host already has one running.

![Xournal sketch of VM clones from a template and an OS stack split into user mode and kernel mode at 00:30:50](../notes/images/docker-02-template-and-os-modes.png)

*Video frame at 00:30:50: VM clones spawn from a template beside the OS box divided into user mode and kernel mode.*

> ⚠️ Verify: The transcript mixes "user mode" with what it calls "OS specifications" (distro-level userland). The distinction above is the accurate one; the instructor's phrasing is looser.

---

## 3. What If Containers Shared the Host Kernel?

This is the pivot of the chapter.

**A container is the application plus the user-mode pieces it needs, running on the kernel that the host already provides.**

Compare the two models:

| | Virtual machine | Container |
| --- | --- | --- |
| Kernel | One per VM | One per host, shared |
| Userland | Full OS per VM | Only what the app needs |
| Boot | Full OS boot | Process start |
| Size | Gigabytes | Megabytes |
| Isolation | Hardware-level | Kernel-level (namespaces, cgroups) |

So a container is not a small VM. It is a process group on the host kernel, dressed with just enough userland to run one application.

---

## 4. Does Every Linux Distribution Have Its Own Kernel?

The instructor's answer is that the Linux kernel is one thing, and distributions differ above it.

- Ubuntu, Debian, Fedora, CentOS, SUSE, Alpine, Kali: the difference between them is the user-mode layer - the package manager, the init system, the default tools, the versions.
- The kernel underneath is the same kernel.

That is what makes the container trick possible: you borrow the host kernel and append only the distro userland your application expects. An Ubuntu application can run on a host running a different distribution, as long as the kernel interfaces it uses are present.

> ⚠️ Verify: "One kernel" is a simplification. Distributions ship different kernel versions, patches, and configurations, and a container built against a newer kernel interface can fail on an older host. The practical rule is that the container needs a host kernel new enough and configured with the features it uses.

### 4.1 Which containers can run on which host?

The kernel is the compatibility boundary:

| Container | Runs on Linux host | Runs on Windows host |
| --- | --- | --- |
| Linux container | Yes | Only through a Linux VM or WSL2 |
| Windows container | No | Yes |

A Windows application that depends on Windows-only APIs cannot be packaged into a Linux container, because the Linux kernel does not implement those interfaces. This is why "container" alone says nothing about portability: the kernel family decides.

---

## 5. How Do Layers Work?

The instructor builds the model from something already familiar: virtual machine disks.

In a hypervisor you have two disk types:

| Disk | Role |
| --- | --- |
| **Base disk (base image)** | The read-only original: OS installed and configured |
| **Differencing disk (delta)** | Only the changes made on top of the base |

Every clone starts from the same base and writes only its differences, so N machines cost one base plus N small deltas.

Containers reuse the idea for filesystems:

1. Start from a base image: the distro userland.
2. Install a package: that change becomes a layer.
3. Add an editor or a runtime: another layer.
4. Edit a config file: another layer.

Each layer is a diff against the one below it. A layer can add, modify, or delete files.

**The final container filesystem is the stack of all layers, in order.**

### 5.1 Why layers instead of full copies?

The same reason as differencing disks: storage and transfer cost.

- Ten containers based on the same base image store the base once.
- Pulling a new image downloads only the layers the host does not already have.
- Layers are immutable, so they can be shared safely between containers.

> ⚠️ Verify: The mapping of container layers to hypervisor differencing disks is an analogy for teaching, not an implementation detail. Overlay filesystems and image layers are related concepts but not the same mechanism.

---

## 6. What Is the Difference Between an Image and a Container?

This is the second pivot of the chapter, and the instructor maps it directly onto the VM vocabulary.

| VM world | Container world |
| --- | --- |
| VM template | **Image** |
| Running VM | **Container** |

- An **image** is a closed, read-only stack of layers. It is the template.
- A **container** is what you get when you start an image: the image layers plus a writable layer on top.

The image stays untouched. Every container started from it gets its own writable layer, and that layer disappears when the container is removed unless you commit it.

### 6.1 How do the operations line up?

| Action | VM | Container |
| --- | --- | --- |
| Turn a configured machine into a template | Export | Build (`docker build`) |
| Create a running instance from the template | Import / clone | Run / create (`docker run`) |
| Take the instance's changes back into an artefact | Snapshot | Commit |

The instructor uses these pairs to show that nothing conceptually new is happening: containers are the VM lifecycle with the OS removed from the artefact.

---

## 7. How Does Linux Isolate Containers?

If containers share one kernel, the obvious question is: why does one container not see another's processes, files, or network?

**Namespaces.** Linux can give a process group its own view of a resource, so that inside the namespace it looks like the only thing on the machine.

| Namespace | What it isolates |
| --- | --- |
| PID | Process IDs; the container's first process appears as PID 1 |
| Mount | Filesystem view |
| Network | Interfaces, addresses, routing |
| UTS | Hostname and domain |
| IPC | Shared memory and message queues |
| User | UID/GID mapping |

The instructor describes a process tree: one process starts others, and the whole tree is placed in namespaces so that it sees only itself and its children, and nothing outside can see in.

---

## 8. How Does Linux Limit Container Resources?

Isolation answers "what can it see". **cgroups** (control groups) answer "how much can it use".

A cgroup tracks a process and all of its descendants, and can enforce:

- CPU time and shares
- Memory limits
- Block I/O
- Process counts

The instructor's example: a process and its children get 1 GB of memory and 3 cores, and cannot exceed them. You can watch the same numbers in a normal desktop task manager - that is the same accounting, without the container vocabulary.

**cgroups plus namespaces is the mechanism behind containers.** Everything else - images, layers, CLI, registries - is packaging and tooling around those two kernel features.

> ⚠️ Verify: This is the classic definition and it is accurate for Linux containers. It is not a full description of every runtime: seccomp, capabilities, and LSMs (AppArmor/SELinux) also do real work in production isolation.

---

## 9. How Does a Container Start and Stop?

A container has one entry process, and its lifecycle is that process's lifecycle.

1. The runtime starts one process, which becomes PID 1 inside the container's namespace.
2. PID 1 may start children - a shell, a Python interpreter, `pip install`, whatever the image declares.
3. Linux treats the whole tree as one unit for accounting and signals.
4. Signals can be sent to PID 1, which is expected to forward them and shut down cleanly.
5. When PID 1 exits, the container is finished, and everything in it is torn down.

Consequences worth knowing early:

- A container that runs a shell as PID 1 will not forward `SIGTERM` to its children unless you use `exec` or an init shim.
- A container whose PID 1 exits immediately will restart-loop if a restart policy is set.

> ⚠️ Verify: Signal forwarding detail depends on the entry process and the runtime's init option (`--init`). The transcript describes the general model, not the edge cases.

---

## 10. So Why Does This Remove the OS Tax?

Because the expensive half is gone from the artefact:

| Cost | VM | Container |
| --- | --- | --- |
| Kernel per instance | Yes | No, shared |
| Full userland per instance | Yes | Only its dependencies |
| OS license per instance | Yes | No |
| Patching per instance | Yes | Host patches once |
| Size on disk | GB | MB |
| Start time | Boot time | Process start |

You no longer install an OS per application, patch it per application, or license it per application. The host kernel is maintained once, for all containers on it.

What you take on instead: containers share a kernel, so a kernel vulnerability is a shared risk, and a container is not a security boundary in the way a hypervisor is.

---

## Related

- **[Containers: Introduction](01-containers-introduction.md)** - the OS tax this chapter removes
- **[Docker track index](README.md)** - all sessions in order

## 📌 Summary

- A VM duplicates an entire OS per guest; a container keeps only the application and its dependencies.
- The kernel is shared with the host; the userland is the part that gets packaged.
- Distros differ in userland, not in the kernel underneath - which is what makes a portable artefact possible.
- The kernel family decides compatibility: Linux containers need a Linux kernel, Windows containers need Windows.
- Images are read-only layer stacks and map to VM templates; containers are images plus a writable layer.
- Namespaces isolate what a process can see; cgroups limit what it can consume.
- A container lives and dies with its entry process, which is PID 1 inside the namespace.
- Sharing the kernel removes the per-instance OS cost, and also removes the hypervisor-grade isolation boundary.
