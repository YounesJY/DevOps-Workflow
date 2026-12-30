---
title: Docker Compose
aliases:
  - Compose
  - Compose app
  - docker-compose.yml
track: docker-compose
session: "06:16:10 - 07:04:52"
source: Docker and Kubernetes course (Arabic)
tags:
  - docker
  - compose
  - microservices
  - yaml
---

# Docker Compose

[Docker Compose track](README.md) · **Previous:** [Image Registries](../docker/14-image-registries.md) · **Next:** [Docker Swarm](../swarm/01-docker-swarm.md)

## 1. Why Is One Container Not an Application?

Every chapter so far ended with one container running one process. A real application is not one process. It is a web front end, a database, a cache, a login service, a logging service, and whatever else the product needs.

The course gives a seven-service example: web front end, ordering, catalog, back-end database, logging, authentication, and authorization. Each one can be built, scaled, and replaced on its own.

| Monolith | Microservices |
| --- | --- |
| One deployable program | Many small services |
| One process tree | One process tree per service |
| Scale by copying the whole application | Scale only the service under load |
| One codebase, one release | Independent codebases and releases |
| A failure can take everything down | A failure is contained, if the boundaries are real |

The instructor is careful not to turn this into a rule. He says he is not telling you to split every application; the point is the mapping. The monolith becomes a set of services, and each service becomes one or more containers.

**The container is still the unit of execution. The service is the unit of definition.** Compose is the tool that turns a set of service definitions into running containers.

---

## 2. What Is a Service?

A service is an abstract definition of a computing resource in an application. It is backed by one or more containers, all created from the same image and the same runtime arguments.

| Container | Service |
| --- | --- |
| A running instance | The definition that produces instances |
| Has an ID and a name | Has a service name |
| One process tree | One or more identical process trees |
| Can be replaced | Is the stable name clients use |
| Created by `docker run` | Created by Compose, Swarm, or Kubernetes |

A service is not a container with a nicer name. It is the contract: image, command, ports, networks, volumes, and configuration. The containers are instances of that contract.

**One service can run several identical containers.** Compose on one host usually runs one container per service. Swarm and Kubernetes use the same word for the replicas they schedule.

The course spends time on this because it is the bridge to orchestration. In the Docker chapters, a container was the thing you named and removed. From here on, the service is the thing you name, and containers come and go underneath it.

---

## 3. Why Does `docker run` Stop Scaling?

Compose is easier to understand as the answer to a concrete pile of commands. The demo application has two containers, and this is what running it by hand looks like:

```bash
docker network create counter-net
docker volume create counter-vol

docker build -t counter-app .

docker run -d --name redis \
  --network counter-net \
  redis:alpine

docker run -d --name web-fe \
  --network counter-net \
  -p 5000:5000 \
  -v counter-vol:/code \
  counter-app
```

That works. It is also five commands that have to be run in the right order, with names and flags that have to match, and nothing records the result.

Now multiply it. The instructor describes 20 containers here, 30 there, 40 there, each with its own Dockerfile and its own set of `docker run` flags. The problems are not the typing:

| Problem | Consequence |
| --- | --- |
| No single source of truth | Nobody knows the full topology from the repository |
| Order and wiring are manual | A missed `--network` produces a container that cannot resolve anything |
| Commands drift | Two machines run slightly different versions of the app |
| Teardown is manual | Old containers and networks accumulate |
| No reviewable change | A topology change is a chat message, not a diff |

**The Dockerfile solved this for one image. Compose solves it for a set of containers.** The file is declarative: it describes the services and the resources they need, and one command makes the host match it.

---

## 4. What Is Compose, and What Is It Not?

Docker Compose began as **Fig**, a Python tool from a company called Orchard. It let you describe a multi-container application in one YAML file. Docker acquired Orchard and renamed Fig to Docker Compose. In 2020 the format was opened as the Compose Specification, which is what current Compose implements.

Compose reads a YAML file and calls the Docker API. It creates networks and volumes, builds or pulls images, then creates and starts containers. It does not add a new runtime, a new image format, or a new network type.

| Compose is | Compose is not |
| --- | --- |
| A CLI that reads a declarative file | A container runtime |
| A client of the Docker API | A daemon that runs on the host |
| A single-host deployment tool | A multi-host scheduler |
| A way to name and group Docker objects | A replacement for a Dockerfile |
| A development, CI, and small-production tool | A full orchestration platform |

