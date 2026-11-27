# English Transcript - Docker Swarm

Session: 07:04:52 to 08:04:17
Source: machine transcription of Egyptian colloquial Arabic, translated to English.
Note: `[unclear]` marks places where the transcription itself was unintelligible. Commands, host names, ports, and outputs spoken aloud were reconstructed from context and from Docker's documentation where the audio was ambiguous.

---

**[07:04:52]** The idea is that when you start distributing your service across more than one Docker host, you can orchestrate across them.

**[07:05:03]** You orchestrate between them, so the network becomes a network between hosts, not only the local bridge network we used before.

**[07:05:08]** It is not only about having more Docker hosts for load and resources. It is also so you can orchestrate the networks.

**[07:05:11]** You deal with a group of Docker hosts as if they were one host.

**[07:05:16]** We orchestrate the containers.

**[07:05:21]** The most famous way, although it is a little complex, is Kubernetes. Kubernetes is a very popular open-source technology and the standard approach. We will talk about it later.

**[07:05:37]** But to understand Kubernetes, let us first look at the solution Docker itself offers for orchestrating Docker across multiple hosts.

**[07:05:43]** Docker provides a solution for this.

**[07:05:48]** You create a multi-host environment and manage the containers in it as one unit, or manage the services in it as one unit.

**[07:06:00]** This is done through a component in Docker called **Docker Swarm**.

**[07:06:04]** Docker Swarm is like a service inside Docker, with two jobs.

**[07:06:08]** The first is to make a cluster from the Docker hosts, and manage the whole cluster as one unit.

**[07:06:14]** It does orchestration for the swarm.

**[07:06:18]** It distributes the containers across the swarm.

**[07:06:22]** It can create a network, and that network has an overlay.

**[07:06:30]** This network is shared across all the Docker hosts.

**[07:06:34]** You can even publish an ingress port, so if a container is listening on a port and the container is on one of the hosts, you can forward that port from any host.

**[07:06:50]** So the orchestration happens through Docker Swarm, and the Docker cluster is created through Docker Swarm.

**[07:07:01]** Docker Swarm is a set of nodes. You can have one node or more.

**[07:07:06]** It turns your Docker host from a standalone Docker host into a node inside a cluster of Docker hosts.

**[07:07:14]** Every node in the swarm is either a manager or a worker.

**[07:07:24]** A manager node is responsible for the control plane.

**[07:07:30]** It is the one that executes commands and does things to the services.

**[07:08:04]** The default state is on the manager nodes. Any command related to swarm management or services has to run on a manager node.

**[07:08:19]** The number of manager nodes can be any number, but the recommendation is one to seven, and it should be odd.

**[07:08:29]** One, three, five, or seven, because of the number of votes and the quorum.

**[07:08:34]** The cluster can know whether it has a majority.

**[07:08:37]** That part is not our problem here.

**[07:08:41]** What matters is that you know the commands.

**[07:08:42]** You can have one node as the manager, or three, five, or seven.

**[07:08:49]** No more than that, no less, and not an even number.

**[07:08:53]** The number of worker nodes can be anything.

**[07:08:57]** Even a thousand, as he says. There is no problem with that.

**[07:09:03]** The manager nodes.

**[07:09:34]** When you install Docker Swarm, it creates a database.

**[07:09:40]** It modifies the engine and turns it into a node in the swarm.

**[07:09:50]** It also becomes a node that other nodes can join.

**[07:09:54]** To configure or install Docker Swarm, you have to say which IP address it will sit on.

**[07:10:01]** There must be an IP address it listens on.

**[07:10:03]** All the nodes in the swarm talk to each other in the cluster so they know each other.

**[07:10:08]** The managers know the workers and the workers know the managers.

**[07:10:15]** A service knows where it can place containers.

**[07:10:20]** So there must be an **advertise address** and a **listen address**.

**[07:10:25]** A Docker host can have more than one network and more than one interface.

**[07:10:31]** So it is better to have a dedicated network for the cluster.

**[07:10:36]** That is true for any cluster, not only Docker or containers.

**[07:10:43]** When you have a cluster, you want a dedicated network for intra-cluster communication, so the nodes in the cluster talk to each other privately.

**[07:10:58]** Docker Swarm is installed by default with Docker. It is not a component you download separately, unlike Compose.

**[07:11:10]** You run `docker swarm init`.

