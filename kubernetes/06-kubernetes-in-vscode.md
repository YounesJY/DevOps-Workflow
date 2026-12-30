---
title: Kubernetes in VSCode
aliases:
  - Kubernetes extension
  - VSCode Kubernetes
  - Cluster explorer
track: kubernetes
session: "10:00:22 - 10:05:52"
source: Docker and Kubernetes course (Arabic)
tags:
  - kubernetes
  - vscode
  - tooling
  - minikube
---

# Kubernetes in VSCode

[Kubernetes track](README.md) · **Previous:** [Sample Deployment](05-sample-deployment.md) · **Next:** [Jupyter in Containers](07-jupyter-in-containers.md)

## 1. What Is the VSCode Kubernetes Extension?

It is a client for the Kubernetes API inside the editor: the same clusters, namespaces, and workloads you see with `kubectl`, shown as a tree.

The instructor calls it "Visual Studio Kubernetes" and treats it as a small convenience rather than a second control plane. That framing is right. The extension does not install Kubernetes, does not replace `kubectl`, and does not add objects that the API does not already have. It reads the same kubeconfig and sends the same requests.

**As taught:** The instructor calls it "Visual Studio Kubernetes" and says he cannot do much with it beyond reading configuration.

**Current:** The extension is `ms-kubernetes-tools.vscode-kubernetes-tools` for Visual Studio Code, not Visual Studio. Current versions add logs, exec, port forwarding, manifest apply, and diff actions on top of the tree view, so it is more than a reader; the video shows only its first, simplest surface.

| | `kubectl` | VSCode extension |
| --- | --- | --- |
| Connection | Active kubeconfig | Same active kubeconfig |
| View | One command per resource type | Cluster, namespace, workload, and node tree |
| Action | Type the command | Context menu on the selected object |
| Automation | Scriptable | Click-driven, with some commands |
| Best use | Repeatable work and CI | Browsing while learning or reviewing |

---

## 2. How Does It Connect to the Cluster?

It uses the kubeconfig that `kubectl` already uses. If `kubectl get nodes` works in a terminal, the extension has everything it needs to list the cluster.

| Requirement | Why |
| --- | --- |
| The Kubernetes extension | The UI |
| `kubectl` on `PATH` | The extension invokes it for several actions |
| A valid kubeconfig | The cluster address and credentials |
| A running cluster | Minikube must be started |

The extension follows the active context in the kubeconfig. If you have more than one cluster, switch the context with `kubectl config use-context` before opening the view, or set `vs-kubernetes.kubeconfig` to a specific file. The status bar shows the current context so the wrong cluster is easier to notice.

> ⚠️ Verify: The extension's view names, icons, and available actions change between releases. The sidebar layout in the video is from 2022; check the installed version before following the clicks exactly.

---

## 3. What Does the Sidebar Show?

With Minikube running, the tree has one cluster, `minikube`. Under it are the namespaces, and under a namespace are the workloads and the pods.

```text
minikube
├── default
│   ├── Pods
│   │   └── kubernetes-bootcamp-<hash>-<suffix>
│   ├── Deployments
│   │   └── kubernetes-bootcamp
│   └── Services
│       └── kubernetes-bootcamp
├── kube-system
│   └── ...control-plane pods...
└── Nodes
    └── minikube
```

The instructor opens the `minikube` cluster, finds the namespaces, then the single `minikube` node, and the pods inside the namespace. This is the same object set from sessions 04 and 05, grouped by the API's own hierarchy instead of by command.

The tree is a view, not a copy. If a pod is replaced by a rollout, the tree updates because it watches the API; the object identity changes, and the old pod disappears.

![VSCode with the Kubernetes sidebar showing the minikube cluster, k8s.yaml with nodePort 31111, and terminal output for the Service and Deployment at 10:01:42](../notes/images/k8s-06-vscode-kubernetes.png)

