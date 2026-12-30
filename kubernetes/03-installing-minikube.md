---
title: Installing Minikube
aliases:
  - Minikube
  - Local Kubernetes cluster
  - Kubernetes dashboard
track: kubernetes
session: "08:56:10 - 09:07:56"
source: Docker and Kubernetes course (Arabic)
tags:
  - kubernetes
  - minikube
  - installation
  - dashboard
---

# Installing Minikube

[Kubernetes track](README.md) · **Previous:** [High Level Architecture](02-kubernetes-high-level.md) · **Next:** [Logical Architecture](04-logical-components.md)

## 1. What Does Minikube Install?

A complete Kubernetes cluster on one machine, with the control plane and the worker running together.

That is the whole idea. Minikube is not a different Kubernetes and it is not a simulator: it starts a real API server, a real scheduler, a real `etcd`, and a real kubelet, then gives you a `kubectl` context that points at them. The difference from a production cluster is scale, not behaviour.

| What you get | What you do not get |
| --- | --- |
| A working control plane | A second control plane for failover |
| A working kubelet and runtime | A second machine to schedule onto |
| The same Kubernetes API | Cloud load balancers and cloud storage |
| `kubectl` and a dashboard | Production capacity and isolation |

The course uses Minikube because the sample deployment needs a cluster, not a data centre. Every object you create in the next sessions is a normal Kubernetes object, and the manifests would apply unchanged to a managed cluster.

**Minikube is for learning and development.** Its own documentation says so, and it is the right frame for this track.

---

## 2. What Do I Need Before Starting?

A machine with enough resources and a driver that can create the cluster's home.

| Requirement | Minimum | Why |
| --- | --- | --- |
| CPU | 2 cores | The control plane and your workloads share them |
| Memory | 2 GB free | The cluster itself needs room before your app runs |
| Disk | 20 GB free | Images, the VM or container, and cluster state |
| Network | Internet access | Images and binaries are downloaded |
| Driver | Docker, VirtualBox, KVM, Hyper-V, or similar | The layer that hosts the cluster |

The instructor uses **VirtualBox** and gives the cluster 4 CPUs and 8 GB of memory. Those are comfort settings, not requirements. More CPU and memory make the cluster faster; they also make it consume more of the host.

The driver is the only part that differs by platform:

| Platform | Common driver |
| --- | --- |
| Linux | Docker or KVM2 |
| macOS | Docker, VirtualBox, or VFkit |
| Windows | Docker or Hyper-V |

**As taught:** The install runs in a VirtualBox VM, and the instructor checks VirtualBox Manager to confirm the VM was created.

**Current:** Docker is the preferred driver on Linux and needs no hypervisor there; VirtualBox still works and is still supported. The cluster behaves the same either way. What changes is where it lives: a container on the host, or a VM managed by VirtualBox.

If the host is itself a VM, the hypervisor needs nested virtualization enabled, which is the configuration the instructor mentions before starting. Without it, VirtualBox cannot create the inner machine.

> ⚠️ Verify: Minikube's minimum versions, supported drivers, and default runtime change between releases and differ by platform. The list above is a current baseline; check the drivers page and `minikube start --help` on the machine you are using.

---

## 3. How Do I Install Minikube?

Download one binary and put it on the `PATH`.

```bash
curl -LO https://github.com/kubernetes/minikube/releases/latest/download/minikube-linux-amd64
sudo install minikube-linux-amd64 /usr/local/bin/minikube
rm minikube-linux-amd64
minikube version
```

The filename changes with the platform and architecture: `minikube-linux-arm64`, `minikube-darwin-arm64`, and `minikube-windows-amd64.exe` are the same idea. On Linux there are also `.deb` and `.rpm` packages, and Homebrew, Chocolatey, and `winget` cover the other platforms.

The instructor describes the same step as putting the binary in the user's local bin. The exact directory does not matter as long as it is on the `PATH`; `/usr/local/bin` is the conventional choice for a single binary installed system-wide.

Verify before continuing. `minikube version` should print a client version and a commit hash, and nothing else should be required at this point.

---

## 4. How Do I Install kubectl?

`kubectl` is the client, and it is a separate binary from Minikube.

