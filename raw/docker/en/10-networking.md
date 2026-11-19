# English Transcript - Networking

Session: 03:03:40 to 03:47:31
Source: machine transcription of Egyptian colloquial Arabic, translated to English.
Note: `[unclear]` marks places where the transcription itself was unintelligible. Commands spoken aloud were reconstructed from context, not read back verbatim.

---

**[03:03:40]** Now networking and storage in containers, but first a small thing with them.

**[03:03:48]** The original idea of containers is an isolated application: no container talks to another container, and none talks to the host.

**[03:03:58]** Yet we saw that we could interact from the host to the container when we used `-it` — the interactive mode and the TTY.

**[03:04:08]** Because we were on the container's terminal, on its standard input and standard output. That was one form of interaction between the host and the container.

**[03:04:19]** Are there other forms? Yes, there are other forms.

**[03:04:21]** Here is an example.

**[03:05:30]** [unclear: showing a container and the working directory]

**[03:05:39]** Say I want to write a Python script — naturally, inside a container.

**[03:05:46]** I will write it inside a container, because the container is very small and has no graphical interface.

**[03:06:30]** I write a line of code, for example: print "Hello from python container".

**[03:06:39]** I save the file — it is in the `docker-work` directory — and I want to move it into the container and execute it.

**[03:06:51]** So I use a command, a switch: `docker container cp`. It is roughly the same as `cp`.

**[03:07:30]** [unclear: reading the container ID]

**[03:07:40]** Then I write the directory where the file should go.

**[03:07:44]** The destination, for example `/tmp/file1.py`.

**[03:07:50]** That is the copy complete.

**[03:07:55]** I execute it, so the file moves inside the container.

**[03:08:00]** Then I go back to the container's terminal and run the same command again — now the file exists in `/tmp`, so I can execute it with `python /tmp/file1.py`.

**[03:08:31]** It runs the file, and it prints "hello".

**[03:08:38]** That works with no problem — unless you want to start modifying the file and see the result of the modification.

**[03:08:44]** If I change the file, then save it and execute it again, I will not see the modification.

**[03:08:55]** Because that means I need to run `docker container cp` again, copy the new file into the container, and execute it again.

**[03:09:05]** This way solves a problem, and it is one of the options, but it is not the best way.

**[03:09:11]** We need a better way: the container working with volumes, or storage.

**[03:09:16]** This is a form of communication — we saw the network, the container, `-it`, and `-p`.

**[03:09:37]** Now the port from the container to the host: the container has a service running, listening on a port inside it.

**[03:09:50]** The service listens on a port inside the container, for example port 80, because it exposed port 80.

**[03:09:58]** So we mapped 80 to 80.

**[03:10:03]** The left side is the port on the host, the right side is the port opened inside the container.

**[03:10:12]** The right side you do not control: it depends on which container you have and which port the application listens on.

**[03:10:16]** You control it when you build the image and expose that port.

**[03:10:20]** What you control is the host side — the port on the host.

**[03:10:26]** So I need to make sure the host accepts it. There might be another service on the host — a web server — so make sure nothing conflicts.

**[03:10:34]** Make sure you map the host port to the port inside the container.

**[03:10:40]** Let us change the mapping and use the host on 8000.

**[03:10:49]** Then I open it to see the container's interaction.

**[03:11:25]** It opens nginx and the page for me.

**[03:11:34]** From the inspect you can confirm this: I am talking about inspecting the container.

**[03:11:39]** I have this container — nginx — and I can inspect it.

**[03:11:44]** In the inspect you find the port bindings: port 80 in the container, and the host port 8000.

**[03:12:01]** This works, but it is not the best way, because we can connect services and containers this way, and this is a workaround — like `docker cp` for files.

**[03:12:19]** We need a container-to-container connection, between Docker containers, not only between the host and a container.

**[03:12:28]** If I stop this container and remove all containers, and I want to do the same thing with nginx but see it from another container — not from the host.

**[03:12:45]** Consider nginx as any web service, and container 2 as a client.

**[03:12:53]** So: `docker container run` in detached mode, with a name. `--name` lets me give the container a sensible name instead of the strange random one.

**[03:13:21]** I will name it `web`, with the nginx image.

**[03:13:33]** The container is created with the name `web`.

**[03:13:41]** From inside this container you can also know the IP the container took.

