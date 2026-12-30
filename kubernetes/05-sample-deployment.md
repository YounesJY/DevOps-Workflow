---
title: Sample Deployment
aliases:
  - Kubernetes deployment
  - kubernetes-bootcamp
  - NodePort
  - kubectl expose
track: kubernetes
session: "09:23:26 - 10:00:22"
source: Docker and Kubernetes course (Arabic)
tags:
  - kubernetes
  - deployments
  - services
  - nodeport
  - kubectl
  - yaml
---

# Sample Deployment

[Kubernetes track](README.md) · **Previous:** [Logical Architecture](04-logical-components.md) · **Next:** [Kubernetes in VSCode](06-kubernetes-in-vscode.md)

## 1. What Are We Deploying?

A small sample web application called `kubernetes-bootcamp`, the same one the official Kubernetes tutorial uses.

It is a Go program that serves a single page and reports which pod answered:

```text
Hello Kubernetes bootcamp! | Running on: kubernetes-bootcamp-6b9f8c7d4-abcde | v=1
```

The instructor does not invent an application or a manifest. He follows the official "Learn Kubernetes Basics" walkthrough, which at the time opened an interactive sandbox with a terminal and a diagram. The value is that every command is typed and observed, not copied from a slide.

**As taught:** The tutorial runs in a hosted interactive sandbox with a terminal beside the diagram.

**Current:** The hosted interactive environment has been retired. The current pages keep the diagrams and show the same commands for a cluster you run yourself, such as the Minikube cluster from the previous session. Nothing about the objects or the commands changes; only the terminal moves to your machine.

The session covers five operations, and each one adds a layer to the same object chain:

| Step | Command | What it adds |
| --- | --- | --- |
| Deploy | `kubectl create deployment` | A Deployment, ReplicaSet, and pod |
| Inspect | `kubectl describe`, `kubectl proxy` | The object's configuration and API view |
| Execute | `kubectl exec` | A shell or command inside the pod |
| Expose | `kubectl expose` | A stable Service in front of the pods |
| Scale and update | `kubectl scale`, `kubectl set image` | More replicas and a rolling replacement |

---

## 2. How Do I Create a Deployment?

With one imperative command that names the Deployment and the image:

```bash
kubectl create deployment kubernetes-bootcamp \
  --image=gcr.io/google-samples/kubernetes-bootcamp:v1
```

The image is hosted in Google's registry, not Docker Hub, so the full repository name is required. The tag is `v1`; the update step later replaces it.

The command creates more than a container. It writes a Deployment object with a pod template, a label selector, and a desired replica count of one. The Deployment controller creates a ReplicaSet, and the ReplicaSet creates the pod. On a single-node Minikube cluster, the scheduler places that pod on the only node.

```bash
kubectl get deployments
kubectl get replicasets
kubectl get pods
```

The expected state after the first few seconds is one Deployment with `1/1` ready, one ReplicaSet, and one pod in `Running`. The pod name carries a generated suffix and a `pod-template-hash` label that ties it to its ReplicaSet. That suffix is not something you choose or reuse.

| Object | Name in the demo | Count |
| --- | --- | --- |
| Deployment | `kubernetes-bootcamp` | 1 |
| ReplicaSet | `kubernetes-bootcamp-<hash>` | 1 |
| Pod | `kubernetes-bootcamp-<hash>-<suffix>` | 1 |
| Service | none yet | 0 |

> ⚠️ Verify: The `gcr.io/google-samples/kubernetes-bootcamp:v1` image still resolves, but Google Container Registry is read-only and image locations move. If the pull fails, check the current tutorial's image name before debugging the cluster.

---

## 3. How Do I Inspect the Pod?

`kubectl describe` prints the object's configuration and recent events in a readable form:

```bash
kubectl describe pod <pod-name>
```

The output shows the namespace, the pod IP, the node, the labels, the container image, the restart policy, and the event log. It looks like `docker inspect`, but it is assembled from the object's spec and status rather than from the container runtime.

Some fields were written by you, and many were not:

| Field | Who sets it |
| --- | --- |
| Name, namespace | The API server and the request |
| Labels such as `app=kubernetes-bootcamp` | The Deployment's selector |
| `pod-template-hash` | The ReplicaSet |
| Pod IP, node name | The scheduler and the network plugin |
| UID, resource version, timestamps | The API server |
| Container status, conditions | The kubelet |

That split matters when you read YAML later. A manifest is the desired state you submit; the live object contains the desired state plus everything the control plane filled in. The dashboard's editor shows both, which is why a short manifest can look enormous when exported from a running cluster.

---

## 4. How Do I Reach the Cluster API with `kubectl proxy`?

Start a local proxy in its own terminal:

```bash
kubectl proxy
```

It listens on `127.0.0.1:8001` by default and forwards requests to the API server using your kubeconfig credentials. The API is then reachable at a local HTTP address, which is useful for inspection and for the tutorial's browser view.

```bash
# The pod object as JSON
curl http://localhost:8001/api/v1/namespaces/default/pods/<pod-name>

# The application through the API server's pod proxy
curl http://localhost:8001/api/v1/namespaces/default/pods/<pod-name>:8080/proxy/
```