```bash
curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl"
curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl.sha256"
echo "$(cat kubectl.sha256)  kubectl" | sha256sum --check
sudo install -o root -g root -m 0755 kubectl /usr/local/bin/kubectl
kubectl version --client
```

The checksum step is worth keeping. A client binary that talks to a cluster is a privileged tool, and the download is the one place where a corrupted or substituted file would go unnoticed.

There are shortcuts:

| Method | Command | Trade-off |
| --- | --- | --- |
| Binary download | The block above | Any version, manual updates |
| Snap | `sudo snap install kubectl --classic` | Easy updates, snap confinement |
| Package manager | `apt`, `dnf`, `brew`, `choco` | Fits the rest of the system |
| Through Minikube | `minikube kubectl -- get nodes` | No separate install, longer command |

The instructor installs `kubectl` separately even though Minikube can supply it. That is the practical choice: a standalone `kubectl` is what you will use against every other cluster, and the habit transfers.

Keep the client within one minor version of the cluster. A much newer `kubectl` against an old API server produces confusing errors long before it produces a useful warning.

---

## 5. Which Driver Should I Choose?

The one your machine can actually run. On Linux that is usually Docker; on macOS and Windows it is usually Docker Desktop or a VM driver.

```bash
minikube start --driver=docker --cpus=4 --memory=8g
```

That command creates a profile named `minikube`, starts the cluster inside a Docker container, and writes a `kubectl` context. With VirtualBox the same command uses a different home:

```bash
minikube start --driver=virtualbox --cpus=4 --memory=8g
```

| Driver | Cluster lives in | Needs |
| --- | --- | --- |
| `docker` | A container | Docker, and the user in the `docker` group |
| `virtualbox` | A VM | VirtualBox and hardware virtualization |
| `kvm2` | A VM | KVM and libvirt |
| `hyperv` | A VM | Hyper-V, Windows |
| `podman` | A container | Podman and a compatible setup |

**As taught:** The instructor passes `--vm-driver virtualbox` and selects VirtualBox explicitly.

**Current:** The flag is now `--driver`; `--vm-driver` was the older spelling and should not be copied into new commands. The values are the same (`docker`, `virtualbox`, `kvm2`, `hyperv`), and `--cpus` and `--memory` are unchanged.

If no driver is passed, Minikube auto-detects one and prints its choice. That is convenient, but an explicit `--driver` makes the command reproducible and turns a surprise into a decision.

The profile name is how Minikube keeps clusters apart. `--profile` or `-p` creates another cluster without touching the first, and `minikube profile list` shows what exists.

---

## 6. What Does `minikube start` Create?

Four things: a machine, a cluster, a context, and a cache.

| Artifact | Where it lives | What it is for |
| --- | --- | --- |
| Profile | `~/.minikube/profiles/minikube/` | Certificates, configuration, cached images |
| Machine | A Docker container or VM named `minikube` | The node that runs the cluster |
| kubeconfig entry | `~/.kube/config` | The `minikube` context and its credentials |
| Cluster | Inside the machine | Control plane pods plus a kubelet |

The machine is the part the instructor opens in VirtualBox. Inside it, Minikube runs the node: a container runtime, the kubelet, and the control plane components as pods. On the Docker driver the machine is a container, so the cluster is effectively containers inside a container.

The kubeconfig entry is what makes `kubectl` work:

```bash
kubectl config current-context
kubectl config get-contexts
```

The first command should print `minikube`. If it prints something else, `kubectl` is talking to a different cluster, and every later command in the course will appear to do nothing.

The profile directory is also the local cache. Recreating a cluster is much faster when the images are already there, which is why `minikube delete` and `minikube start` are not as expensive as the first install.

---

## 7. How Do I Know the Cluster Is Healthy?

Three commands, in increasing order of detail.

```bash
minikube status
```

```text
minikube
type: Control Plane
host: Running
kubelet: Running
apiserver: Running
kubeconfig: Configured
```

Each line is a different promise. `host: Running` means the machine exists. `kubelet: Running` means the node agent is alive. `apiserver: Running` means the front door answers. `kubeconfig: Configured` means your client knows where to knock.