**[07:11:12]** `--advertise-addr`.

**[07:11:16]** And you give it the IP address.

**[07:11:19]** The advertise address here is, for example, `192.168.128.10`.

**[07:11:28]** The port it listens on by default is **2377**.

**[07:11:33]** Then `--listen-addr` is the same address, `192.168.128.10`, colon the same port.

**[07:11:49]** When I execute the command, it does not do much, because it does not create many things yet.

**[07:11:56]** It tells you the swarm is initialized and the current node, with this strange ID, is now a manager.

**[07:12:06]** The first node you initialize is, of course, the manager.

**[07:12:07]** It also tells you: to add a worker to this swarm, run the following command.

**[07:12:11]** The next step is to add managers or workers.

**[07:12:15]** To add a worker, execute this command. By default it generates a token.

**[07:12:25]** The token is a secret, so that not just anyone can join your swarm.

**[07:12:38]** The cluster has a version, and all the machines should run the same version.

**[07:12:49]** The token is how it authenticates.

**[07:12:58]** The token is secret. When a node wants to join, it makes a request to the IP address and port with the token.

**[07:13:11]** The manager verifies it against the database, and then the node can join the swarm.

**[07:13:26]** It is not magic.

**[07:13:29]** You can see the token, and you can use it in `docker swarm join --token`.

**[07:13:47]** If you want to add a manager to the swarm, you do the same, but the token is a manager token.

**[07:13:58]** You run the same command, but at the beginning you use the manager token.

**[07:14:03]** That is how you add a manager.

**[07:14:11]** You can add a manager and a worker, but let us add a worker first.

**[07:14:15]** If I run `docker info`, which we used before to see whether Docker is working, look at the difference.

**[07:14:23]** Before, there was a response from the client and from the server. Now there is also a response from the swarm.

**[07:14:41]** You find that the swarm is active, the node ID is the long one from before, the number of managers, the number of nodes, and so on.

**[07:15:00]** So I created the swarm cluster, and I added one node, which is the manager.

**[07:15:06]** Now let us add more managers. I will add two more managers and three workers.

**[07:15:13]** To do that, remember to copy the command exactly, because it contains the token.

**[07:15:25]** I have five machines: three managers and two workers.

**[07:15:35]** The number of managers is more than the number of workers.

**[07:15:41]** I have machines named Apollo, Jupiter, Poseidon, Juno, and Hera.

**[07:15:50]** I go to Jupiter, paste the command, and execute it. It says this node joined the swarm as a manager.

**[07:16:05]** The same path. I run `docker info` again and it shows the swarm.

**[07:16:42]** I go to Poseidon and run the same command.

**[07:16:48]** I run `docker info` and find a swarm configuration: swarm active, node ID, manager true, three managers, three nodes.

**[07:17:04]** Now I want the worker token. I take the same command and copy it.

**[07:17:16]** I go to Juno, paste it, and it joins as a worker.

**[07:17:24]** I go to Hera, paste it, and it joins as a worker.

**[07:17:30]** If I go back to Apollo and run `docker node ls`, I see the nodes in the swarm.

**[07:17:44]** It says I have five: Hera, Juno, Jupiter, Poseidon, and Apollo.

**[07:17:55]** It says this one is active and leader.

**[07:18:23]** The second manager is reachable. I have one manager, another manager, and another manager, but one of them is the leader.

**[07:18:31]** The leader is the one that was initialized first, and it can change in the future. That is not important for us now.

**[07:18:43]** Now let us deploy an application or services on Docker Swarm.

**[07:18:47]** The first thing to understand is that all the configuration from now on is at the **service** level, not the container level.

**[07:19:05]** You can still run standalone containers on the swarm nodes. You can go to Poseidon and run `docker container run`, and it will work.

**[07:19:15]** But standalone containers on swarm nodes are not what we care about.

**[07:19:27]** The way to run containers on a host or node is through **Docker services**.

**[07:19:41]** So let us start with a slightly different concept: services, not containers.

**[07:20:00]** Even if a service has only one container, it is still called a service.

**[07:20:11]** We will talk about services, then Docker Stack, then Kubernetes.

**[07:20:21]** Let us create a simple service and see what it looks like in Docker Swarm.

**[07:20:29]** A service can be one container or a group of identical containers.

**[07:20:35]** For example, `docker service` is the command we will start using.

