---
title: Docker Stack
aliases:
  - Stack
  - docker-stack.yml
  - Swarm stack
track: swarm
session: "08:04:17 - 08:27:15"
source: Docker and Kubernetes course (Arabic)
tags:
  - docker
  - swarm
  - stack
  - compose
---

# Docker Stack

[Swarm track](README.md) · **Previous:** [Docker Swarm](01-docker-swarm.md) · **Next:** [Portainer](03-portainer.md)

## 1. Why Does Swarm Need a File?

The previous chapter created every service with a command. A five-service application became five `docker service create` lines, each with its own image, network, secret, replica count, and placement rule. Changing one detail meant finding the right command and retyping it correctly.

That works for a demo. It does not work for an application you have to redeploy, review, or hand to someone else.

The instructor's transition is the same one Compose made in the previous track: move the declaration out of the shell and into a file. The file can be committed, diffed, reviewed, and replayed. One command applies the whole thing.

| Imperative | Declarative |
| --- | --- |
| `docker service create` per service | One file describes every service |
| Flags live in shell history | Flags live in version control |
| Easy to forget one option | The file is the complete state |
| Update means retyping commands | Update means editing and redeploying |

**The file is still Swarm.** It does not add a new scheduler or a new control plane. It gives Swarm a complete desired state in one request.

---

## 2. What Is a Docker Stack?

A stack is a group of interrelated services that share dependencies and are managed as one unit. In Docker's implementation, a stack is the services, networks, and secrets described by one Compose-format file and deployed to a swarm.

The two pieces are easy to separate:

| Piece | What it is |
| --- | --- |
| Stack file | A YAML file, usually `docker-stack.yml` |
| `docker stack deploy` | The CLI command that reads the file and creates the objects |

The command is a client. It parses the file, creates the missing networks, creates any secret the file does not mark external, and calls the Swarm API to create or update each service. The manager nodes still run the orchestration loop from the previous chapter.

Stack prefixes what it creates with the stack name. Deploying `seastack` produces services named `seastack_appserver`, `seastack_database`, and so on, and networks named `seastack_front-tier`. That prefix is how several stacks can share one swarm without colliding.

A stack needs a swarm, but not a large one:

```bash
docker swarm init
docker stack deploy -c docker-stack.yml seastack
```

A single-node swarm is enough for the command to work. A standalone Docker engine that never ran `docker swarm init` is not.

---

## 3. How Is a Stack Different From Compose?

The file shape is deliberately familiar. Both tools read a `services` map, both use the same image, port, volume, and network keys, and both name services rather than containers.

The runtime is different.

| Compose | Stack |
| --- | --- |
| One Docker host | A swarm of hosts |
| `docker compose up` | `docker stack deploy` |
| Creates containers | Creates services and tasks |
| Bridge networks by default | Overlay networks by default |
| Local volumes | Node-local volumes behind a service |
| Can build images | Deploys existing images only |
| Does not schedule across nodes | Acts on the `deploy` key |
| `docker compose down` | `docker stack rm` |

The `deploy` key is the dividing line. It describes replicas, placement constraints, update policy, and restart policy. Those are Swarm concepts. `docker compose up` runs the file on one engine and does not give you a service spread across nodes, a rolling update, or a secret injected by Swarm.

**A stack file is a Compose file plus the Swarm deployment section. It is not a Compose file that runs on a swarm by itself.** The command you use decides which runtime reads it.

There is one version wrinkle. The sample declares `version: "3.2"`, because Stack uses the Compose v3 schema. Current Docker Compose warns that the top-level `version` key is obsolete, and new Compose files omit it.

**As taught:** The stack file starts with `version: "3.2"`, and Stack expects a Compose v3 file.

**Current:** `docker compose` treats `version` as obsolete and prints a warning. `docker stack deploy` still accepts the v3 schema, and the sample still has the key. Leave it in a Stack file that came from the course; do not conclude that Stack dropped the schema because Compose changed its advice.

---

## 4. What Does the Demo Application Look Like?

The course uses Docker's own sample, the AtSea Shop. It is a small storefront, not a hand-built example, which is why the file already contains realistic details: a reverse proxy, a database, a payment path, and a visualizer.

The repository is `github.com/dockersamples/atsea-sample-shop-app`.

```bash
git clone https://github.com/dockersamples/atsea-sample-shop-app.git
cd atsea-sample-shop-app
```

The application has five services:

| Service | Image | Role |
| --- | --- | --- |
| `reverse_proxy` | `dockersamples/atseasampleshopapp_reverse_proxy` | NGINX TLS terminator and entry point |
| `appserver` | `dockersamples/atsea_app` | Java Spring Boot REST application |
| `database` | `dockersamples/atsea_db` | PostgreSQL inventory and order data |
| `payment_gateway` | `dockersamples/atseasampleshopapp_payment_gateway` | Simulated payment and certificate path |
| `visualizer` | `dockersamples/visualizer:stable` | Demo UI for the swarm |

The visualizer is not part of the shop. It is the same sample used in the previous chapter, added to the stack so the nodes and tasks are visible while the application runs.

The shop also has a React cart in the browser, but it is served by the reverse proxy and the application server. There is no separate cart container in the stack.

---

## 5. What Are the Top-Level Keys?

The file has four top-level keys:

```yaml
version: "3.2"

services:
  reverse_proxy:
    # ...
  database:
    # ...
  appserver:
    # ...
  visualizer:
    # ...
  payment_gateway:
    # ...

networks:
  front-tier:
  back-tier:
  payment:
    driver: overlay
    driver_opts:
      encrypted: 'yes'

secrets:
  postgres_password:
    external: true
  staging_token:
    external: true
  revprox_key:
    external: true
  revprox_cert:
    external: true
```

| Key | What it declares |
| --- | --- |
| `version` | The Compose file schema, `3.2` here |
| `services` | One entry per long-running unit |
| `networks` | The overlay networks the services share |
| `secrets` | The secret objects the services mount |

There is no `volumes` key in this file. The only volume is the visualizer's bind mount of the Docker socket, written inside that service.

The four keys are the whole file. Everything else is nested under one of them.

---

## 6. How Do the Three Networks Split the Application?

The networks are not decoration. They are the boundary between the parts of the application that should talk and the parts that should not.

| Network | Services attached | Traffic it carries |
| --- | --- | --- |
| `front-tier` | `reverse_proxy`, `appserver` | Browser to proxy, proxy to application |
| `back-tier` | `appserver`, `database` | Application to database |
| `payment` | `appserver`, `payment_gateway` | Application to payment gateway |

The reverse proxy is only on `front-tier`. The database is only on `back-tier`. The payment gateway is only on `payment`. The application server is the only service on all three, so it is the only bridge between them.

That is the point of the split: the proxy cannot reach the database directly, and the database cannot reach the payment gateway. A compromised front end has fewer paths than it would on one flat network.

`front-tier` and `back-tier` do not declare a driver. When Stack creates them, they become overlay networks, because that is the default for a stack on a swarm. `payment` declares `driver: overlay` and `driver_opts: encrypted: 'yes'`, so its data plane is encrypted as well.

```bash
docker network ls
```

The output shows the three networks with the stack prefix, alongside the swarm's own `ingress` and `docker_gwbridge`.

---

## 7. What Is a Docker Secret?

A secret is a small blob of sensitive data, stored by Swarm and delivered only to the tasks that need it. It can be a password, a TLS certificate, a private key, or an API token.

The problem it solves is visible in the Compose chapter: a password written in the YAML file, or passed as an environment variable, ends up in the repository, in shell history, in `docker inspect`, and in the image if someone bakes it in.

| Environment variable | Docker secret |
| --- | --- |
| Visible in `docker inspect` | Mounted as a file in tmpfs |
| Copied into the container's environment | Read from `/run/secrets/<name>` |
| Easy to leak in logs or `ps` | Not shown by `docker inspect` |
| Lives in the compose file | Lives in the Swarm Raft store |

Swarm stores secrets encrypted at rest on the managers. A worker receives a secret only when it runs a task that references it. The secret is mounted as a file, not injected as an environment variable, so the application has to read the path.

```bash
docker secret create postgres_password ./postgres_password.txt
docker secret ls
docker secret inspect postgres_password
```

`docker secret inspect` shows metadata, not the value. There is no command that prints a secret back out of the store, which is deliberate.

Secrets are immutable. To change one, create a new secret with a new name, update the service to use it, and remove the old one when nothing references it.

---

## 8. What Does `external: true` Change?

All four secrets in the sample are external:

```yaml
secrets:
  postgres_password:
    external: true
```

`external: true` means the object already exists on the swarm. The stack references it; it does not create it, and it does not delete it when the stack is removed.

| Declaration | Who creates it | Who removes it |
| --- | --- | --- |
| `external: true` | You, before deployment | You, after nothing uses it |
| `file: ./secret.txt` | Stack, during deployment | Stack, on `stack rm` |

