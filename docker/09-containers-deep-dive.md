---
title: Containers Deep Dive
aliases:
  - Container lifecycle commands
  - docker stop and restart policies
track: docker
session: "02:48:28 - 03:03:40"
source: Docker and Kubernetes course (Arabic)
tags:
  - docker
  - containers
  - lifecycle
  - signals
  - ports
---

# Containers Deep Dive

[Docker track](README.md) · **Previous:** [Docker in VSCode](08-docker-in-vscode.md) · **Next:** [Networking](10-networking.md)

## 1. What Is a Container, in One Line?

The recap that opens the chapter is the cleanest statement of the model so far:

| VM world | Container world |
| --- | --- |
| VM template | Image |
| Running VM | Container |

**The container is the runtime of the image.** The image is closed and read-only; the container is what happens when that closed thing is started.

The chain of commands is the same one from session 05, restated:

1. `docker image pull` - get the layers.
2. `docker container create` - make the object.
3. `docker container start` - run the entry process.

`docker run` does all three, and skips the pull when the image is already present.

---

## 2. What Is the Command After the Image Name?

It is the application that becomes PID 1.

```bash
docker container run -it <image> <command>
```

| Command | What you get |
| --- | --- |
| `bash` | A shell, and the container is alive as long as the shell is |
| `sh` | The same, where bash is not installed |
| `python3` | The interpreter, interactive if `-it` is given |
| `nginx` | A web server in the foreground |
| *(omitted)* | Whatever the image declares as its default |

This is why the command decides the container's life: PID 1 exits, the container is over. A container running `bash` is a container whose application is a shell.

> ⚠️ Verify: The command on the `run` line overrides the image's `CMD`. It does **not** override `ENTRYPOINT`, which is prepended. `docker image inspect` shows both.

---

## 3. Why Do Some `run` Commands Have No Command?

Because the image already declares one.

| Image | Default behaviour |
| --- | --- |
| `nginx` | Starts the server in the foreground |
| `python` | Starts `python3`, interactive when `-it` is used |
| `ubuntu` | Starts a shell, which is why an Ubuntu container sits at a prompt |
| `mcr.microsoft.com/mssql/server` | Starts SQL Server |

So `docker run -it ubuntu` and `docker run -it ubuntu bash` look the same in practice, but only one of them is explicit. The instructor points forward to the containerization chapter, where the default command becomes something you write rather than inherit.

---

## 4. What Does `docker stop` Actually Do to the Process?

It is a two-stage signal, not a kill.

1. Docker sends **SIGTERM** to PID 1.
2. It waits 10 seconds - the default timeout.
3. If the process is still alive, it sends **SIGKILL**.

| Signal | Number | Can the process catch it? | Exit code you will see |
| --- | --- | --- | --- |
| `SIGTERM` | 15 | Yes, and should shut down cleanly | 143 = 128 + 15 |
| `SIGKILL` | 9 | No, the kernel terminates it | 137 = 128 + 9 |

The timeout is adjustable:

```bash
docker container stop -t 30 <container>
```

Two consequences worth knowing:

- **A shell as PID 1 does not forward signals** unless you `exec` the real process or use `--init`. The shell gets SIGTERM and may exit while its children keep running until the runtime kills the whole cgroup - a slow stop, or a corrupt database.
- **The 10 seconds are wasted** on every stop when the application ignores SIGTERM. That adds up in orchestrated systems.

> ⚠️ Verify: The exact behaviour with child processes depends on PID 1. The runtime kills everything left in the container's cgroup after the grace period, so no process survives a stop - but the shutdown order is not guaranteed without an init.

---

## 5. How Do Restart Policies Behave?

A restart policy answers: what happens when PID 1 exits?

```bash
docker container run --restart unless-stopped -d nginx
```

| Policy | Behaviour |
| --- | --- |
| `no` | Never restart (default) |
| `on-failure[:max]` | Restart only on a non-zero exit, optionally at most N times |
| `always` | Always restart, including after the daemon or host restarts |
| `unless-stopped` | Like `always`, but not if you stopped it yourself |

The policy is evaluated against the container's exit, not against the host's health. A container whose entry process crashes immediately will restart-loop, and the loop is visible in `docker container ls` as a status that keeps resetting.

That is the failure mode to watch for: **a restart policy turns a broken command into an infinite loop.**

---

## 6. How Do I Publish a Service?

The `nginx` example, with the parts named:

```bash
docker container run -d --name web-server -p 80:80 nginx
```

| Flag | Effect |
| --- | --- |
| `-d` | Detached: the server runs in the background |
| `--name web-server` | A predictable name instead of a random one |
| `-p 80:80` | Host port 80 → container port 80 |

Browsing `http://localhost` returns the nginx welcome page. The page is generated **inside the container**; the only reason the host can see it is the port mapping. Nothing was installed on the host.