**[07:20:41]** It is similar to `docker container` or `docker container` with `docker image`: you pull the image, then create the container.

**[07:20:48]** The same idea, but the unit is the service.

**[07:20:51]** `docker service create` is like `docker container create`.

**[07:20:56]** The service must have a name, as we agreed.

**[07:21:00]** I will call the service `web`.

**[07:21:02]** I give it the usual flags: `--publish 80:80`.

**[07:21:11]** Then a new flag, `--replicas`.

**[07:21:53]** It pulls the image, then creates the containers.

**[07:21:58]** The image is pulled normally.

**[07:22:01]** Then it distributes the replicas, as we will see.

**[07:22:04]** It finishes and says **service converged**.

**[07:22:08]** What does converged mean? We will talk about it now.

**[07:22:10]** It means all the images are pulled, the containers are up and running, distributed correctly, and ready to serve any request from any machine.

**[07:22:26]** That is the simple meaning of `service converged`.

**[07:22:32]** I am on Apollo now.

**[07:22:35]** It pulled the nginx image, which was not there before.

**[07:22:46]** It created a network.

**[07:22:50]** [unclear] the network is called `ingress`, and its driver is `overlay`.

**[07:23:01]** [unclear: it created two networks]

**[07:23:03]** One network is called `ingress`, and its type is `overlay`.

**[07:23:11]** `overlay` is a new driver we did not see before.

**[07:23:17]** It is a new driver, and it is what makes the network span hosts.

**[07:23:21]** It is not like the bridge network on one Docker host.

**[07:23:30]** A bridge network is easy and local. The ingress network is different, and it has to be configured correctly.

**[07:23:42]** If I inspect the containers, I find one named `web.1` and another with a strange suffix.

**[07:24:00]** But before we look at the rest, let me run `docker service ls`.

**[07:24:09]** It shows the services I have.

**[07:24:12]** It says I have a service with this ID, named `web` exactly as we said.

**[07:24:20]** Its mode is `replicated`, and the number of replicas is 5.

**[07:24:25]** This is the image, and these are the published ports.

**[07:24:30]** I expect that if I go to the browser and open `localhost`, it will show me the nginx welcome page.

**[07:24:43]** It does. This is logical, because a container from the service is running on a host in the swarm.

**[07:24:56]** But I only see one container. Let us see the containers distributed across the hosts.

**[07:25:07]** This is what we expect from the multi-host idea.

**[07:25:11]** If I go to [unclear] and run `docker service ps web`, it shows more.

**[07:25:23]** I can run `docker service ps` and see all the details.

**[07:25:39]** It says I have five containers, five replicas of the service.

**[07:25:45]** The first replica, `web.1`, is on Poseidon and running.

**[07:25:55]** The second replica is on Juno, the third on Hera, the fourth on Apollo, and the fifth on Jupiter.

**[07:26:07]** That is logical: five nodes, three of them managers, and five replicas distributed across all the nodes.

**[07:26:27]** If I run `docker container ls`, it is still a container, so it shows the container on that node.

**[07:26:36]** If I go to Jupiter and run `docker service ps web`, I get the same result. If I run `docker container ls`, I see only the container on Jupiter.

**[07:26:54]** So the container is local to the node, but the service view is cluster-wide.

**[07:27:00]** [unclear] this command will not work from here because this is a worker.

**[07:27:05]** The command needs a manager.

**[07:27:10]** The idea is that a command like this does not work from a worker; it must run from a manager.

**[07:27:17]** But if I run `docker container ls`, it shows the container, because that is local.

**[07:27:25]** The container is running.

**[07:29:06]** I refreshed the page and it is working.

**[07:29:10]** The container itself is not on Apollo; it is on another host.

**[07:29:18]** But because of the ingress network, which works between the hosts, Docker Swarm forwards the request to the host where the service is running and the port is open.

**[07:29:36]** This is the idea of Docker Swarm. This is the idea of orchestration.

**[07:29:40]** I did not create a cluster just to say I have more hosts.

**[07:29:43]** If I had to put every container on every host just so I could see them from any host, I would not have gained anything.

**[07:29:52]** This is the point of Docker Swarm.

**[07:30:00]** If I want to increase the replicas of a service, I do not have to remove and recreate the service.

**[07:30:08]** I can change the number of replicas without throwing the service away and creating it again.

**[07:30:19]** There is a command called `docker service scale`.

**[07:30:27]** Its name says it: it scales the service.