The practical consequence is ordering. If the secret does not exist, the service cannot start, and `docker stack deploy` reports a missing secret.

The sample uses external secrets because the certificate and key are generated locally, and because the database password should not be stored in the repository next to the stack file. The file records the name of the secret, not the secret itself.

---

## 9. How Is a Secret Mounted Into a Container?

By default, a secret declared as `- postgres_password` is mounted at `/run/secrets/postgres_password`. The long form can rename it:

```yaml
secrets:
  - source: staging_token
    target: payment_token
```

Here the secret is stored in Swarm as `staging_token`, but the container sees `/run/secrets/payment_token`. That lets the application read a stable path while the cluster object keeps a different name.

The sample mounts the secrets in three patterns:

| Service | Secret | Path in the container |
| --- | --- | --- |
| `reverse_proxy` | `revprox_cert`, `revprox_key` | `/run/secrets/revprox_cert`, `/run/secrets/revprox_key` |
| `appserver` | `postgres_password` | `/run/secrets/postgres_password` |
| `database` | `postgres_password` | `/run/secrets/postgres_password` |
| `payment_gateway` | `staging_token` | `/run/secrets/payment_token` |

The database makes the path explicit in its environment:

```yaml
environment:
  POSTGRES_USER: gordonuser
  POSTGRES_DB_PASSWORD_FILE: /run/secrets/postgres_password
  POSTGRES_DB: atsea
```

`POSTGRES_DB_PASSWORD_FILE` is the image's instruction to read the password from that file. The variable contains a path, not the password.

The secret is visible inside the running container:

```bash
docker exec <container> ls -l /run/secrets
```

That is also why the mount is a security boundary: anyone who can `docker exec` into the container can read the secret. Restrict access to the Docker socket and to the nodes that run the task.

---

## 10. What Does the `deploy` Key Add?

`deploy` is the Swarm section of a service. It turns the service from "run this image" into "run this image this many times, on these nodes, with this update policy."

The sample uses these fields.

| Field | Sample value | Effect |
| --- | --- | --- |
| `replicas` | `appserver: 2` | Two tasks for the application server |
| `update_config.parallelism` | `appserver: 2` | Update two tasks at a time |
| `update_config.failure_action` | `rollback` on appserver, payment, visualizer | Return to the previous spec if an update fails |
| `restart_policy` | `on-failure`, delay `5s`, `max_attempts: 3`, `window: 120s` | Restart a failed task, with a limit |
| `placement.constraints` | worker, manager, or node label | Restrict which nodes may run the task |

The application server is the only service with `replicas: 2`. Everything else defaults to one task.

```yaml
appserver:
  image: dockersamples/atsea_app
  networks:
    - front-tier
    - back-tier
    - payment
  deploy:
    replicas: 2
    update_config:
      parallelism: 2
      failure_action: rollback
    placement:
      constraints:
        - 'node.role == worker'
    restart_policy:
      condition: on-failure
      delay: 5s
      max_attempts: 3
      window: 120s
  secrets:
    - postgres_password
```

Every one of these fields has a `docker service create` or `docker service update` equivalent. The file does not add new capability; it records the flags once and lets Stack apply them.

`rollback_config` is not in this file. The sample relies on `update_config.failure_action: rollback`, which rolls back the service that failed to update. A manual rollback is still available per service:

```bash
docker service update --rollback seastack_appserver
```

---

## 11. How Does Placement by Label Work?

A placement constraint is a boolean expression over node properties. The sample uses three:

| Constraint | Meaning |
| --- | --- |
| `node.role == worker` | Do not put this task on a manager |
| `node.role == manager` | Put this task on a manager |
| `node.labels.pcidss == yes` | Only on a node that carries the `pcidss` label |

The first two use built-in properties. The third uses an arbitrary label that an administrator adds to a node:

```bash
docker node update --label-add pcidss=yes juno
docker node inspect juno --format '{{ .Spec.Labels }}'
```

Labels are free-form key/value pairs. A cluster can use them for hardware class, compliance zone, geography, or anything else the scheduler needs to know. They are metadata on the node, not on the service.

The sample places the database, application server, and payment gateway on workers, and the visualizer on a manager. The payment gateway also requires the `pcidss` label, which keeps it on a node that is supposed to handle card data.

```yaml
payment_gateway:
  deploy:
    placement:
      constraints:
        - 'node.role == worker'
        - 'node.labels.pcidss == yes'
```

