---
title: Networking
aliases:
  - Docker networking
  - Bridge, host, none
track: docker
session: "03:03:40 - 03:47:31"
source: Docker and Kubernetes course (Arabic)
tags:
  - docker
  - networking
  - bridge
  - dns
  - containers
---

# Networking

[Docker track](README.md) · **Previous:** [Containers Deep Dive](09-containers-deep-dive.md) · **Next:** [Storage](11-storage.md)

## 1. How Can the Host Interact With an Isolated Container?

The previous chapter ended with isolation as the point: a container talks to nothing.

That is true by default, and yet everything so far involved interacting with one. The chapter opens by listing the channels:

| Channel | Mechanism | Direction |
| --- | --- | --- |
| Terminal | `-it`, attached stdio | Host → container |
| Files | `docker cp` | Both ways |
| Ports | `-p host:container` | Host → container service |
| Network | Shared or user-defined networks | Container ↔ container |

Each one is a deliberate hole in the isolation, and each has a cost. The chapter works through them in that order and shows why the first three are not enough.

---

## 2. How Do I Copy Files Into and Out of a Container?

`docker cp` works like `cp`, with a container in place of a path.

```bash
docker cp file1.py <container-id>:/tmp/file1.py
docker cp <container-id>:/tmp/out.txt .
```

The demo: a small Python script on the host prints a line, is copied into the container, then executed there with `python /tmp/file1.py`.

It works, and it stops working the moment you iterate. Change the script, and the container still runs the old copy; you have to `cp` again before every run.

| | `docker cp` | Bind mount |
| --- | --- | --- |
| Copy on change | Manual, every time | Automatic |
| Direction | Both ways | Host → container |
| Works on stopped container | Yes | Mounted at start |
| Good for | One-off files, debugging, extracting output | Development |

So `docker cp` is a tool, not a workflow. The instructor says as much and defers the real answer to the storage chapter.

> ⚠️ Verify: `docker cp` does copy into stopped containers, and it bypasses the image entirely - the file lands in the container's writable layer. It cannot write into a volume's mount point if the container is stopped and the volume is in use by another container.

---

## 3. What Does `-p` Publish, Exactly?

```bash
docker container run -d --name web -p 8000:80 nginx
```

| Side | Meaning | Who decides |
| --- | --- | --- |
| Left (`8000`) | Host port | You |
| Right (`80`) | Container port | The image |

The container port is fixed by what the service listens on inside - nginx on 80, SQL Server on 1433. The host port is your choice, and it must be free.

`docker container inspect` shows the result under `HostConfig.PortBindings` and `NetworkSettings.Ports`:

```
"80/tcp": [ { "HostIp": "", "HostPort": "8000" } ]
```

Two facts that explain most port confusion:

- **Publishing works through NAT.** The container has its own address on a bridge; Docker forwards traffic from the host port to it.
- **Only the host port is exposed.** The container's internal port is meaningless outside its network unless something maps it.

---

## 4. Why Is Port Mapping Not Enough Between Containers?

Because it solves a different problem.

`-p` connects *the host* to *one service in one container*. It does not help when one container needs to call another, which is the normal shape of an application: a web tier talking to an API, an API talking to a database.

Doing that with ports means:

- Every service needs a host port.
- Services reach each other through the host's address, which is not how they are deployed.
- The host becomes the message bus, which is exactly what containers were meant to avoid.

So the chapter switches from "how do I reach in" to "how do containers reach each other".

---

## 5. Can Containers Resolve Each Other by Name?

This is the demo that motivates the rest of the chapter.

Two containers: nginx named `web`, and a shell container named `client`. Inside `client`:

```bash
curl http://172.17.0.2      # works: the nginx page
curl http://web             # fails: could not resolve host
```

**On the default bridge, containers can reach each other by IP but not by name.** The IP works because they are on the same bridge; the name fails because the default bridge has no DNS.

The workaround the instructor shows is `/etc/hosts`:

```bash
docker container run -it --add-host web:172.17.0.2 centos bash
```