**[07:30:31]** I run `docker service scale web=9`.

**[07:30:39]** It adds nine containers to the same service, nine microservices in the same service.

**[07:30:47]** The distribution changes because the number is larger.

**[07:30:49]** Now I have containers on Apollo, the manager node, and on the other nodes.

**[07:30:55]** If I run `docker service ps web`, it shows me.

**[07:31:03]** Hera has two containers, Juno has two, Apollo has one, Poseidon has two. They are distributed as evenly as possible.

**[07:31:25]** I go back and scale to 3.

**[07:31:31]** I scale to 3, and six containers are gone.

**[07:31:39]** I run `docker service ps web` and now it is on Hera, Juno, and Poseidon.

**[07:31:47]** That is the general idea: initializing the swarm, creating the service, and scaling the replicas.

**[07:32:03]** You can feel that the graphical way does not show the topic well, so let us use a small tool.

**[07:32:07]** Until the time of recording this video, I have not seen a good extension for Docker Swarm in VS Code.

**[07:32:17]** But there are many alternatives. I will show you one small thing now.

**[07:32:22]** A graphical interface can help you with something like this.

**[07:32:28]** The image is on Docker Hub. We can pull an image called `visualizer` from Docker Samples.

**[07:32:36]** It is an image that runs a web service and shows you the shape of the Docker Swarm and what is happening.

**[07:32:48]** We can run it as a service, pull it, and run it.

**[07:33:05]** It will create a container.

**[07:33:08]** If I go to `localhost` on port 8080, it shows the interface.

**[07:33:22]** The same thing for HTTP: `localhost:8080`.

**[07:33:32]** It shows a graph of the Docker Swarm.

**[07:33:40]** It says I have a manager named Apollo, and these are its resources.

**[07:33:48]** Hera is a worker, Juno is a worker, Jupiter is a manager.

**[07:33:54]** It also shows the containers: I have three containers for the `web` service, one on Hera, one on Juno, one on Poseidon.

**[07:34:05]** This graphical interface runs in a container, and it does not do many things, but it shows you the whole picture in one place.

**[07:34:21]** Let me scale the service to nine.

**[07:34:30]** [unclear]

**[07:34:40]** The number changed on every node.

**[07:34:46]** It shows another shape. You can manage it from here, but we will not go deep into that.

**[07:34:54]** The important thing is the idea, and that you can use these tools.

**[07:35:01]** In real companies, people often use Kubernetes. But the idea is the same: the concept is what matters, not the tool.

**[07:35:11]** The concept is a cluster, orchestration, networks, volumes, and so on.

**[07:35:20]** Before we leave Docker Swarm, let us go back to the service idea.

**[07:35:31]** [unclear: a proverb about the first step being the hardest]

**[07:35:38]** We talked about services and how a service is a group of containers.

**[07:35:50]** Let us create another service and add everything to it.

**[07:35:55]** Create a service from the nginx image.

**[07:36:01]** Run `docker service create --name web --replicas 6` and so on.

**[07:36:19]** I want to show you the nginx image, not the `latest` image.

**[07:36:26]** Let us go to Docker Hub and see which nginx images and tags exist.

**[07:36:37]** If I go to the tags, I see `latest` at the top, and below it older tags.

**[07:36:46]** There is a tag for version 1.1, for example. It is not `latest`; `latest` is above it.

**[07:37:03]** [unclear] the important thing is that you see the tags.

**[07:37:09]** I want to solve the problem of using many tags or versions.

**[07:37:16]** [unclear: he points at the image tags]

**[07:37:23]** [unclear: the shape of the service]

**[07:37:27]** Then we distribute the services using the replicas.

**[07:37:32]** There is a task on each node. Each task has a container.

**[07:37:41]** Every container has a task, because there is something to do.

**[07:37:45]** The task runs and you expect it to be running.

**[07:37:48]** That is convergence.

**[07:37:51]** You can run `docker node ls` on any manager.

**[07:38:04]** If I run `docker service ps web`, it shows the service's six tasks, six containers running.

**[07:38:15]** Hera, for example, has two containers running.

**[07:38:21]** That is fine, no problem.

**[07:38:28]** The basic idea of a cluster is that you can create a cluster from any service: a web service, a SQL service, an Oracle service, a Spark service, anything.

**[07:38:43]** One of the ideas is that if some tasks are running on some nodes and a node goes down, the tasks move to other nodes.