*Video frame at 10:01:42: the Kubernetes sidebar beside `k8s.yaml` and the terminal - the NodePort Service on port 31111 and the Deployment at 5/5.*

---

## 4. What Can You Do From the Extension?

The current extension exposes the common read and debug operations from the context menu:

| Action | What it replaces |
| --- | --- |
| Describe | `kubectl describe` |
| Logs and follow logs | `kubectl logs -f` |
| Exec or open a shell | `kubectl exec -it` |
| Port forward | `kubectl port-forward` |
| Apply or delete a manifest | `kubectl apply` / `kubectl delete` |
| Diff against Git | `kubectl diff` plus a manual review |

The video demonstrates the browsing part and the configuration-file angle: the instructor says the extension is useful because it puts the configuration files in front of you instead of making you ask someone or leave the editor. That is the real workflow gain for a developer who is already editing YAML.

The extension is not a dashboard replacement. It has no cluster-wide capacity charts, no visual workload editor, and no equivalent of the Minikube dashboard's resource forms. For those, use `kubectl`, the dashboard, or a dedicated observability tool.

---

## 5. What Are the Limits?

The extension is a convenience layer, and the instructor is explicit that it cannot do much of the operational work.

| Task | Better tool |
| --- | --- |
| Create a cluster | `minikube start`, `kubeadm`, a cloud provider |
| Apply a whole directory | `kubectl apply -f ./manifests` |
| Watch a rollout | `kubectl rollout status` |
| Inspect events across namespaces | `kubectl get events -A` |
| Capacity and usage | `kubectl top`, metrics server, a monitoring stack |
| Production change review | Git, CI, and a diff, not a context menu |

The interface also hides the command it runs. That is fine while learning, but it makes the extension a poor place to build reproducible operations. The file and the command remain the source of truth; the sidebar is a view over them.

---

## 6. What Does the Instructor Say to Take Away?

The session closes the Kubernetes basics section with advice, not new objects.

The list he says you need is the one from the track: pods, ReplicaSets, Deployments, Services, Ingress, updates, and persistent volumes. With a few more details, he argues, that is enough to work as a DevOps engineer or a data analyst. He is not claiming it is the whole of Kubernetes; he is drawing the line between the core model and the specialisations that follow.

His stronger claim is about containers. In his experience, container fundamentals are the durable part of the work: most DevOps roles touch containers, even if the orchestrator is not Docker, and if a company runs an orchestrator at scale it is usually Kubernetes. The 80% figure is his estimate, not a syllabus.

That advice explains the rest of the course. The next sessions take the same container-first approach to other components: a database, a data tool, a notebook. Instead of installing each one on the host, the course runs it as a container image, with its packages and versions inside the image.

The next session is Jupyter: the official Jupyter images, the notebook stack, and how to run one on Kubernetes. The course map starts it at 10:05:52, which is where the instructor turns to it at the end of this recording.

---

## Related

- **[Docker in VSCode](../docker/08-docker-in-vscode.md)** - the same tooling pattern for the Docker extension
- **[Sample Deployment](05-sample-deployment.md)** - the objects this sidebar shows
- **[Logical Architecture](04-logical-components.md)** - the vocabulary behind the tree
- **[Kubernetes track](README.md)** - the Jupyter session that follows

## 📌 Summary

- The VSCode Kubernetes extension is a client over the same API and kubeconfig as `kubectl`.
- It needs `kubectl` on `PATH`, a valid kubeconfig, and a running cluster.
- The tree shows clusters, namespaces, workloads, pods, and nodes; it updates by watching the API.
- Current versions add logs, exec, port forwarding, apply, and diff, beyond the simple viewer shown in the video.
- The extension is for browsing and editing convenience, not for cluster creation, rollout control, or production change review.
- The instructor's takeaway is the core object list plus container fundamentals; the 80% figure is his estimate.
- The next session moves from Kubernetes tooling to running Jupyter as a container.