**[03:13:53]** If I inspect it and go to the network settings, I find the IP address — 172.17...

**[03:14:12]** Let me create another container, any image — just a base image.

**[03:14:22]** With `-it` and a name, for example `client`, with a CentOS container.

**[03:14:36]** Let us see this with `-it`, to get a shell in CentOS.

**[03:14:46]** It downloads the CentOS image — it should not be too big.

**[03:14:56]** I enter the containers and write the container name.

**[03:15:18]** It is running.

**[03:15:23]** Here it gives me an error: could not resolve.

**[03:15:28]** It cannot see the container by name.

**[03:15:32]** But it can see the IP.

**[03:15:39]** So the containers running on the same host see each other.

**[03:15:45]** They see each other by name... [unclear: correcting himself — by IP, not by name].

**[03:15:49]** So `curl http://172.17.0.2` — and the response comes from nginx: "Welcome to nginx". I can see the container from the other container, the web from the client, through the IP.

**[03:16:08]** We want a solution for the problem: resolving the name to the IP.

**[03:16:21]** One temporary solution: when I create the container I can add a switch called `--add-host`.

**[03:16:36]** What it does is add to the container's `/etc/hosts` file an entry for the container's name and its IP address.

**[03:16:48]** I could do this manually from inside the container: write `web` and its IP address 172.17.0.2.

**[03:17:04]** [unclear: the demo of `--add-host`]

**[03:17:50]** The container can see it by IP.

**[03:17:56]** But instead of temporary solutions, let us see how to solve it properly with the network concept.

**[03:18:08]** Let us talk a little more about Docker networking in general.

**[03:18:18]** Docker networking covers everything you want to do with networking in Docker.

**[03:18:31]** Whenever you create a container, it is completely isolated, with its own network stack.

**[03:18:45]** As always, the best way to understand any feature in containers is to compare it with the virtual machine.

**[03:18:57]** If you have a virtual machine — VMware, VirtualBox, Hyper-V — you find the same technology inside: a virtual network switch.

**[03:19:14]** By default VMware creates a virtual switch, an adapter on the host.

**[03:19:23]** Then when you create a virtual machine, it gives you an option to connect that VM to the virtual switch.

**[03:19:32]** So the container in Docker is connected to a switch that Docker creates.

**[03:19:47]** Docker has three networks by default.

**[03:19:50]** Docker uses three networks... [unclear].

**[03:20:01]** We have four networks you can create.

**[03:20:07]** There is the bridge and host and none.

**[03:20:10]** The default network is bridge.

**[03:20:13]** The `none` network: any container you create and attach to the network called `none` cannot reach anything — no host communication.

**[03:20:25]** We also have bridge, which is the default network for any container created without specifying a network.

**[03:21:02]** The Docker 0 interface is the default bridge.

**[03:21:08]** If I type `ip address`, look at the IP addresses.

**[03:21:16]** Inside the container, you will find by default the loopback, the loopback address, and the IP address it took from the network — 192.168.1.128, the physical IP of the machine, and then Docker 0, which took 172.17.0.1.

**[03:21:43]** So every time you create a container on the bridge network by default, it takes an IP address of 172.17.0.x.

**[03:21:52]** If you did not say you want the container connected to a specific network, it takes an address in 172.17.

**[03:22:03]** That is the Docker host.

**[03:22:06]** Now, if I create a container with `-d -it` — running in the background — from Alpine, to get the default network commands like `ifconfig` and `ping`, and name it `alp1`.

**[03:22:44]** The image is already present.

**[03:22:50]** You find `alp1` connected to the bridge network.

**[03:22:54]** To confirm, inspect the container, or hover over the network called `bridge` and see the containers inside it.

**[03:23:05]** Create another container, `alp2`, the same way.

**[03:23:15]** This container, if you type `hostname`, gives you the first twelve characters of the container ID.

**[03:23:29]** And `ifconfig` shows by default two interfaces: the loopback and the ethernet interface connected to the bridge network, connected to Docker.

**[03:23:46]** It took `eth0` with 172.17.0.3, as expected.

**[03:24:30]** We put it in a network, create a network...

**[03:24:42]** On the host, if I type `ifconfig` or `ip link show`, I find two adapters added to the host that start with `veth` — virtual ethernet.