**[07:38:57]** This is the basic idea of failover, and it is expected from something like this.

**[07:39:05]** If I SSH to Hera and run `docker container ls`, I see the containers on Hera.

**[07:39:17]** I cannot run `docker service` there because it is only a worker.

**[07:39:24]** I run `docker service ls` [unclear: on the worker] and it fails.

**[07:39:53]** On Apollo, I run `docker node ls`.

**[07:40:02]** I see Hera is down. [unclear: he powers it off]

**[07:40:10]** The state of the service changes.

**[07:40:50]** After I restore the node, or after a node rejoins, the service comes back.

**[07:41:05]** After the restore, I find the tasks running again.

**[07:41:15]** The redistribution should happen after the node comes back.

**[07:41:19]** This is supposed to happen, but it does not happen by default.

**[07:41:27]** If you have a cluster and a node goes down, the tasks that were on it are distributed to the second node and are running.

**[07:41:39]** When the node comes back, the tasks should be redistributed again. That does not happen; it only happens with certain configurations on Docker Swarm.

**[07:41:51]** We will not go into that now. I run `docker service ps web` and see the tasks on the remaining nodes. [unclear]

**[07:42:06]** [unclear: he points at the nodes and tasks]

**[07:42:12]** The idea is that the tasks of the containers running for a service stay at five, even if one or two nodes are extra.

**[07:42:31]** This is an important point. There is another point I will leave for the end.

**[07:43:09]** [unclear] this is not about the strength of the container.

**[07:43:14]** There are also Docker service commands.

**[07:43:19]** There are update commands, like the scale command we saw: `docker service scale` increases or decreases the number of tasks.

**[07:43:25]** There is also `docker service update`.

**[07:43:31]** If I want to update, what do you expect the command to look like?

**[07:43:43]** Naturally, I would say it wants the new image, because it is an image.

**[07:43:50]** The natural thing is to say which service to update.

**[07:43:56]** That is natural and correct.

**[07:44:01]** But there are other updates, and we will not talk about them now.

**[07:44:37]** [unclear] a new image. The default behavior is to take the old container, one by one, stop it, bring the new image, make sure it is running, then move to the next, and so on.

**[07:45:00]** We can talk about the update in detail.

**[07:45:04]** It is two containers at a time, for example.

**[07:45:09]** What does that mean? It means two containers are updated together.

**[07:45:15]** There is another option.

**[07:45:19]** `--update-delay`, for example.

**[07:45:23]** It updates the first container, then waits a little before the next.

**[07:45:28]** [unclear]

**[07:46:04]** It updates the next ones until they reach the running state.

**[07:46:08]** When they are running, it moves to the next ones.

**[07:46:14]** It keeps going until everything is running and in place according to the configuration.

**[07:46:19]** Then it gives you the command back and says the service converged.

**[07:46:23]** By default, the old containers remain, but stopped.

**[07:46:59]** You can see them with `docker service ps`, and you can roll back the last update you did.

**[07:47:02]** But I do not want to go into every detail of the update; I want the general idea.

**[07:47:11]** Suppose I want to create a service with six containers from the nginx image.

**[07:47:20]** If I want to create a service, I say `docker service create`.

**[07:47:26]** I tell it the image is `ubuntu`.

**[07:47:30]** I want five Ubuntu containers.

**[07:47:35]** It creates five containers.

**[07:47:36]** I say `--replicas 2` instead, just two.

**[07:47:45]** Then at the end I say the image is `ubuntu`.

**[07:47:53]** I execute it.

**[07:47:55]** It does the same steps as before: pull, create, and so on.

**[07:48:32]** Then it finishes.

**[07:48:50]** It tries, but at the end nothing works.

**[07:49:27]** [unclear: the Ubuntu containers do not stay up]

**[07:49:31]** The nginx image worked, and we created six containers, then scaled to nine. Everything was fine.

**[07:49:36]** But the Ubuntu service with two containers did not work.

**[07:49:39]** Because Docker Swarm looks at the service, not the container.

**[07:49:50]** Let me explain with an example.

**[07:49:56]** The service.

**[07:50:01]** Why did the container do this?

**[07:50:05]** The service concept.

**[07:50:09]** In the computer world, the service concept.

**[07:50:14]** [unclear]

**[07:50:19]** In general, any service in the world.