The first URL returns the object you saw in `kubectl describe`, as JSON. The second goes through the API server to the application's port and returns the same page the container serves. The `:8080` is the container port; omit it and the proxy has no port to reach.

The proxy is a security boundary, not a convenience to expose. It authenticates with your credentials and serves everything those credentials can read. Bind it to localhost, keep it out of shared machines, and stop it when you are done.

The instructor uses the proxy to show the pod's stored configuration. The same information is available from `kubectl get pod <name> -o yaml`, which is the better habit for copying a manifest.

---

## 5. How Do I Run Commands Inside a Pod?

Use `kubectl exec`, which behaves like `docker exec`:

```bash
kubectl exec -it <pod-name> -- bash
curl localhost:8080
```

The `--` separates `kubectl`'s own flags from the command that runs inside the container. Without it, `kubectl` may try to interpret the command's flags as its own.

For a one-shot check, skip the shell:

```bash
kubectl exec <pod-name> -- curl -s localhost:8080
```

The response includes the pod name and the image version. That is the proof that the application is running and that the pod answering is the one you addressed. The pod has a single container, so no container name is needed; with a multi-container pod, add `-c <container>`.

This is the same debugging move as `docker exec`, with one difference in scope: you address a pod, and Kubernetes decides which node and container runtime are behind it.

---

## 6. How Do I Expose the Deployment?

A pod IP is internal and temporary, so the application needs a Service. Start by looking at what already exists:

```bash
kubectl get services
```

The default `kubernetes` Service is the API server's own ClusterIP endpoint. It is not your application.

Create a Service from the Deployment's selector:

```bash
kubectl expose deployment kubernetes-bootcamp \
  --type=NodePort --port=8080
```

The Service takes the Deployment's name and copies its selector, so it finds the pods without you repeating the labels. `--port=8080` is the Service port. Because the type is `NodePort`, Kubernetes also allocates a port on every node from the default range, 30000 to 32767.

```bash
kubectl get services
kubectl describe service kubernetes-bootcamp
```

The describe output shows the selector, the cluster IP, the port mapping such as `8080:32169/TCP`, and the endpoints. The endpoints list is the proof that the selector matched: if it is empty, the Service exists but has no pods to send traffic to.

Access it through the node address:

```bash
curl http://$(minikube ip):32169
```

On Minikube with the Docker driver, the node IP may not be routable from the host. The portable command is:

```bash
minikube service kubernetes-bootcamp --url
```

That prints a local URL and opens the tunnel for as long as the command runs.

> ⚠️ Verify: NodePort allocation, the 30000-32767 range, and the reachable address depend on the cluster and driver. `minikube service --url` is the reliable path on a local cluster; a cloud cluster needs a firewall rule or a `LoadBalancer` instead.

---

## 7. What Happens When I Scale the Deployment?

Change the replica count on the Deployment:

```bash
kubectl scale deployment kubernetes-bootcamp --replicas=4
```

This is the same idea as `docker service scale web=4`, except the unit is the pod rather than the container. The Deployment updates its desired count, the ReplicaSet creates three more pods, and the scheduler places them on available nodes. On single-node Minikube they all share the same node.

```bash
kubectl get deployments
kubectl get pods
kubectl get pods -o wide
```

The Deployment reports `4/4`, and four pods are running. The `-o wide` view adds the pod IPs and node names. Because all pods share the node's network, the pod IPs come from the same private range, which is why the addresses look like Docker's default bridge range.

The Service's endpoint list grows to four addresses. A request to the NodePort is distributed across them, so refreshing the page or repeating the `curl` can show a different pod name each time. The application did not change; only the number of endpoints behind the Service did.

| Docker Swarm | Kubernetes |
| --- | --- |
| `docker service scale web=4` | `kubectl scale deployment web --replicas=4` |
| Task per container | Pod per replica |
| Service load-balances tasks | Service selects pods by label |
| `docker service ps web` | `kubectl get pods -o wide` |

---

## 8. How Do I Update the Image Without Downtime?

Change the image on the Deployment:

```bash
kubectl set image deployment/kubernetes-bootcamp \
  kubernetes-bootcamp=docker.io/jocatalin/kubernetes-bootcamp:v2
```

The left side of the assignment is the container name inside the pod template; the right side is the new image. The Deployment creates a new ReplicaSet for the new template, scales it up, and scales the old ReplicaSet down. Pods are replaced gradually, not all at once, so the Service keeps answering during the rollout.

```bash
kubectl rollout status deployment/kubernetes-bootcamp
kubectl get pods
kubectl get replicasets
```

The old ReplicaSet remains in the history with zero desired replicas; the new one owns the running pods. Refresh the exposed page and the response reports `v=2` and a new pod name. If the new pods fail their readiness checks, the rollout stops and the old pods keep serving.

![Firefox showing Hello Kubernetes bootcamp running kubernetes-bootcamp-684bd555bb-4bsgl v=2 at 192.168.59.100:32169 at 09:52:22](../notes/images/k8s-05-bootcamp-v2.png)