`--add-host` writes an entry into the container's `/etc/hosts`, so `curl http://web` now resolves. You can also edit the file by hand from inside.

It is a good demonstration of what is missing and a bad solution in practice: the IP changes when a container is recreated, so the entry goes stale immediately.

> ⚠️ Verify: Name resolution was later added to the default bridge in some form via `--link`, which is deprecated. The rule that still holds: **user-defined networks have embedded DNS; the default bridge does not.**

---

## 6. What Are the Three Default Networks?

```bash
docker network ls
```

| Network | Driver | Behaviour |
| --- | --- | --- |
| `bridge` | bridge | Default. Containers get an address, can reach each other by IP, and reach the internet through NAT |
| `host` | host | No isolation: the container uses the host's network stack |
| `none` | null | Loopback only. No address, no routes, no internet |

A container attaches to `bridge` unless you say otherwise. `none` is what "isolated" actually looks like, and it is used for batch jobs that must not be reachable at all.

The analogy the instructor keeps using: this is the VM world again. A VM with no virtual switch attached has only a loopback adapter. `none` is that VM.

---

## 7. What Does the Default Bridge Look Like on the Host?

The bridge is a real network device on the host, and it is visible.

```bash
ip addr          # inside a container: loopback + eth0
ip link show     # on the host: docker0 + one veth per container
```

| Device | Where | Address |
| --- | --- | --- |
| `docker0` | Host | `172.17.0.1` - the gateway for containers |
| `eth0` inside a container | Container | `172.17.0.x` |
| `veth...` pair | Host | One end per container, the other end inside its namespace |
| Physical NIC | Host | `192.168.x.x` or whatever the LAN gives |

The host therefore has two relevant addresses: its LAN address and `172.17.0.1`. Containers see only the second, plus their own.

Each new container adds a `veth` pair on the host. That is why the host's interface list grows with the container count, and why `ip link` is the quickest way to see how many are running.

---

## 8. What Does `--network host` Do?

It removes the network isolation entirely.

```bash
docker container run -d --network host nginx
```

| Without `host` | With `host` |
| --- | --- |
| Own IP, own interfaces | The host's interfaces, directly |
| Hostname is the container ID | Hostname is the host's hostname |
| Requires `-p` to be reachable | Listens directly on host ports |

The container's `ifconfig` now shows the host's adapters and addresses, including the LAN address. Nothing is mapped, because nothing needs to be - the process is bound to the host's ports as if it had been started there.

![VSCode terminal running ifconfig in a host-network container, showing docker0 at 172.17.0.1 and enp0s3 at 192.168.1.128 at 03:28:21](../notes/images/docker-10-host-network-ifconfig.png)

*Video frame at 03:28:21: a `--network host` container named `alp4` reports the host name `apollo` and shows `docker0` (172.17.0.1) and `enp0s3` (192.168.1.128).*

That is powerful and rarely correct:

- Two containers cannot both bind port 80.
- There is no isolation left, which was the point of the container.
- It is a Linux feature; Docker Desktop on macOS and Windows runs containers in a VM, so "host" means the VM.

The instructor's verdict is the right one: a special case, useful for a network tool that needs to see raw traffic, not for applications.

> ⚠️ Verify: Host networking on Docker Desktop has only been supported since fairly recent versions, and it still refers to the Linux VM. On Linux it works as described.

---

## 9. Which Network Drivers Exist?

A network is a driver plus a configuration; the driver decides the plumbing.

| Driver | Scope | What it does |
| --- | --- | --- |
| `bridge` | Single host | Virtual switch, NAT to the outside |
| `host` | Single host | No namespace for networking |
| `none` | Single host | No connectivity |
| `overlay` | Multi-host | Spans hosts in a Swarm cluster |
| `macvlan` | Single host | Container gets its own MAC on the physical LAN |

`bridge` is the one that matters for everything in this track. `overlay` is the one Swarm and Kubernetes build on. `macvlan` is for cases where something outside Docker must see the container as a physical device - it needs promiscuous mode on the host NIC, and it gives up NAT.

---

## 10. How Do I Create a Network and Attach Containers?