**[07:50:23]** It is said to be **stateful**.

**[07:50:27]** What does stateful mean? It means it has a state.

**[07:50:31]** Stateful.

**[07:50:36]** This is a state.

**[07:50:38]** State means the condition, of course.

**[07:50:42]** The word state for any service means the conditions under which the service is working.

**[07:50:51]** The settings of the service.

**[07:50:55]** Is it up or down, for example?

**[07:51:32]** Here is a simple example.

**[07:51:34]** Containers in general, the ones we talked about, are said to be **stateless**.

**[07:51:41]** Stateless means they do not change anything.

**[07:51:45]** The condition they are running in does not matter to them.

**[07:51:48]** A container is up or down, and that is it.

**[07:51:52]** That is the end of it.

**[07:51:54]** If it was up, now it is down, then it comes back up. Nothing changes.

**[07:52:02]** It does not change its condition or anything.

**[07:52:06]** Its job is to do one thing only.

**[07:52:11]** It does not run more than that.

**[07:52:14]** So the behavior of the container is different.

**[07:52:19]** For example, if it runs a second time, its behavior is different from the first time.

**[07:52:24]** That is because it is stateless.

**[07:52:26]** The application is running today like it ran yesterday and will run tomorrow.

**[07:52:31]** But a service is different.

**[07:52:33]** Imagine a banking service, an online bank.

**[07:52:39]** An online bank is very different.

**[07:52:44]** The time, the day, the balance: all of that matters.

**[07:52:50]** You make a transaction, and all these things matter.

**[07:52:55]** These conditions are what make up the state of the service.

**[07:53:00]** When you open your application, the state of the application differs according to several factors.

**[07:53:08]** If the state really differs according to those factors, it is called a **stateful application**.

**[07:53:14]** If the state does not differ according to those factors, it is called a **stateless application or service**.

**[07:53:20]** A single container is a stateless service.

**[07:53:25]** The service we created earlier with Docker Swarm is not stateless; it is stateful.

**[07:53:32]** It matters a lot that this service, when it comes up, must have six replicas.

**[07:53:39]** It must be six, not four, not three, not seven. It must be six.

**[07:53:46]** If that changes, for any reason.

**[07:53:51]** The node named Hera went down, and its containers went down with it. Instead of the service staying at six containers or six tasks, it went to four.

**[07:54:03]** Docker does not accept that. It has to return it to the desired state.

**[07:54:05]** The **desired state** is that it must be six. The desired state is the service configuration I gave it at the beginning.

**[07:54:15]** Part of the desired state is, for example, that it is connected to a certain network, connected to certain storage, or has a certain volume mounted.

**[07:54:27]** And so on.

**[07:54:28]** If any of these is missing, there is a problem, and the service will not come up.

**[07:54:38]** The meaning of **convergence** is that the service reaches the desired state, that the service is converged.

**[07:55:45]** This command defines the desired state for Docker Swarm.

**[07:55:51]** Docker Swarm looks at the service and checks its condition.

**[07:55:57]** If the service is not in the desired state, Docker Swarm keeps trying to bring it to the desired state.

**[07:56:06]** If the number of tasks is less, it brings it up.

**[07:56:09]** If there is a problem with connectivity, it tries to fix it on the node, or on a node similar to the one the service was created on.

**[07:56:24]** Part of the desired state is that the service is running.

**[07:56:28]** That is why the Ubuntu service did not work.

**[07:56:31]** The Ubuntu service is running.

**[07:56:34]** The Ubuntu container is running.

**[07:56:36]** It is not doing anything, but it is running.

**[07:56:38]** What is it doing? Nothing.

**[07:56:40]** There is nothing for it to run.

**[07:56:42]** There is nothing for it to run at all.

**[07:56:46]** Every task, every container, is supposed to execute an application process.

**[07:56:52]** The process ends, and the container dies.

**[07:56:56]** Is that normal?

**[07:56:58]** No, it is not normal in a service.

**[07:57:00]** In a service, it is not normal.

**[07:57:02]** In a container, the process runs, and when the process ends, the container dies.

**[07:57:10]** Is that good in a service? No, it is not good in a service.

**[07:57:13]** It is good in a container.

**[07:57:17]** The service itself has no importance; it is the group of containers that forms the service that matters.

**[07:57:26]** It matters because of the properties of the group, not one particular container.