If no node satisfies every constraint, the task does not fail and it does not move to a random node. It stays `Pending`, and `docker stack ps` reports that no suitable node was found. That is the first thing to check when one service in an otherwise healthy stack is at `0/1`.

The video names `docker node update --label-add` but does not demonstrate it; the version of the sample in the repository today requires `pcidss=yes`. If you deploy that file unchanged and the payment gateway never starts, add the label to one worker before deploying, or remove the constraint if you are only following the application flow.

---

## 12. What Do the Five Services Do?

The service definitions are short, but each one carries a different responsibility.

### Reverse proxy

```yaml
reverse_proxy:
  image: dockersamples/atseasampleshopapp_reverse_proxy
  ports:
    - "80:80"
    - "443:443"
  secrets:
    - source: revprox_cert
      target: revprox_cert
    - source: revprox_key
      target: revprox_key
  networks:
    - front-tier
```

It terminates TLS with the certificate and key from the secrets, and forwards requests to the application server on `front-tier`. Ports 80 and 443 are published on the routing mesh, so any node can accept the request.

### Application server

```yaml
appserver:
  image: dockersamples/atsea_app
  networks:
    - front-tier
    - back-tier
    - payment
  deploy:
    replicas: 2
```

It is the only service on all three networks, so it is the bridge between the browser-facing tier, the database, and the payment gateway. It reads the database password from `/run/secrets/postgres_password`.

### Database

```yaml
database:
  image: dockersamples/atsea_db
  environment:
    POSTGRES_USER: gordonuser
    POSTGRES_DB_PASSWORD_FILE: /run/secrets/postgres_password
    POSTGRES_DB: atsea
  networks:
    - back-tier
  secrets:
    - postgres_password
  deploy:
    placement:
      constraints:
        - 'node.role == worker'
```

It is not published. The only way to reach it is through `back-tier`, which only the application server shares.

### Payment gateway

```yaml
payment_gateway:
  image: dockersamples/atseasampleshopapp_payment_gateway
  secrets:
    - source: staging_token
      target: payment_token
  networks:
    - payment
  deploy:
    update_config:
      failure_action: rollback
    placement:
      constraints:
        - 'node.role == worker'
        - 'node.labels.pcidss == yes'
```

It reads the token as `/run/secrets/payment_token`, not as an environment variable, and it is isolated on the `payment` network.

### Visualizer

```yaml
visualizer:
  image: dockersamples/visualizer:stable
  ports:
    - "8001:8080"
  stop_grace_period: 1m30s
  volumes:
    - "/var/run/docker.sock:/var/run/docker.sock"
  deploy:
    placement:
      constraints:
        - 'node.role == manager'
```

It reads the Docker socket to draw the swarm. That is a privileged mount: anything that can write to that socket can control the engine. It belongs in a demo, not in a production stack.

---

## 13. How Do I Create the Secrets?

The repository's README has the sequence. The certificate and key come first, because the reverse proxy needs both:

```bash
mkdir certs

openssl req -newkey rsa:4096 -nodes -sha256 \
  -keyout certs/domain.key \
  -x509 -days 365 \
  -out certs/domain.crt

docker secret create revprox_cert certs/domain.crt
docker secret create revprox_key certs/domain.key
docker secret create postgres_password certs/domain.key
echo staging | docker secret create staging_token -
```

`openssl req` asks for the certificate subject: country, state, locality, organization, common name, and so on. The answers do not matter for a local demo, but the common name is what the browser compares against the URL.

`-nodes` means "no DES", which in practice means the private key is not encrypted with a passphrase. That is necessary here because the container has to start without a human typing a passphrase. It also means the key file is the secret.

Four secrets should now exist:

```bash
docker secret ls
```

| Secret | Created from | Used by |
| --- | --- | --- |
| `revprox_cert` | `certs/domain.crt` | reverse proxy |
| `revprox_key` | `certs/domain.key` | reverse proxy |
| `postgres_password` | `certs/domain.key` | database, application server |
| `staging_token` | the literal string `staging` | payment gateway |

The sample reuses the private key file as the Postgres password. **Do not copy that part.** A private key is not a password, and the database should not share it. A real deployment generates a separate random value:

```bash
openssl rand -base64 32 > certs/postgres_password.txt
docker secret create postgres_password certs/postgres_password.txt
```

The `staging` token is also a placeholder. Replace it with a value that looks like the token the payment service expects, even in a demo.

---