| Mapping | Host port | Container port |
| --- | --- | --- |
| `-p 80:80` | 80 | 80 |
| `-p 8080:80` | 8080 | 80 |
| `-p 127.0.0.1:8080:80` | local only | 80 |

The left side is the host, the right side is the container. Reversing them is the most common mistake with this flag.

---

## 7. Why Is `-p` Not Always the Right Answer?

The instructor flags a limitation here, briefly and somewhat loosely: mapping ports one by one does not scale past a handful of containers.

The reasons, stated plainly:

- **Ports are a host resource.** Two containers cannot publish the same host port, so the second `-p 80:80` fails.
- **Mapping is manual bookkeeping.** Every service needs a host port you have to remember and keep unique.
- **Containers are isolated by default.** Without a mapping, a container cannot be reached from the host at all, and two containers cannot reach each other by name.

That last point is the real subject of the next chapter: Docker gives containers their own network namespace, and connecting them is a separate problem from publishing them.

> ⚠️ Verify: The transcript's passage around 02:56:52 is garbled and appears to say that host-based mapping is "not the best way" without completing the alternative. The limitations above are the standard ones; the networking chapter covers named networks and container-to-container DNS.

---

## 8. How Do I Run SQL Server in a Container?

This is the chapter's real-world demo: a database, configured entirely by environment variables.

```bash
docker container run -d \
  -e "ACCEPT_EULA=Y" \
  -e "MSSQL_SA_PASSWORD=YourStrong!Passw0rd" \
  -p 1433:1433 \
  mcr.microsoft.com/mssql/server:2019-latest
```

Reading the command:

| Part | Meaning |
| --- | --- |
| `mcr.microsoft.com` | The registry - Microsoft Container Registry |
| `mssql/server` | The repository |
| `2019-latest` | The tag |
| `-e ACCEPT_EULA=Y` | Accepts the licence, without which the container exits |
| `-e MSSQL_SA_PASSWORD=...` | Sets the `sa` password |
| `-p 1433:1433` | SQL Server's port, published to the host |

The image is not from Docker Hub. `mcr.microsoft.com` is Microsoft's own registry, and `docker pull` works the same way against it - the registry prefix in the image name is what routes the request.

![VSCode SQL Server sidebar connected to master beside terminal output pulling mcr.microsoft.com/mssql/server:2019-latest at 03:01:43](../notes/images/docker-09-sql-server-container.png)

*Video frame at 03:01:43: the SQL Server extension connects to `master` while the terminal pulls and starts `mcr.microsoft.com/mssql/server:2019-latest`.*

With the container running, a SQL client connects to `localhost,1433` with `sa` and the password. The instructor uses the SQL Server extension for VSCode: server `localhost`, database `master`, SQL login, then creates a database from there. The database is real, and it lives inside the container.

> ⚠️ Verify: The environment variable was `SA_PASSWORD` in the 2019 images and became `MSSQL_SA_PASSWORD` from SQL Server 2022. The password must meet SQL Server's complexity rules or the container exits at startup. Check the image's documentation for the tag you run.

---

## 9. Can I Remove an Image That a Container Uses?

Normally no: the image is in use, and Docker refuses.

```bash
docker image rm -f <image>
```

The `-f` skips the check. The tag is removed even though a container still references it, which means the image no longer appears in `docker image ls` while the container keeps running from the layers it already unpacked.

That is a useful escape hatch and a bad habit in equal measure: the running container is now running from something the engine no longer tracks as an image, and `docker image prune` will not clean it until the container is gone.

> ⚠️ Verify: Newer engines refuse `-f` when the image is used by a **running** container and succeed when the container is stopped. The exact behaviour has changed across versions; treat `-f` as "may or may not work" and remove the container first.

---

## Related

- **[Container = Application](05-container-is-application.md)** - the PID 1 rule these commands exercise
- **[Images Deep Dive](07-images-deep-dive.md)** - registries, tags, and the MSSQL image name decoded
- **[Docker in VSCode](08-docker-in-vscode.md)** - the GUI versions of stop, start, and attach
- **[Docker track index](README.md)** - all sessions in order

## 📌 Summary

- A container is the runtime of an image; the image is the template.
- The command after the image name becomes PID 1 and decides the container's lifetime.
- Omitting the command uses the image's default, which is why `ubuntu` drops you into a shell.
- `docker stop` sends SIGTERM, waits 10 seconds, then SIGKILL; exit 143 means the first, 137 the second.
- A shell as PID 1 does not forward signals, so shutdown needs `exec` or `--init`.
- Restart policies are `no`, `on-failure`, `always`, and `unless-stopped`.
- A restart policy on a broken command produces an infinite restart loop.
- `-p host:container` publishes a port; nothing is reachable without it.
- Host ports do not scale past a few containers, which is why networking is next.
- Images from other registries work the same way: the registry prefix in the name routes the pull.
- SQL Server is configured by environment variables, including the EULA acceptance that decides whether it starts at all.
- `docker image rm -f` forces removal even when a container references the image.