**A Compose app is the multi-container application described by one Compose file.** Its project name becomes the prefix on every object Compose creates.

**As taught:** Docker Compose is a Python application, installed separately from the Docker CLI.

**Current:** the Python implementation was Compose v1, which is no longer maintained. Compose v2 is written in Go and ships as a Docker CLI plugin. The standalone binary the video downloads is already v2; only the description is v1.

**As taught:** install the standalone `docker-compose` binary and run `docker-compose up`.

**Current:** the default is the plugin, invoked as `docker compose up`. Docker Desktop includes it, and Linux installations get it from the `docker-compose-plugin` package in Docker's repository. The hyphenated binary still works if it is installed, but it is not the default path.

```bash
docker compose version
# Docker Compose version v2.x
```

> ⚠️ Verify: On Linux, install the plugin from Docker's package repository. A distribution's `docker-compose` package may still be Compose v1, which is what the hyphenated command implies.

The rest of this document uses the current `docker compose` form. When the video says `docker-compose`, the two words are the same command.

---

## 5. What Does the File Look Like?

A Compose file is YAML. Structure comes from indentation, not braces. Two spaces per level is the convention, and tabs are not allowed. A key ends with a colon, a list item starts with a hyphen, and `#` starts a comment.

**As taught:** YAML is described as a subset of JSON.

**Current:** the relationship runs the other way. JSON is a subset of YAML, so every JSON document is valid YAML; YAML adds comments, anchors, and block syntax.

The file has four top-level keys in the course:

| Key | Purpose |
| --- | --- |
| `version` | Selected the file-format version |
| `services` | Defines the containers to build or run |
| `networks` | Declares the networks the services use |
| `volumes` | Declares the volumes the services use |

**As taught:** `version` is required, and the file is pinned to a 3.x release (`3.8` in the companion notebook, `3.7` in the narration).

**Current:** the top-level `version` property is obsolete. Compose validates against the most recent schema and prints a warning that the field is ignored. The same file works with the line removed.

A current skeleton looks like this:

```yaml
services:
  web:
    image: nginx

networks:
  front-tier:

volumes:
  data:
```

The default filename is `compose.yaml`, and `compose.yml` is also accepted. The legacy names `docker-compose.yaml` and `docker-compose.yml` still work, which is why the course uses `docker-compose.yml`. If more than one exists, Compose prefers `compose.yaml`.

**Indentation is the schema.** A service indented under the wrong key is a different file, and Compose rejects it before creating anything.

---

## 6. What Does the Demo Application Do?

The demo is a small Flask application backed by Redis. Each visit increments a counter in Redis, and the page returns the new count.

```bash
git clone https://github.com/nigelpoulton/counter-app.git
cd counter-app
```

| File | Role |
| --- | --- |
| `app.py` | Flask route; connects to Redis and increments `hits` |
| `requirements.txt` | `flask` and `redis` |
| `Dockerfile` | Builds the web image |
| `docker-compose.yml` | Defines both services and their resources |

The Dockerfile is short:

```dockerfile
FROM python:3.6-alpine
ADD . /code
WORKDIR /code
RUN pip install -r requirements.txt
CMD ["python", "app.py"]
```

The important line in `app.py` is the Redis host:

```python
cache = redis.Redis(host="redis", port=6379)
```

`redis` is not a hostname on the internet. It is the service name in the Compose file, and Docker's DNS resolves it to the Redis container.

The request handler calls `cache.incr("hits")` and formats the result into the page. The count lives in Redis, not in Flask, so it survives a restart of the web container as long as Redis keeps its data.

> ⚠️ Verify: `python:3.6-alpine` is past end of life; Python 3.6 reached it in December 2021. The demo still runs, but a rebuild should move to a supported Python tag and recheck the dependencies.

The repository uses `ADD` for the code copy. There is no archive or URL here, so `COPY` would do the same job with less surprise. The Flask server also runs with `debug=True`, which is a development setting, not a production one.

---

## 7. What Do the Top-Level `networks` and `volumes` Keys Mean?

They declare resources. They do not attach anything by themselves; a service opts in by name.

```yaml
networks:
  counter-net:

volumes:
  counter-vol:
```

The empty value is a null, which Compose reads as an empty configuration map. It is enough to create the object with the default driver.