## 14. How Do I Deploy the Stack?

Run the command on a manager:

```bash
docker stack deploy -c docker-stack.yml seastack
```

| Part | Meaning |
| --- | --- |
| `docker stack deploy` | Read the file and reconcile the stack |
| `-c docker-stack.yml` | The Compose-format file to read |
| `seastack` | The stack name, used as the prefix for every object |

The command creates the three networks, references the four external secrets, and creates five services. It does not build the images. Stack has no build step; the images must already be in a registry the nodes can reach, or already present on every node.

The images in this sample are public on Docker Hub, so the nodes can pull them. For a private registry, add `--with-registry-auth` so the managers pass the credentials to the workers that need to pull.

The command returns before the services have converged. The default is detached operation; watch the replicas instead of assuming the stack is ready when the prompt returns:

```bash
docker stack services seastack
```

If the stack already exists, the same command updates it. Stack compares the file with the running services and changes only what differs.

`--prune` removes services that are no longer in the file. It is not in the video, but it is the safe way to delete a service from a stack without removing the whole stack.

---

## 15. How Do I Inspect the Stack?

Four commands answer most questions.

| Command | Question it answers |
| --- | --- |
| `docker stack ls` | Which stacks exist, and how many services each has |
| `docker stack services seastack` | Which services are in this stack, and how many replicas are ready |
| `docker stack ps seastack` | Which tasks exist, on which nodes, and in what state |
| `docker service ls` | The same services from the Swarm side, without the stack grouping |

```text
$ docker stack ls
NAME       SERVICES   ORCHESTRATOR
seastack   5          Swarm
```

```text
$ docker stack services seastack
ID             NAME                       MODE         REPLICAS   IMAGE
j8m2...        seastack_appserver         replicated   2/2        dockersamples/atsea_app:latest
k3p9...        seastack_database          replicated   1/1        dockersamples/atsea_db:latest
m7q1...        seastack_payment_gateway   replicated   1/1        dockersamples/atseasampleshopapp_payment_gateway:latest
n5r4...        seastack_reverse_proxy     replicated   1/1        dockersamples/atseasampleshopapp_reverse_proxy:latest
p2s8...        seastack_visualizer        replicated   1/1        dockersamples/visualizer:stable
```

The IDs and image digests differ between runs. The exact columns vary by Docker version; the stack prefix, the mode, and the ready count are the parts to read.

`REPLICAS` is the first health signal. `2/2` means both application tasks are running. `0/1` means the scheduler has not placed a task, usually because of a placement constraint or a missing image.

`docker stack ps` goes one level down, to tasks:

```text
$ docker stack ps seastack
ID        NAME                         IMAGE                    NODE     DESIRED STATE   CURRENT STATE
a1...     seastack_appserver.1         dockersamples/atsea_app  juno     Running         Running 2 minutes ago
a2...     seastack_appserver.2         dockersamples/atsea_app  hera     Running         Running 2 minutes ago
b1...     seastack_database.1          dockersamples/atsea_db   juno     Running         Running 2 minutes ago
c1...     seastack_payment_gateway.1   ...                      hera     Running         Running 1 minute ago
d1...     seastack_reverse_proxy.1     ...                      juno     Running         Running 2 minutes ago
e1...     seastack_visualizer.1        dockersamples/visualizer apollo   Running         Running 2 minutes ago
```

A task in `Pending` with an error such as "no suitable node" points back to section 11. A task in `Rejected` usually points to a missing image or a secret that was not created.

The visualizer is the graphical version of the same information. It reads the Docker socket and draws the five services, their tasks, and the nodes. Because the port is published on the routing mesh, any node's address on port `8001` opens it.

![Firefox showing the Atsea Shop storefront served by the deployed stack, with product cards and ADD buttons at 08:24:17](../notes/images/swarm-02-atsea-shop.png)

*Video frame at 08:24:17: the Atsea Shop storefront served by the stack, reached through the reverse proxy on `https://localhost`.*

---

## 16. How Do I Update and Remove It?

Updating a stack is editing the file and running the same command again.

```bash
docker stack deploy -c docker-stack.yml seastack
```

Stack compares the desired state with the running services. A changed image reference triggers a service update; an unchanged service is left alone. The `update_config` in the file controls how the update proceeds: `parallelism: 2` updates two application tasks at a time, and `failure_action: rollback` returns to the previous specification if a task fails to converge.

There is no `docker stack rollback` command. The rollback controls live in the service definition, and a manual rollback is per service:

```bash
docker service update --rollback seastack_appserver
```

Removing the stack is one command:

```bash
docker stack rm seastack
```

It removes the stack's services and the networks and secrets that the stack created. The external secrets are not owned by the stack, so they remain; remove them separately when nothing uses them. Named volumes are not removed by `docker stack rm`; check `docker volume ls` if you expected the command to clean them up.

```bash
docker secret ls
docker volume ls
docker stack ls
```

The removal is asynchronous by default. `docker stack ls` confirms when the stack is gone.

---

## 17. Where Does Stack Stop?

Stack is the right tool for the problem it solves: take a Compose-style file and apply it to a Swarm. It gives you services, replicas, placement, secrets, overlay networks, and rolling updates without writing each command by hand.

It inherits Swarm's limits.

| Stack gives you | Stack does not give you |
| --- | --- |
| Declarative services and replicas | Shared storage across nodes |
| Placement by role and label | Data migration when a task moves |
| Rolling updates and rollback | Autoscaling |
| Encrypted overlay networks | A shared image cache |
| Swarm secrets | A full application platform |

The volume limit is the one that bites first. A named volume is local to the node that created it. If a task moves, the new task gets a new volume on the new node, not the old data. The sample works because its database is a demo; a real database needs shared storage or a replication design.

The image cache is per node as well. A task that moves to a node that has never pulled the image has to pull it before it can start. With a few large images, that is a visible delay and a registry dependency at the worst moment.

The instructor's verdict is direct: Swarm is a learning tool and a small Docker-only orchestrator, not a production platform. The next chapter adds Portainer as a UI, and after that the course moves to Kubernetes, which is where the remaining orchestration problems are solved.

> ⚠️ Verify: Docker Swarm mode is still shipped with Docker Engine, but its feature development is slower than Kubernetes'. Check Docker's current documentation and release notes before treating Swarm as a long-term platform choice; the course's 2022 verdict is directionally right but the maintenance status is the part that changes.

---

## Related

- **[Docker Swarm](01-docker-swarm.md)** - the services, tasks, and routing mesh that Stack deploys
- **[Docker Compose](../docker-compose/01-docker-compose.md)** - the single-host file format that Stack reuses
- **[Docker Networking](../docker/10-networking.md)** - bridge networks and port publishing, the local version of overlay networking
- **[Docker Storage](../docker/11-storage.md)** - volumes and bind mounts, and why they are node-local
- **[Image Registries](../docker/14-image-registries.md)** - where Stack expects the images to come from
- **[Swarm track](README.md)** - the other sessions in this track

## 📌 Summary

- A stack is a group of interrelated services defined by one Compose-format file and deployed to a swarm as a unit.
- `docker stack deploy -c <file> <stack>` creates or updates the services, networks, and secrets described by the file.
- Stack must run on a swarm manager; a single-node swarm is enough, but a standalone engine is not.
- The stack name becomes a prefix: `seastack` produces `seastack_appserver`, `seastack_front-tier`, and so on.
- The sample file has four top-level keys: `version`, `services`, `networks`, and `secrets`.
- `front-tier`, `back-tier`, and `payment` separate the proxy, the database, and the payment gateway; only the application server is on all three.
- Overlay networks are the default for a stack; `payment` also enables encryption with `driver_opts: encrypted: 'yes'`.
- A Docker secret is stored by Swarm and mounted as a file at `/run/secrets/<name>`, not injected as an environment variable.
- `external: true` means the secret must exist before deployment and is not removed with the stack.
- `target` renames the mounted file; `staging_token` becomes `/run/secrets/payment_token`.
- The `deploy` key carries `replicas`, `update_config`, `restart_policy`, and `placement`; Compose's single-host runtime does not provide the Swarm scheduling behind them.
- Placement constraints can use `node.role` or arbitrary labels such as `node.labels.pcidss == yes`.
- A task that matches no node stays `Pending`; `docker stack ps` shows the reason.
- Stack deploys existing images; it does not build them.
- `docker stack services` shows the replica count, and `docker stack ps` shows the tasks behind it.
- Stack updates are idempotent: edit the file and redeploy; `--prune` removes services that are no longer declared.
- There is no `docker stack rollback`; use `update_config.failure_action: rollback` or `docker service update --rollback`.
- `docker stack rm` removes the stack's services, networks, and secrets, but not external secrets or named volumes.
- Stack inherits Swarm's node-local volumes and per-node image cache, which is why it is a learning tool rather than a full production platform.