The fix for the missing DNS is a user-defined bridge.

```bash
docker network create --subnet 10.0.0.0/16 mynet1
docker network create mynet2
```

| Flag | Effect |
| --- | --- |
| `--subnet` | Chooses the address range; omit it and Docker picks from its pool |
| (default driver) | `bridge`, which is why the flag can be left out |

Attach containers at run time or afterwards:

```bash
docker container run -d --name alp1 --network mynet1 alpine sleep 1000
docker network connect mynet2 alp2
docker network disconnect bridge alp2
```

What changes:

- Containers on the same user-defined network **resolve each other by name** - Docker runs an embedded DNS server for that network.
- A container can be attached to several networks, and gets one interface per network.
- Disconnecting from `bridge` does not stop the container; it just removes that address.

That name resolution is the whole reason to create a network. It is what `-p` and `/etc/hosts` were standing in for.

---

## 11. How Do I Keep a Network Off the Internet?

```bash
docker network create --internal mynet3
```

`--internal` creates the bridge and the DNS, and removes the route to the outside.

| Behaviour | Normal user-defined | `--internal` |
| --- | --- | --- |
| Container ↔ container by name | Yes | Yes |
| Container → internet | Yes, through NAT | No |
| Host → container | Through published ports | Still through published ports |

Inside the demo, `ping` between two containers on the internal network succeeds, and `ping 8.8.8.8` fails. That is exactly the isolation people expect from a private network, and it is one flag.

---

## 12. Why Do Two Bridge Networks Not Talk to Each Other?

Because each bridge is a separate switch.

| | Same network | Different networks |
| --- | --- | --- |
| Ping by IP | Works | Fails |
| Ping by name | Works | Fails |
| Internet | Works (NAT) | Works (NAT) |
| Fix | - | Attach a container to both, or route between them |

A container attached to two networks becomes the only path between them - which is a router, with all the routing and firewall questions a router brings. The demo does this by connecting one container to both networks, and the connection works because that container has an interface on each.

The practical point: **the network boundary is a real boundary**, not a naming convention. Two bridges are two broadcast domains, even when they live on the same host.

---

## 13. What Does This Mean for Container Design?

The chapter closes with a design statement that leads into storage.

**A container should be stateless.** It performs one function, it exits, and it is replaceable.

| Property | Consequence |
| --- | --- |
| Immutable | You do not patch a running container; you replace it |
| Stateless | Nothing that matters is written to its own filesystem |
| Disposable | Deleting it loses nothing you need |

That is why storage is the next topic: anything that must survive belongs outside the container, in a volume with a lifetime independent of it.

The instructor puts it plainly - storage attached to a container lives as long as the container, and dies when the container is removed. Everything the next chapter does is about breaking that link.

---

## Related

- **[Containers Deep Dive](09-containers-deep-dive.md)** - port publishing and the isolation this chapter opens up
- **[Images Deep Dive](07-images-deep-dive.md)** - the `172.17.x.x` address seen in the Hadoop demo
- **[Docker track index](README.md)** - all sessions in order

## 📌 Summary

- Isolation is the default; `-it`, `docker cp`, `-p`, and networks are deliberate holes in it.
- `docker cp` moves files into a container's writable layer, which is fine for one-off transfers and useless for iteration.
- `-p host:container` publishes one service to the host through NAT.
- Port mapping does not solve container-to-container communication.
- On the default bridge, containers reach each other by IP but not by name.
- The default networks are `bridge`, `host`, and `none`.
- `docker0` at `172.17.0.1` is the container gateway, and each container adds a `veth` pair on the host.
- `--network host` shares the host's stack: no isolation, no port mapping, and it means the VM on macOS and Windows.
- The main drivers are bridge, host, none, overlay, and macvlan.
- User-defined bridge networks provide DNS, so containers resolve each other by name.
- `docker network connect` and `disconnect` move a container between networks without recreating it.
- `--internal` keeps a network off the internet while leaving container-to-container traffic intact.
- Separate bridges are separate switches; only a container attached to both can cross.
- Containers should be stateless and disposable, which is why storage comes next.
