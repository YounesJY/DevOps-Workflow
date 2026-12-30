---
title: Logical Architecture
aliases:
  - Kubernetes objects
  - Pods
  - Deployments
  - Services
  - ConfigMaps
track: kubernetes
session: "09:07:05 - 09:23:26"
source: Docker and Kubernetes course (Arabic)
tags:
  - kubernetes
  - pods
  - deployments
  - services
  - ingress
  - configmaps
---

# Logical Architecture

[Kubernetes track](README.md) · **Previous:** [Installing Minikube](03-installing-minikube.md) · **Next:** [Sample Deployment](05-sample-deployment.md)

## 1. What Are the Three Promises?

Everything in this session exists to deliver one of three outcomes: high availability, scalability, and disaster recovery.

The instructor opens with the list and then spends the rest of the chapter building the objects that make it true. The order matters: the promises are the reason the objects exist, not a slogan attached afterwards.

| Promise | The question it answers | Kubernetes mechanism |
| --- | --- | --- |
| High availability | Will the application stay up when something fails? | Replicas, multiple nodes, health probes, control-plane quorum |
| Scalability | Can it handle more traffic without a redesign? | More pod replicas, more nodes, horizontal autoscaling |
| Disaster recovery | Can it come back after a catastrophic loss? | Backups, `etcd` snapshots, multi-zone or multi-region copies, tested restores |

The instructor names the three goals directly: high availability, scalability, and disaster recovery, and the abstractions are built to serve them.

That framing is the chapter's spine. A pod is not an object for its own sake; it is the thing that can be replicated. A Service is not decoration; it is what keeps the address stable while pods are replaced. A ConfigMap is not a convenience; it is what lets the same image run in two environments.

---

## 2. Why Is the Container Not the Unit?

Because a container is disposable, and its address disappears with it.

Start with one container running one application. It has an IP, it is isolated, and it works until it does not. When it dies, the replacement is a different container with a different IP. Anyone who was talking to the old address is now talking to nothing.

| Event | What the client sees |
| --- | --- |
| Container is replaced | A new IP, and the old connection is gone |
| Container moves to another node | A new IP on a different network |
| A rolling update replaces the container | A new IP again, even though the app is the same |

That is the availability problem in miniature. Restarting a container does not preserve identity, so the platform needs a unit that can be replaced without the client caring. Kubernetes calls that unit the **pod**.

The instructor's point is that the shift from containers to pods is the first mental shift from Docker Swarm to Kubernetes. The container is still there, but it is no longer the thing the platform schedules, replicates, or addresses.

---

## 3. What Is a Pod?

A pod is a wrapper around one or more containers that share a network namespace and a lifecycle.

It is the smallest deployable unit in Kubernetes. The containers inside a pod share the pod's IP and can reach each other over `localhost`; they can also share volumes. Most pods hold one container. A pod holds several only when the containers are tightly coupled and must be scheduled together, such as an application container and a log sidecar.

| Property | Consequence |
| --- | --- |
| One pod IP | All containers in the pod share the address |
| Shared network namespace | Containers talk over `localhost` |
| Shared lifecycle | The pod is scheduled, started, and removed as a unit |
| Ephemeral | A pod is replaced, not repaired in place |
| Atomic scheduling | All containers land on the same node |

The instructor describes the pod as a box that contains one or more containers. That is the right picture, with one correction: the containers share the pod's network namespace, so the pod has one address and the containers do not get separate pod-network addresses. The pod is the addressable thing, and the container is an implementation detail inside it.

```text
Pod
├── network namespace (one IP)
├── container A
├── container B (optional)
└── shared volumes (optional)
```

The practical rule: when you talk about an IP in Kubernetes, you are talking about a pod IP. When you talk about a workload, you are usually talking about the controller above the pod, not the pod itself.

---

## 4. What Are a Deployment and a ReplicaSet?

A Deployment declares a pod template and a desired number of copies, and it manages the ReplicaSets that keep those copies running.

The Deployment is the object you write. The ReplicaSet is the object that actually maintains the count. The pods are the result.

| Object | Role | Do you write it directly? |
| --- | --- | --- |
| Deployment | Declares the template, replicas, and update strategy | Yes, normally |
| ReplicaSet | Maintains the requested number of matching pods | Rarely; the Deployment creates it |
| Pod | Runs the containers | Rarely; the ReplicaSet creates it |

![Xournal sketch of high availability, scalability, and disaster recovery beside a Deployment box containing pods at 09:16:00](../notes/images/k8s-04-three-promises-deployment.png)

*Video frame at 09:16:00: HA, scalability, and DR beside the Deployment box holding pods and the replica-set update note.*

**As taught:** A Deployment is a group of pods, and you set the replica count on the Deployment.

**Current:** A Deployment creates and owns a ReplicaSet, and the ReplicaSet creates the pods. You still set the replica count on the Deployment, but the ReplicaSet is the object that watches the count. This matters when you debug: `kubectl get deploy` shows the desired state, `kubectl get rs` shows the current and previous ReplicaSets, and `kubectl get pods` shows the instances.