**[03:25:08]** These are virtual adapters created automatically every time you create a container, one per container.

**[03:26:10]** Let us exit and connect container 3 — I will name it `alp3` — to a network called `none`.

**[03:26:28]** The driver next to it is `none`, meaning no driver.

**[03:26:34]** We will talk about drivers in a moment.

**[03:26:53]** [unclear: checking interfaces inside the `none` container]

**[03:27:08]** So the difference between `none` and bridge is clear.

**[03:27:13]** Last one: create container 4 on the host network, `alp4`.

**[03:27:31]** When I put it on the network called `host`, something strange comes up: if I type `hostname`, it answers `Apollo`.

**[03:27:42]** `Apollo` is the host's name, not the container's name.

**[03:27:48]** The container talks to itself by the host's name, because the network called `host` is a special case.

**[03:27:55]** It exposes all the host's network interfaces to the container, and the container deals with them as if it were the host itself.

**[03:28:05]** Not only that: it can talk to every network adapter on the host.

**[03:28:11]** If I type `ifconfig`, there are many adapters — Docker 0, the physical interface of the host with 192.168.x.x, the loopback, and the veth interfaces.

**[03:28:46]** So it is as if the container simulated the host.

**[03:28:52]** Why do I need this kind of container? Honestly, not for much.

**[03:28:57]** It is a very special case: if you have a container and you want to work with what is inside it from the host without port mapping or port forwarding.

**[03:29:21]** For example, `docker container run -d` with a name `web`, on the nginx image, and I do not do any `-p` — no port forwarding from 80 to 80 on the host.

**[03:29:45]** I connect it to the network called `host`.

**[03:29:52]** Then I open the browser, refresh localhost, and I get a response from the container without port forwarding.

**[03:30:03]** That is a special case, but you are supposed to know it exists.

**[03:30:07]** Let me clarify the idea of drivers.

**[03:30:11]** By default, every network you create is a Docker network — a single host.

**[03:30:21]** There is a driver called `bridge`, which is what the default network `bridge` uses. It is like a bridge or switch, and the host's adapter works in promiscuous mode, receiving traffic for more than one MAC on the same adapter.

**[03:30:46]** The other driver is `overlay`, which exists so containers can talk to each other on a multi-host Docker — Docker Swarm.

**[03:31:06]** The default drivers are bridge, macvlan, and overlay. We will see overlay when we talk about Swarm.

**[03:31:17]** For now, the one people use most on a single host is the bridge driver.

**[03:31:26]** The default networks are bridge and host.

**[03:31:32]** You can see them with `docker network ls`.

**[03:31:59]** A container with no network is like a virtual machine with no connection to any virtual switch: it has only a loopback adapter.

**[03:32:18]** Now I can also create networks, but I only have a single host, so I can only create a network of type bridge.

**[03:32:27]** When I have multi-host Docker Swarm, I can create overlay networks.

**[03:32:34]** The `host` network — you cannot create one, and it makes no sense to create one, because it is a single network.

**[03:32:43]** So `docker network create` with a name, for example `mynet`, and `--driver bridge` — or without it, because bridge is the default.

**[03:33:02]** It creates the network, and `docker network ls` shows it with the bridge driver.

**[03:33:14]** Then when I create containers, I can attach them to it.

**[03:34:21]** We created the network with `docker network create --subnet 10.0.0.0/16` and called it `mynet1`, then created the second network, `mynet2`.

**[03:34:46]** Now I can connect `alp2` to `mynet2`.

**[03:34:58]** If I open `alp2` and type `ifconfig`, you see that more than one ethernet interface was added, according to the number of networks attached to the container.

**[03:35:27]** A container can be on more than one network.

**[03:35:31]** Let us disconnect the containers from these networks.

**[03:35:51]** `docker network connect` and `docker network disconnect`.

**[03:36:03]** So `disconnect mynet1 alp1`, and the container is disconnected from `mynet1` — it is only on bridge now.

**[03:36:22]** Then `disconnect` `alp2` from `mynet1`, and also disconnect `alp2` from bridge.

**[03:36:40]** And connect `alp2` only to `mynet2`, and `alp1` only to bridge.

**[03:36:45]** If I open the shell of `alp1` and type `ifconfig`, there is only one ethernet adapter, with 172.17.