*Video frame at 09:52:22: after the update, the exposed page reports `v=2` and pod `kubernetes-bootcamp-684bd555bb-4bsgl`.*

**As taught:** The update uses `gcr.io/google-samples/kubernetes-bootcamp:v2`.

**Current:** That tag no longer exists in `gcr.io`; the registry now returns a 404 for it. The current tutorial uses `docker.io/jocatalin/kubernetes-bootcamp:v2`, which resolves. The `v1` image at `gcr.io` still works, so only the update step needs the Docker Hub name.

The instructor's point is the one from the architecture session: the Deployment owns the rollout, and the Service hides the replacement. The client keeps the same address while every pod behind it is replaced.

| Docker Swarm service update | Kubernetes Deployment update |
| --- | --- |
| `docker service update --image ...` | `kubectl set image deployment/...` |
| `--update-parallelism` | `maxSurge` and `maxUnavailable` |
| `docker service ps` during rollout | `kubectl rollout status` |
| `docker service rollback` | `kubectl rollout undo` |

---

## 9. What Does the Dashboard Show?

The dashboard is the same API with a graphical view:

```bash
minikube dashboard
```

Under workloads, the Deployment shows four running pods. The ReplicaSets view shows two: the current one with four pods and the previous one scaled to zero after the update. That is the visual version of the rollout history you saw with `kubectl get rs`.

The Services view shows the `kubernetes-bootcamp` NodePort Service and the default `kubernetes` Service. The pod view shows the labels, the image, the node, and the events.

The useful action for a learner is **Edit resource**. It opens the live object as YAML, including every field the API server added. The instructor edits the replica count and the name directly to show that the dashboard is not a separate system: it reads and writes the same objects as `kubectl`.

That is also the danger. A dashboard edit is an imperative change to a live object, with no review and no file to commit. It is a good teaching tool and a poor production workflow.

---

## 10. Why Move from Commands to YAML?

Because the command sequence is the demo, not the deployment. In Docker the same shift produced Compose files and Stack files; in Kubernetes it produces manifests.

The instructor makes the comparison explicit: instead of typing twenty or thirty commands to create containers, expose ports, and scale, you write the desired objects once and apply the file. Scaling, updating, and rollback then become edits to the same file rather than a new sequence of commands.

You can bootstrap the file from a running object:

```bash
kubectl get deployment kubernetes-bootcamp -o yaml > deployment.yaml
kubectl get service kubernetes-bootcamp -o yaml > service.yaml
```

The exported YAML contains status and server-assigned fields. Remove the status block and the metadata the server owns before reusing it; a minimal manifest is easier to read and review. The instructor copies the YAML out of `kubectl edit`, which shows the same object, but `kubectl get -o yaml` does not open an editor and is easier to script.

Apply the files:

```bash
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
kubectl get all
```

`apply` is idempotent: it creates the objects if they are missing and updates them if they exist. The instructor deletes what he created imperatively, applies the file, and watches the pods come back to `Running`. The result is identical because the file describes the same desired state.

The declarative path is what makes the next sessions possible. A manifest can be reviewed, versioned, diffed, and reapplied; a shell history cannot.

At this point the sample application is deployed, exposed, scaled, updated, and reproducible from files. The next session moves to the VSCode Kubernetes extension, which reads the same kubeconfig and shows the same objects in an editor sidebar. The course map marks that session at 10:01:21, but the instructor turns to VSCode at 10:00:22, so this document ends at that turn.

---

## Related

- **[Logical Architecture](04-logical-components.md)** - the object model this session puts into practice
- **[Installing Minikube](03-installing-minikube.md)** - the cluster and dashboard used here
- **[Docker Swarm](../swarm/01-docker-swarm.md)** - the service scale and update commands this session translates
- **[Docker Stack](../swarm/02-docker-stack.md)** - the declarative file model behind `kubectl apply`
- **[Kubernetes track](README.md)** - the VSCode and Jupyter sessions that follow

## 📌 Summary

- `kubectl create deployment` creates a Deployment, which creates a ReplicaSet, which creates a pod.
- The image for the demo is `gcr.io/google-samples/kubernetes-bootcamp:v1`; the update tag now lives at `docker.io/jocatalin/kubernetes-bootcamp:v2`.
- `kubectl describe` shows the object's spec, status, and events; many fields are filled in by the control plane.
- `kubectl proxy` exposes the API on localhost with your credentials; keep it local and stop it when finished.
- `kubectl exec -it <pod> -- bash` runs a shell inside the pod; `--` separates kubectl flags from the command.
- `kubectl expose deployment ... --type=NodePort --port=8080` creates a Service that selects the pods by label.
- A NodePort is allocated from 30000-32767; `minikube service --url` is the reliable way to reach it locally.
- `kubectl scale deployment ... --replicas=4` changes the desired count; the ReplicaSet creates or removes pods.
- `kubectl set image` triggers a rolling update; the old ReplicaSet stays in history and the Service stays available.
- `kubectl get ... -o yaml` and `kubectl apply -f` turn the demo into a reviewable manifest.
- The dashboard is a view over the same API; editing there is imperative, while applying a file is declarative.