The Deployment also carries the update policy. In Docker Swarm the same ideas lived on the service: replica count and update parallelism. In Kubernetes they move to the Deployment.

| Swarm service setting | Kubernetes Deployment setting |
| --- | --- |
| `deploy.replicas` | `spec.replicas` |
| `update_config.parallelism` | `spec.strategy.rollingUpdate.maxSurge` and `maxUnavailable` |
| `rollback_config` | Revision history and `kubectl rollout undo` |
| Image update | Pod template change |

A rolling update replaces pods gradually instead of stopping the application. The Deployment creates a new ReplicaSet for the new template, scales it up, and scales the old one down. If the new pods fail their readiness checks, the rollout stops instead of taking the whole application down.

```bash
kubectl create deployment hello --image=nginx --replicas=3
kubectl rollout status deployment/hello
kubectl rollout undo deployment/hello
```

The first command is the imperative shortcut. The third shows why the Deployment is the unit: it can roll the application back to a previous revision without you rebuilding pods by hand.

---

## 5. Why Do I Need a Service?

Because pod IPs change, and clients need one address that does not.

A Service is a stable virtual IP and DNS name in front of a set of pods. It selects the pods by label, tracks them as endpoints, and load-balances connections across them. When a pod is replaced, the Service's address stays the same and the endpoint list changes underneath.

| Service type | Reachable from | Typical use |
| --- | --- | --- |
| `ClusterIP` | Inside the cluster | Internal service-to-service traffic |
| `NodePort` | Outside, through a port on every node | Development and simple exposure |
| `LoadBalancer` | Outside, through a cloud load balancer | Production exposure on a managed cluster |
| `ExternalName` | Inside, as a DNS alias | Pointing at an external hostname |

The instructor simplifies the Service to a load balancer, and that is the right first approximation. The part the simplification hides is the stable address:

**As taught:** A Service is nothing but a load balancer, no more and no less.

**Current:** A Service is a stable virtual IP plus a DNS name plus a label selector, and `kube-proxy` implements the layer-4 load balancing across the selected pods. It is not an HTTP proxy and it does not inspect requests. That is why HTTP routing needs an Ingress above it.

The DNS name follows a fixed pattern:

```text
<service>.<namespace>.svc.cluster.local
```

Inside the cluster, `hello` in the `default` namespace is reachable as `hello`, as `hello.default`, and as the full name above. That is what lets application configuration name a service instead of an IP.

| What changes | What stays |
| --- | --- |
| Pod IPs | The Service's virtual IP |
| Pod names | The Service's DNS name |
| The number of pods | The Service's selector |

A Service without a matching selector has no endpoints, which is the usual reason a Service "does not work" while the pods are healthy.

---

## 6. What Is Ingress?

Ingress is HTTP and HTTPS routing from outside the cluster to Services inside it, driven by host and path rules.

It is not a network type and it is not a replacement for a Service. It is a set of rules that an **Ingress controller** reads and enforces. Without a controller, an Ingress object exists and does nothing.

| Rule | Backend |
| --- | --- |
| `app.example.com/` | `frontend:80` |
| `app.example.com/api` | `api:8080` |
| `admin.example.com` | `admin:80` |

The controller is usually a reverse proxy running in the cluster, such as NGINX, Traefik, or a cloud provider's implementation. It watches Ingress objects and programs itself to match them. The Service still does the pod selection and load balancing; the Ingress decides which Service gets the request based on the URL.

The instructor places Ingress above the Service because a `NodePort` URL is ugly: a node IP and a high port are not something you want to give a user. A hostname with paths is. That is the user-facing layer.

```text
client
  │  https://app.example.com/api
  ▼
Ingress controller  ──rule──▶  Service (api)  ──selector──▶  pods
```

> ⚠️ Verify: Ingress needs a controller, and the controller landscape changes. The ingress-nginx project announced its retirement in 2025 and ended maintenance in 2026; check what your distribution ships, and consider the Gateway API for new HTTP routing designs.

---

## 7. What Is a ConfigMap?

A ConfigMap is a namespaced key-value store for non-secret configuration, consumed by pods as environment variables, command-line arguments, or mounted files.

It separates configuration from the image. The same image can point at `postgres` in one environment and `mysql` in another without being rebuilt, because the difference lives in a ConfigMap.

| Key | Value |
| --- | --- |
| `DB_HOST` | `postgres.default.svc.cluster.local` |
| `DB_PORT` | `5432` |
| `LOG_LEVEL` | `info` |

The instructor's example changes the database host once, in the ConfigMap, instead of editing every pod or the Deployment. That is the correct instinct: configuration should have one source of truth.

There is one behaviour worth knowing before relying on it:

**As taught:** Change the database name in the ConfigMap, and the pods follow without editing the Deployment or the pods.

**Current:** The ConfigMap changes the source of truth, but a running pod does not automatically re-read environment variables. Mounted ConfigMap volumes are refreshed by the kubelet over time; environment variables require the pod to be restarted. In practice you change the ConfigMap and then run `kubectl rollout restart deployment/<name>` so the new pods pick it up.