```bash
kubectl cluster-info
```

```text
Kubernetes control plane is running at https://192.168.49.2:8443
CoreDNS is running at https://192.168.49.2:8443/api/v1/namespaces/kube-system/services/kube-dns:dns/proxy
```

The address is the cluster's API endpoint. On the Docker driver it is usually a bridge address; on VirtualBox it is the VM's address. It is reachable from the host because Minikube configures the route.

```bash
kubectl get nodes
```

```text
NAME       STATUS   ROLES           AGE   VERSION
minikube   Ready    control-plane   5m    v1.25.1
```

One node, `Ready`, both roles. That is the single-machine compromise: the control plane and the worker are the same node. Older clusters print `master` in the `ROLES` column; the role was renamed, and the job is unchanged.

```bash
kubectl get nodes -o wide
```

The wide view adds the internal IP, the OS image, the kernel, and the container runtime. The runtime column is the quickest way to see what the node actually uses, whether that is `docker://`, `containerd://`, or something else.

```bash
kubectl get pods -n kube-system
```

This lists the cluster's own components. On a fresh Minikube node you should see the API server, `etcd`, the controller manager, the scheduler, CoreDNS, `kube-proxy`, and a storage provisioner, each with a `Running` status after a short wait. The names carry a `minikube` suffix because the node is named `minikube`.

> ⚠️ Verify: The exact pod count and suffixes vary by Minikube and Kubernetes version. The stable check is that the control plane pods are `Running`, not that there are exactly nine.

---

## 8. What Is the Kubernetes Dashboard?

A web UI that reads the same API as `kubectl`. It is an addon, not a core component, and Minikube ships it disabled.

```bash
minikube dashboard
```

The command enables the `dashboard` addon, waits for it to start, then opens a local proxy in the browser. The proxy is the important part: the dashboard is not exposed on the network, and the URL is reachable only from the machine that started it.

```bash
minikube dashboard --url
```

Use `--url` when a browser cannot be opened, for example on a remote server or as root. It prints the proxy address and leaves the process running.

| Command | Effect |
| --- | --- |
| `minikube dashboard` | Enable the addon, open the proxy, launch a browser |
| `minikube dashboard --url` | Enable the addon and print the URL only |
| `minikube addons list` | Show the addon catalog and its state |
| `minikube addons enable dashboard` | Enable without opening it |
| `minikube addons disable dashboard` | Turn it off |

`Ctrl+C` stops the proxy, not the dashboard. The addon stays enabled, and the next `minikube dashboard` reuses it.

The dashboard is a convenience, not the recommended way to operate a cluster. It shows what one user can see, it hides the exact API calls, and its YAML editor is easier to misuse than a file under version control. The course uses it to make the cluster's objects visible, then returns to `kubectl` and YAML.

**Never expose the dashboard publicly without authentication and TLS.** A dashboard with cluster-admin rights is a shell on the cluster.

---

## 9. What Does the Dashboard Show?

Four kinds of object, organized by namespace.

| Area | What it lists |
| --- | --- |
| Workloads | Deployments, pods, ReplicaSets, StatefulSets, DaemonSets, Jobs, CronJobs |
| Services | Services, Ingresses, endpoints |
| Config and storage | ConfigMaps, Secrets, persistent volumes and claims |
| Cluster | Nodes, namespaces, roles, storage classes |

The namespace selector at the top is the first control to notice. It starts on `default`, which is where your own objects will go. On a fresh cluster that namespace is empty, so the workload pages are empty too.

![Kubernetes Dashboard Workloads page for the default namespace showing 'There is nothing to display here' at 09:03:44](../notes/images/k8s-03-dashboard-empty.png)

*Video frame at 09:03:44: the Workloads page on the `default` namespace of a fresh Minikube cluster.*

Switch to `kube-system` and the cluster's own objects appear: the control plane pods, CoreDNS, `kube-proxy`, and the storage provisioner. Click the node and it reports CPU and memory capacity, the pods scheduled on it, and its age.

The dashboard also has an **Events** view. It is the same event stream `kubectl describe` reads, and it is often the fastest place to see why a pod is not starting.

**The dashboard shows objects; it does not create them.** A blank page is accurate information about an empty namespace, not a broken installation.