**[07:57:31]** When the Ubuntu container downloads and runs, for example, it runs bash or a terminal.

**[07:57:42]** The bash terminal finishes because there is nothing running and no command to run.

**[07:57:45]** So the bash terminates, and the container terminates with it.

**[07:57:51]** The service never reaches the desired state, because the containers it asked for are not running.

**[07:57:56]** It starts the container again, and it dies again.

**[07:58:04]** It stays in this loop and never reaches the level where the service is converged.

**[07:58:13]** It never reaches the point where the containers are running in the service.

**[07:58:16]** Every time the container starts, PID 1 exits and the container terminates.

**[07:58:21]** It restarts it, and it terminates again.

**[07:58:24]** So it will never reach the desired state of the service.

**[07:58:29]** This is the idea: you have to think of a service as a service, not as a container.

**[07:58:37]** Think of a service, not a container.

**[07:58:41]** Of course, in this case, you would not create a service from an operating system image.

**[07:58:48]** You would not create a service like that from an operating system image.

**[07:59:19]** The process has to stay running in the container.

**[07:59:25]** The work starts, and the container lives as long as the process is running.

**[07:59:33]** Any process that stays running in the container.

**[07:59:45]** When I create the service, any process that stays running.

**[07:59:56]** For example, `sleep 2` seconds.

**[08:00:04]** Or any command, even if it does not do anything useful.

**[08:00:12]** For example, `echo hello`.

**[08:00:18]** It executes a command and finishes. That is not enough.

**[08:00:21]** It needs something that stays.

**[08:00:25]** Then `sleep 2`, then `done`.

**[08:00:28]** Of course, `done` never comes, because the command keeps running.

**[08:00:32]** It stays in the loop and keeps running forever.

**[08:00:36]** Execute it like that.

**[08:00:39]** In my example, nothing happened.

**[08:00:45]** Because in my example I simulated a service inside the task.

**[08:00:53]** There is something running inside the task, even if it does nothing.

**[08:00:59]** It is running, and the container is running.

**[08:01:02]** For Docker Swarm, the container is running.

**[08:01:07]** What it does inside does not matter to Swarm.

**[08:01:08]** This is an important point, and it is also a weakness in Docker Swarm.

**[08:01:13]** For Docker Swarm, a service is running if the container and the PID are running.

**[08:01:21]** For example, inside a SQL service.

**[08:01:26]** There is a PostgreSQL service.

**[08:01:28]** The SQL service is a little more complex.

**[08:01:32]** It is not enough that the SQL service is running; there may be other things wrong.

**[08:01:39]** There may be errors inside, the database is not accessible, the database is down, things like that.

**[08:01:45]** Does Docker Swarm check this? No, it does not.

**[08:01:49]** It does not check it, because the container is running.

**[08:01:52]** Who cares what is inside the container?

**[08:01:57]** The application owner cares about the application.

**[08:02:02]** For Swarm, the container is running.

**[08:02:05]** The container is running means the PID inside the container is running.

**[08:02:09]** The details are up to the application.

**[08:02:11]** It is supposed to do its job.

**[08:02:13]** If it does not do its job, that does not matter to Swarm.

**[08:02:18]** All of this is to explain the idea of state.

**[08:02:24]** How is the container different?

**[08:02:28]** It is stateless. It does not matter what it does.

**[08:02:33]** It will keep doing it with no difference in condition, state, time, storage, or anything.

**[08:02:40]** Even the output and the process inside are the same.

**[08:02:43]** It does not matter.

**[08:03:16]** Let us put an end to this second topic.

**[08:03:20]** As we started at the very beginning, we said: create containers, pull images, configure them, and so on.

**[08:03:29]** Then we said there is an easier way to deploy: the Dockerfile.

**[08:03:35]** The Dockerfile does not do anything magical; it is just an easier way to deploy.

**[08:03:41]** Then we moved to the second stage: services, even on a standalone Docker host.

**[08:03:52]** We said there are many configurations, and you might have 20, 30, 40, 50 Docker commands to run containers and tasks for a certain service.

**[08:03:58]** We used Docker Compose.

**[08:04:04]** It is exactly the same shape.

**[08:04:06]** The more complex shape is Swarm, and Kubernetes is even more complex than a standalone Docker host. You use a Docker Compose file to set some settings and configuration for a certain service.

**[08:04:17]** That is the end of this session.

---

End of Docker Swarm session: 08:04:17.