| Declaration | Roughly equivalent to | Default driver |
| --- | --- | --- |
| `networks: counter-net:` | `docker network create counter-net` | `bridge` |
| `volumes: counter-vol:` | `docker volume create counter-vol` | `local` |

Compose does not run those exact commands, and it does not use those exact names. It prefixes both with the project name, so the network becomes `counter-app_counter-net` and the volume becomes `counter-app_counter-vol`.

The declaration is also where options go:

```yaml
networks:
  backend:
    internal: true

volumes:
  data:
    driver: local
```

**A service must reference a network or volume to use it.** Declaring it at the top level only makes it available. Section 16 uses `internal: true` to build a network with no route to the internet.

---

## 8. How Is the `redis` Service Defined?

The Redis service is the short one:

```yaml
services:
  redis:
    image: "redis:alpine"
    networks:
      - counter-net
```

| Key | Effect |
| --- | --- |
| `image` | Pulls `redis:alpine` if it is not present |
| `networks` | Attaches the container to `counter-net` |

There is no `build` because the image already exists. There is no `ports` because nothing outside the application needs to reach Redis. The web container reaches it by service name on the shared network.

**Publishing 6379 would expose the cache to the host and to anything that can reach the host.** The demo does not need that, and a database usually should not have it.

The course writes the network as a mapping (`networks: counter-net:`) in the companion file. The list form above is equivalent for a single network and is easier to extend.

`alpine` is a variant, not a version. The tag can move, so a reproducible deployment should pin a versioned tag or a digest.

---

## 9. How Is the `web-fe` Service Defined?

The web service is where most of the file lives:

```yaml
services:
  web-fe:
    build: .
    command: python app.py
    ports:
      - target: 5000
        published: 5000
    networks:
      - counter-net
    volumes:
      - type: volume
        source: counter-vol
        target: /code
```

| Key | `docker run` equivalent |
| --- | --- |
| `build: .` | `docker build -t <name> .` |
| `command: python app.py` | The command after the image name |
| `ports: target 5000, published 5000` | `-p 5000:5000` |
| `volumes: counter-vol:/code` | `-v counter-vol:/code` |
| `networks: counter-net` | `--network counter-net` |

**`build` replaces the image with a build.** The value is the build context, and `.` means the directory containing the Compose file. Compose finds the `Dockerfile` there, builds it, and tags the result for the project. A service can have `build`, `image`, or both; with both, `image` names the result.

**`command` overrides the image's `CMD`.** Here it repeats the `CMD` from the Dockerfile, so it changes nothing. It is still useful to show where a Compose-level command belongs.

**The named volume is initialized from the image, not from the host.** On first creation, Docker copies the image's `/code` directory into the empty `counter-vol`. On later runs the volume already has content, so rebuilding the image does not refresh it. If the application code changes, remove the volume or use a bind mount while developing.

The file has no `depends_on`. Compose may start both services at the same time, and the web container can reach Redis before Redis is listening. The application survives that race because `app.py` retries the connection five times before failing.

---

## 10. Ports and Volumes: When Do I Use the Long Form?

Both keys accept a short string or a long mapping. The course uses the long form for both, which makes each field explicit.

Ports:

| Form | Example | Meaning |
| --- | --- | --- |
| Short | `"5000:5000"` | Host port 5000 to container port 5000 |
| Short with address | `"127.0.0.1:5000:5000"` | Bind only to loopback |
| Long | `target: 5000`, `published: 5000` | The same mapping, one field per line |
| Long with protocol | `protocol: udp` | UDP instead of the default TCP |

Volumes:

| Form | Example | Meaning |
| --- | --- | --- |
| Short named volume | `counter-vol:/code` | The named volume at `/code` |
| Short bind mount | `./src:/code` | A host path at `/code` |
| Long volume | `type: volume`, `source`, `target` | The same, explicit |
| Long bind | `type: bind`, `source`, `target`, `read_only: true` | The same, explicit and read-only |

**Quote the short port form.** Some YAML parsers can read an unquoted `5000:5000` as a base-60 number instead of a string; the long form avoids the question.

For a bind mount, the source is a path on the host and the target is a path in the container. For a named volume, the source is a name declared under the top-level `volumes` key. The `:ro` suffix, or `read_only: true` in the long form, prevents the container from writing to the mount.