A ConfigMap is not a Secret. Secrets are a separate object with different handling, and neither one encrypts data by default; encryption at rest is a cluster setting.

---

## 8. Why Does the Abstraction Stack Feel Complicated?

Because each layer hides a different kind of failure, and the layers stack.

The instructor is explicit that this is where Kubernetes starts to feel heavy. The complexity is not accidental: it is the price of keeping the application available while the pieces underneath it move.

| Layer | What it hides |
| --- | --- |
| Container | The process and its dependencies |
| Pod | Container restarts and co-scheduling |
| ReplicaSet | Pod failures and replacements |
| Deployment | ReplicaSet revisions and rollouts |
| Service | Pod IP and name churn |
| Ingress | Service ports and host routing |
| ConfigMap | Environment-specific configuration |

Read the table from the bottom up and it is a chain of promises: the client talks to a name, the name points at a Service, the Service points at pods, the pods point at containers, and every layer can be replaced without the layer above knowing.

**You do not need every layer for every application.** A background worker may need a Deployment and a ConfigMap and nothing else. A public web application usually needs a Service, and often an Ingress. The complexity is optional per workload, which is why the object model is modular rather than one monolithic "app" object.

---

## 9. How Do These Objects Fit Together?

Follow a request and follow an object.

**The request:** a client resolves the hostname, reaches the Ingress controller, the controller matches the path and forwards to a Service, and the Service forwards to one of the selected pods.

**The objects:** a Deployment owns a ReplicaSet, the ReplicaSet owns pods, the Service selects pods by label, and the ConfigMap feeds the pods.

```text
Ingress (host and path rules)
   │
   ▼
Service (stable IP and DNS name, label selector)
   │
   ▼
Pods (one IP each, one or more containers)
   ▲
   │ owns
ReplicaSet
   ▲
   │ owns
Deployment

ConfigMap ──env vars or mounted files──▶ Pods
```

Two consequences follow from the diagram.

First, labels are the glue. The Service does not know pod names; it knows a label selector, and the ReplicaSet puts that label on every pod it creates. A typo in the selector silently produces a Service with no endpoints.

Second, the chain is declarative. You submit the objects, and controllers reconcile them. You do not start a pod and then wire a load balancer to it; you declare the Deployment, the Service, and the Ingress, and the controllers build the path.

```bash
kubectl get deploy,rs,pods,svc,ingress,cm
```

That single command is a useful map of the chain: Deployments at the top, pods at the bottom, Services and Ingresses beside them, ConfigMaps feeding in.

---

## 10. What Changes from Swarm, and What Comes Next?

The vocabulary changes more than the problem does.

| Swarm idea | Kubernetes object |
| --- | --- |
| Service with replicas | Deployment with a ReplicaSet |
| Task on a node | Pod on a node |
| Routing mesh | Service and Ingress |
| Stack file | A set of YAML objects |
| Service update config | Deployment rollout strategy |
| Docker secret and config | Secret and ConfigMap |

The instructor calls the pod the first shift and the Deployment the second: the unit is no longer the container, and the group is no longer called a service. The Service still exists, but it has a narrower job: stable access to the pods, not ownership of them.

This chapter is the map, not the build. The next session applies these objects to a sample deployment, and the commands will make the relationships concrete. Everything after that is a variation on the same chain: a controller creates pods, a Service finds them, and a configuration object feeds them.

---

## Related

- **[Installing Minikube](03-installing-minikube.md)** - the cluster these objects will run on
- **[High Level Architecture](02-kubernetes-high-level.md)** - where the scheduler and controllers that drive these objects live
- **[Docker Swarm](../swarm/01-docker-swarm.md)** - the service and replica model this chapter translates
- **[Docker Stack](../swarm/02-docker-stack.md)** - the declarative file model that becomes a set of Kubernetes objects
- **[Kubernetes track](README.md)** - the sample deployment that follows

## 📌 Summary

- Kubernetes exists to deliver high availability, scalability, and disaster recovery; the objects are the mechanism.
- A container is disposable and its IP changes, so it cannot be the stable unit of identity.
- A pod wraps one or more containers, shares one IP, and is the smallest deployable unit.
- A Deployment declares a pod template and replica count; it owns a ReplicaSet, and the ReplicaSet owns pods.
- A rolling update replaces pods gradually under the Deployment's strategy, with rollback available.
- A Service gives pods a stable virtual IP and DNS name, selects them by label, and load-balances at layer 4.
- `ClusterIP` is internal; `NodePort` and `LoadBalancer` expose a Service outside the cluster.
- Ingress adds HTTP host and path routing above Services and requires an Ingress controller.
- A ConfigMap holds non-secret configuration; environment changes need a pod restart, mounted files refresh over time.
- The abstraction layers are optional per workload: use the ones the application needs.
- Labels connect Services to pods; a selector that matches nothing produces an empty endpoint list.
- The next step is applying the chain to a real deployment, not memorising more object names.