---

## 10. Why Is the Default Namespace Empty?

Because nothing has been deployed yet, and the cluster's own components live in a different namespace.

A namespace is a scope for names. `default` is where `kubectl` puts objects when no namespace is given; `kube-system` is where the control plane and the addons live. The two do not overlap, so the dashboard can show a healthy cluster and an empty application view at the same time.

| Namespace | Contents on a fresh Minikube |
| --- | --- |
| `default` | Nothing |
| `kube-system` | Control plane pods, CoreDNS, `kube-proxy`, storage provisioner |
| `kube-public` | Public cluster information |
| `kube-node-lease` | Node heartbeat leases |

The instructor points out the absence of Deployments, Jobs, and pods, then explains that this is the point where Kubernetes looks hard: the object model is large and most of it is not visible until something creates it.

The next session adds an application to `default`, and the same dashboard fills up. Nothing about the cluster changes; the objects now exist.

---

## 11. How Do I Stop, Restart, or Delete the Cluster?

Treat the cluster as a local service, not as a permanent installation.

| Command | What it does | Keeps state? |
| --- | --- | --- |
| `minikube stop` | Halts the machine and the cluster | Yes |
| `minikube start` | Starts the existing cluster again | Yes |
| `minikube pause` | Freezes the cluster without stopping the machine | Yes |
| `minikube unpause` | Resumes a paused cluster | Yes |
| `minikube delete` | Deletes the current profile and its machine | No |
| `minikube delete --all` | Deletes every Minikube profile | No |

`stop` is the normal end of a work session: it releases CPU and memory while keeping images, certificates, and objects. `delete` is the reset button, and it is the right response to a corrupted cluster during a course.

A stopped cluster still occupies disk. A deleted cluster frees it. Neither command touches the Docker images or the source code on the host.

---

## 12. When Is Minikube Not Enough?

When the question is about more than one machine.

Minikube gives you one node, so it cannot show real scheduling across nodes, control-plane failover, or a load balancer that survives a node loss. Its value is the API and the feedback loop, both of which are identical to a larger cluster.

| Need | Better tool |
| --- | --- |
| Several nodes on one machine | `kind` or `k3d` |
| A realistic multi-node cluster | `kubeadm` on VMs or bare metal |
| A managed control plane | GKE, EKS, or AKS |
| A single-node development cluster | Minikube |

The course stops at "a basic deployment" on Minikube. Before that deployment, the instructor turns back to architecture: high availability, scalability, and disaster recovery. Those are the three promises the next session explains, and they are easier to understand after seeing what a single node can and cannot do.

---

## Related

- **[High Level Architecture](02-kubernetes-high-level.md)** - the components this install puts on one machine
- **[Installing Docker](../docker/04-installing-docker.md)** - the Docker driver prerequisite, including the `docker` group
- **[Docker Swarm](../swarm/01-docker-swarm.md)** - the cluster and manager/worker vocabulary this track reuses
- **[Kubernetes track](README.md)** - the sessions that follow the install

## 📌 Summary

- Minikube runs a real Kubernetes cluster on one machine; it is scaled down, not simulated.
- The practical minimum is 2 CPUs, 2 GB of free memory, 20 GB of disk, and a working driver.
- Install the Minikube binary, put it on the `PATH`, and verify with `minikube version`.
- Install `kubectl` separately; keep it within one minor version of the cluster.
- The `--driver` flag replaces the older `--vm-driver`; Docker is the preferred Linux driver and VirtualBox still works.
- `minikube start` creates a profile, a machine, a kubeconfig context, and an image cache.
- `minikube status` checks the host, kubelet, API server, and kubeconfig; `kubectl cluster-info` checks the API endpoint.
- A fresh node reports `Ready` with the `control-plane` role, and `-o wide` shows its IP and runtime.
- The dashboard is an addon: `minikube dashboard` enables it, proxies it locally, and opens a browser.
- The `default` namespace is empty on a fresh cluster; `kube-system` holds the control plane and addons.
- `minikube stop` preserves the cluster; `minikube delete` removes it.
- One node cannot demonstrate failover or cross-node scheduling; that is the subject of the next session.