The long form is not more correct. It is more verbose, but it names each field and leaves room for options that the short form encodes as suffixes.

---

## 11. What Does `docker compose up` Actually Do?

`up` is the whole deployment in one command:

| Step | What happens |
| --- | --- |
| 1 | Parse and validate the file |
| 2 | Create the declared networks |
| 3 | Create the declared volumes |
| 4 | Build images with `build`, pull images with `image` |
| 5 | Create the containers |
| 6 | Start them |
| 7 | Attach to their logs |

The output shows the resources as they appear:

```text
[+] Running 4/4
 ✔ Network counter-app_counter-net  Created
 ✔ Volume "counter-app_counter-vol" Created
 ✔ Container counter-app-redis-1    Started
 ✔ Container counter-app-web-fe-1   Started
```

Open `http://localhost:5000` and refresh. The page increments the count because the request reaches Flask, Flask increments `hits` in Redis, and Redis returns the new value.

![VSCode with docker-compose.yml open beside terminal logs from counter-app-redis-1 and counter-app-web-fe-1, where Flask reports http://172.25.0.3:5000/ at 06:45:31](../notes/images/compose-01-compose-logs.png)

*Video frame at 06:45:31: the Compose file and the combined container logs - Redis ready and Flask serving on the container network at `http://172.25.0.3:5000/`.*

| Command | Effect |
| --- | --- |
| `docker compose up` | Run in the foreground with logs |
| `docker compose up -d` | Run in the background |
| `docker compose up --build` | Rebuild images before starting |
| `docker compose up --force-recreate` | Recreate containers even if unchanged |
| `docker compose logs -f` | Follow logs from all services |
| `docker compose ps` | List the containers and their ports |
| `docker compose top` | List the processes inside each container |

`up` is idempotent in the useful sense: resources that already exist are reused, and a service whose definition changed is recreated. It does not rebuild an image just because the source changed; `--build` does that.

**Compose validates the whole file before creating anything.** A YAML or schema error aborts the deployment. A container that fails at runtime is different: the other services keep running, `up` reports the failure, and the partial application is left in place. Compose does not roll back a failed start.

`docker compose config` parses the file and prints the resolved configuration without deploying it, which is the fastest way to catch an indentation mistake.

---

## 12. Why Are the Containers Named `counter-app_...`?

Compose groups every object under a **project name**. By default, the project name is the name of the directory containing the Compose file. The clone created `counter-app`, so the project is `counter-app`.

| Resource | Name in the course | Name in Compose v2 |
| --- | --- | --- |
| Web container | `counter-app_web-fe_1` | `counter-app-web-fe-1` |
| Redis container | `counter-app_redis_1` | `counter-app-redis-1` |
| Network | `counter-app_counter-net` | `counter-app_counter-net` |
| Volume | `counter-app_counter-vol` | `counter-app_counter-vol` |

**As taught:** containers are named `<project>_<service>_<index>`, with underscores.

**Current:** Compose v2 names containers `<project>-<service>-<index>`, with hyphens. Networks and volumes keep the underscore separator, which is why the output mixes `counter-app_counter-net` with `counter-app-redis-1`.

The prefix is not decoration. It is how Compose finds the resources that belong to this application when you run `ps`, `logs`, or `down`, and how two projects can use the same service name without colliding.

`container_name` overrides the generated name and removes the prefix:

```yaml
services:
  web-fe:
    container_name: web-fe
```

> ⚠️ Verify: A service with `container_name` cannot be scaled beyond one container. Compose rejects `--scale web-fe=2` because two containers cannot share one fixed name.

The project name can be changed without renaming the directory:

| Method | Example |
| --- | --- |
| Command-line flag | `docker compose -p test up` |
| Environment variable | `COMPOSE_PROJECT_NAME=test docker compose up` |
| Top-level key | `name: test` |
| Default | The directory name |

---

## 13. How Do Services Find Each Other by Name?

Docker runs an embedded DNS server for every user-defined network. A container on that network can resolve the names of the other containers attached to it. Compose registers each service name as an alias, so `redis` resolves to the Redis container without any configuration.

That is why this line works unchanged inside the container:

```python
cache = redis.Redis(host="redis", port=6379)
```

And it is why this works from the web container:

```bash
docker compose exec web-fe ping -c 3 redis
# PING redis (172.25.0.2): 56 data bytes
```

| Name | What it is | Stable across recreation? |
| --- | --- | --- |
| `web-fe`, `redis` | Compose service names, registered in DNS | Yes |
| `counter-app-web-fe-1` | Container name | Not if the project or replica changes |
| `172.25.0.x` | Container IP on the network | No |
| Container ID | Runtime identifier | No |

The hostname inside the container is the container ID, not the service name. The service name is a DNS alias, which is the part clients should use.

**Never hardcode the IP.** Docker assigns addresses from the network's subnet and changes them when a container is recreated. The service name is the stable contract.

If the image has no `ping`, use `getent hosts redis` or a small language-level lookup. Minimal images often omit the network tools you expect.

---

## 14. How Do I Run a Command Inside a Service?

`docker compose exec` takes the service name, finds the running container, and starts a process inside it:

```bash
docker compose exec web-fe sh
/code # ip address show
/code # ping -c 3 redis
/code # exit

docker compose exec redis sh
/data # redis-cli
127.0.0.1:6379> get hits
"3"
```

The service name is enough. There is no container ID to look up, and no project prefix to remember.

| Command | Target | Container |
| --- | --- | --- |
| `docker exec -it counter-app-web-fe-1 sh` | Container name or ID | Must already be running |
| `docker compose exec web-fe sh` | Service name | Must already be running |
| `docker compose run --rm web-fe sh` | Service name | Creates a new one-off container |

Use `sh` for the Alpine-based images in this demo. `bash` exists in the Debian-based images but not in `python:3.6-alpine` or `redis:alpine`.

`exec` adds a process to the running container. `run` starts a separate container with the same service definition, which is the right tool for a migration or a one-off script.

---

## 15. What Does `docker compose down` Remove, and What Does It Keep?

`down` is the inverse of `up` for containers and networks. It does not clean up everything.

| Command | Containers | Networks | Named volumes | Images |
| --- | --- | --- | --- | --- |
| `docker compose stop` | Kept, stopped | Kept | Kept | Kept |
| `docker compose rm` | Removed | Kept | Kept | Kept |
| `docker compose down` | Removed | Removed | Kept | Kept |
| `docker compose down -v` | Removed | Removed | Removed | Kept |
| `docker compose down --rmi all` | Removed | Removed | Kept | Removed |

The extra flags matter:

| Flag | Effect |
| --- | --- |
| `-v`, `--volumes` | Remove named volumes declared in the file and anonymous volumes attached to containers |
| `--rmi all` | Remove all images used by the services |
| `--rmi local` | Remove only images without a custom tag |
| `--remove-orphans` | Remove containers for services no longer in the file |

**Images and named volumes are expensive to recreate, so Compose keeps them by default.** A rebuild should not have to pull the base image again, and a database should not lose its files because someone stopped the app.

> ⚠️ Verify: The volume in this file is mounted at `/code` on `web-fe`, so it preserves the application code, not the counter. Redis writes its snapshot to `/data`, which has no volume here; `down` deletes the Redis container and the count resets. Add a named volume at `/data` for Redis if the count must survive.

The lifecycle commands are worth keeping straight:

| Command | Use |
| --- | --- |
| `docker compose ps` | List the containers in the app |
| `docker compose top` | List the processes inside them |
| `docker compose stop` | Stop without deleting |
| `docker compose restart` | Restart the stopped containers |
| `docker compose rm` | Delete stopped containers |
| `docker compose down` | Stop and delete containers and networks |

---

## 16. How Do I Keep the Cache Off the Internet?

Every service on the default Compose network can reach every other service and, through the host's bridge, the internet. The web front end needs that. The cache does not.

The fix is a second network with no external route:

```yaml
services:
  web-fe:
    build: .
    command: python app.py
    ports:
      - target: 5000
        published: 5000
    networks:
      - frontend-net
      - backend-net
    volumes:
      - type: volume
        source: counter-vol
        target: /code

  redis:
    image: "redis:alpine"
    networks:
      - backend-net

networks:
  frontend-net:
  backend-net:
    internal: true

volumes:
  counter-vol:
```

`internal: true` creates the network without a default gateway. Containers on it can still resolve each other and exchange traffic; they cannot reach the outside world.

`frontend-net` is the original `counter-net` under a clearer name; `backend-net` is the new internal one.

| Service | `frontend-net` | `backend-net` | Internet | Host port |
| --- | --- | --- | --- | --- |
| `web-fe` | Yes | Yes | Yes, through `frontend-net` | 5000 |
| `redis` | No | Yes | No | None |

The test is direct:

```bash
docker compose up -d

docker compose exec web-fe ping -c 3 google.com
# replies

docker compose exec redis ping -c 3 google.com
# fails: no route or bad address

docker compose exec web-fe ping -c 3 redis
# still replies, over backend-net
```

The browser still works, because `web-fe` keeps its published port and its route out. Redis keeps the counter, but only the web service can reach it.

The resource names show the project prefix again: `counter-app_frontend-net`, `counter-app_backend-net`, and `counter-app_counter-vol`.

**This is segmentation, not authentication.** A compromised web container is on both networks and can still reach Redis. The internal network limits what the cache can initiate, not what a trusted peer can do.

---

## 17. Where Does Compose Stop?

Compose manages one application on one Docker host. That is enough for development, CI, and a small production deployment. It is not orchestration.

| Compose | An orchestrator |
| --- | --- |
| One host | Many hosts |
| One container per service by default | Replicas scheduled across nodes |
| Manual `--scale` | Declarative replica count |
| No rescheduling after a node fails | Reschedules failed tasks |
| No rolling update strategy | Controlled rollout and rollback |
| Local volumes | Shared or networked storage |
| `docker compose up` | `docker stack deploy` or `kubectl apply` |

The course is explicit about the limit: as the application grows from a few containers to tens, hundreds, or thousands, one Docker host cannot carry it. The services have to be distributed across more than one host.

That is the next chapter. Swarm keeps the same vocabulary — services, networks, volumes — and adds a scheduler that places them across a cluster. A stack file is close to a Compose file, with a `deploy` section, and a local `build` is ignored.

**Compose is not "not for production"; it is not for multi-host production.** A single-host application can run under Compose indefinitely. The moment the requirement is "survive a host failure" or "spread across machines", Compose is the wrong tool.

---

## Related

- **[Image Registries](../docker/14-image-registries.md)** - the image a stack pulls instead of building
- **[Docker Networking](../docker/10-networking.md)** - bridge networks, DNS, and why service names resolve
- **[Storage](../docker/11-storage.md)** - named volumes and bind mounts
- **[Containerizing an Application](../docker/12-containerizing-an-application.md)** - the Dockerfile Compose builds
- **[Docker Swarm track](../swarm/README.md)** - the next step, across multiple hosts
- **[Docker Compose track](README.md)** - the track index

## 📌 Summary

- An application is a set of services; a service is one or more identical containers plus their network, storage, and configuration.
- A monolith puts every service in one deployable; microservices split them so each can scale and fail independently.
- Running many containers with individual `docker run` commands does not scale as a practice, even when it works.
- Compose is a declarative file plus a CLI that creates networks, volumes, images, and containers in one command.
- Compose began as Fig from Orchard; Docker acquired it and renamed it.
- Compose is a client of the Docker API, not part of the runtime.
- Compose v2 is a Go plugin invoked as `docker compose`; the Python v1 implementation is retired.
- A Compose file is YAML: indentation is structure, and `#` starts a comment.
- The top-level keys are `services`, `networks`, and `volumes`; the old `version` key is obsolete and ignored.
- `services` defines what runs; `networks` and `volumes` declare the resources those services can use.
- `build` supplies the build context and Dockerfile; `image` pulls a ready image.
- `ports` maps a host port to a container port; `volumes` mounts a named volume or a host path.
- The long port and volume forms are explicit versions of the short strings, not a different mechanism.
- `docker compose up` validates, creates, builds, pulls, and starts; `-d` detaches and `--build` rebuilds.
- The project name comes from the folder and prefixes containers, networks, and volumes.
- Compose v2 names containers with hyphens; networks and volumes keep underscores.
- Services on the same network resolve each other by service name through Docker's embedded DNS.
- `docker compose exec` runs a command in a running service by name; `docker compose run` starts a new one-off container.
- `docker compose down` removes containers and networks but keeps images and named volumes; `-v` and `--rmi` extend it.
- `internal: true` creates a network with no internet route, which is how a cache is kept off the public side.
- Compose runs on one host; Swarm and Kubernetes are the multi-host answer.