**[03:37:00]** Then connect to the other one, `alp2`, and type `ifconfig`: it has one ethernet adapter with 10.0.0.2.

**[03:37:12]** Every time I say `docker network connect`, it connects to another network, as if I created a new virtual adapter and moved it to the second switch.

**[03:37:22]** That is how I put a container on more than one network, on a single host.

**[03:37:34]** Later we will talk about Swarm, because there is more than one Docker host.

**[03:37:40]** Now if I have `alp2` and I ping 172.17.0.2, the ping does not respond, because the two networks are different — two different switches, even with the same driver.

**[03:38:03]** But if I ping 8.8.8.8, there is a response, because there is a route to the internet.

**[03:38:12]** Ping Google, anything — you will find it.

**[03:38:23]** This is how I connect containers to networks, or containers to each other.

**[03:38:29]** If I connect `alp1` to `mynet2` as well, then from `alp1` I can ping 10.0.0.2.

**[03:39:24]** Go to inspect, go down to the network settings, and you find the IP address of the container: 10.0.0.2.

**[03:39:45]** So from `alp1` I can ping 10.0.0.2, and it answers. The same if I do it the other way — they can see each other and reach the internet.

**[03:40:02]** One more neat option when creating networks: `--internal`.

**[03:40:14]** `docker network create --internal mynet3` — the driver is still bridge, as usual.

**[03:40:32]** Then connect `alp1` and `alp2` to `mynet3`, and disconnect them from the others.

**[03:40:59]** Now both containers are connected only to `mynet3`.

**[03:41:08]** Let us check `alp2`'s IP address: 172.24.0.3.

**[03:41:25]** From `alp1`, ping it — it answers.

**[03:41:38]** But if I ping 8.8.8.8, it does not answer, because this switch is internal.

**[03:41:46]** It is a normal network, but internal.

**[03:42:19]** We said every container has its own network stack. Docker networking is built on an open standard called the Container Network Model, an open-source library.

**[03:42:38]** Anyone who works with containers must follow this model.

**[03:42:46]** The library is libnetwork.

**[03:42:54]** Docker uses it for networking.

**[03:43:00]** And the last thing is the drivers.

**[03:43:42]** There are three basic drivers: two exist on a single host — bridge and macvlan — and a third that exists when you work with Docker Swarm, the overlay.

**[03:43:59]** The bridge driver is the single-host driver, and it lets you see containers through a port mapping.

**[03:44:08]** On Linux, the bridge driver uses the Linux bridge.

**[03:44:13]** The macvlan driver: when you want the container to appear as a physical device on the network, with its own MAC address, so people outside the host can see the container's MAC. You have to run the network in promiscuous mode so it can pull packets off the wire with a MAC different from the network's original MAC.

**[03:44:42]** If you are on the bridge network, all containers on that host can talk to each other normally, but they cannot talk to another host.

**[03:44:53]** We will see overlay when we get to Swarm.

**[03:44:55]** We saw `ip link show` to see the drivers, and we said by default you have...

**[03:45:57]** [unclear: transition] and the network has an attached DNS.

**[03:46:01]** Docker itself has a name resolution service, a small DNS server, so containers can resolve each other by name.

**[03:46:14]** This works between containers on the same user-defined network.

**[03:46:22]** This is service discovery. We will talk about it when we get to Swarm.

**[03:46:28]** I think that is everything about networking.

**[03:46:31]** We will talk more about it in Docker Swarm, and then about storage.

**[03:46:39]** An important note we have mentioned but will mention again: a container should be designed immutable and isolated.

**[03:46:49]** Immutable means it is not writeable.

**[03:46:51]** The purpose of a container is to simulate the application: a Python container is a Python application, an nginx container is an nginx application.

**[03:47:03]** It should perform its purpose and exit. Containers are also described as stateless.

**[03:47:10]** We will talk more about stateless and stateful when we cover services in Docker Compose.

**[03:47:16]** But the idea is that a container is isolated, performs one function, and exits.

**[03:47:20]** As for storage, its relationship should be permanent: any storage you attach to a container lives as long as the storage itself, not as long as the container.

**[03:47:30]** It lives with the container and dies with the container when the container is removed.

**[03:47:35]** But many applications need read-write access: they need to write to storage, and that storage should be separate from the container's filesystem.

**[03:47:47]** That is why Docker added drivers that let the container write to storage outside itself.
