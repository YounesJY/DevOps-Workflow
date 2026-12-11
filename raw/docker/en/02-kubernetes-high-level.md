# English Transcript - Kubernetes High Level Architecture

Session: 08:41:25 to 08:56:10
Source: machine transcription of Egyptian colloquial Arabic, translated to English.
Note: `[unclear]` marks places where the transcription itself was unintelligible. Commands, host names, ports, and outputs spoken aloud were reconstructed from context and from Kubernetes' documentation where the audio was ambiguous.

---

**[08:41:28]** Exactly the same concept as Docker.

**[08:41:31]** In the manager node there is a component called the API server.

**[08:41:34]** We will talk about the API server.

**[08:41:37]** The API server plays a role something like the Docker engine.

**[08:41:44]** Remember when we said there is a Docker client and a server?

**[08:41:47]** You write commands like `docker container ls`, `docker container create`, `docker image pull`, `docker network rm`, and so on.

**[08:42:01]** You hit the command, and then the command talks to the API server, which is the Docker socket.

**[08:42:08]** The Docker daemon takes the command, translates it, sees what it is supposed to do, and builds on that.

**[08:42:15]** Exactly the same thing with the API server.

**[08:42:17]** But because I have many components in Kubernetes,

**[08:42:23]** even the API server has many components inside it.

**[08:42:26]** That is not important.

**[08:42:27]** The important thing is the idea: it takes the command

**[08:42:33]** and then executes it.

**[08:42:36]** One of the good things, or the first good things we will see in Kubernetes,

**[08:42:39]** and the big differences,

**[08:42:41]** is that Kubernetes itself has more than one interface.

**[08:42:44]** I can talk to the API server,

**[08:42:46]** which executes all its commands, in more than one way.

**[08:42:49]** The first way is the command-line interface.

**[08:42:52]** And the command-line interface

**[08:42:54]** with which I can talk to Kubernetes is very common.

**[08:42:59]** But the most famous command is called `kubectl`.

**[08:43:03]** That is the most famous.

**[08:43:05]** Since Kubernetes is generally open source,

**[08:43:09]** and it is perhaps the most important open source...

**[08:43:13]** one of the most important open-source projects in the world, you find big companies taking this open source, adding to it, and presenting

**[08:43:24]** their implementation. You find this everywhere: Google Kubernetes Service, Amazon Kubernetes Service, Azure Kubernetes Service, Red Hat OpenShift...

**[08:43:38]** So there are many commands that talk to the API server.

**[08:43:43]** But for us, this will be the basic command we use for everything:

**[08:43:48]** the CLI command,

**[08:43:49]** `kubectl`.

**[08:43:52]** `kubectl` is a command that manages the Kubernetes cluster.

**[08:43:56]** What else?

**[08:43:57]** We can also talk through the dashboard.

**[08:44:30]** And even the dashboard: every company takes Kubernetes and makes its own dashboard.

**[08:44:38]** But it is not the original, and it is not recommended. Best practice is to manage Kubernetes from the CLI.

**[08:44:45]** But we are just taking a look.

**[08:44:47]** The third thing is any API interface.

**[08:44:51]** Any API interface.

**[08:44:53]** For example, you find a Python module that talks to Kubernetes,

**[08:45:00]** or a Java module, any module that talks to Kubernetes.

**[08:45:03]** Anyone can build anything.

**[08:45:05]** Originally, all these things talk through a RESTful API.

**[08:45:10]** A RESTful API: API, API, its commands

**[08:45:14]** like HTTP commands, GET, POST...

**[08:45:18]** You can even talk to Kubernetes with `curl`.

**[08:45:22]** All these commands...

**[08:45:56]** More than one manager node in Kubernetes, like we had more than one manager in Docker Swarm.

**[08:46:03]** The database is what has all the configuration of the cluster and everything it contains.

**[08:46:09]** Anything you do, you create a key-value store, or a key-value in etcd.

**[08:46:15]** So when you want to make a backup of Kubernetes, you back up this.

**[08:46:22]** If you want to restore, or return the cluster to a specific state, you use the etcd backup.

**[08:46:31]** We also have the scheduler.

**[08:46:35]** The scheduler is the component in the manager or control plane

**[08:46:41]** whose job is to create deployments.

**[08:46:44]** It creates, for example, pods and containers. And I know a lot of what I am saying is not understood yet.

**[08:46:49]** It is not clear now, but one by one, I know.

**[08:46:52]** For example, whenever a deployment is created,

**[08:46:54]** or a ReplicaSet is modified,

**[08:46:58]** the one who does this is the scheduler.

**[08:47:01]** Other than that, I also have a component called

**[08:47:05]** the controller manager.

**[08:47:07]** The controller manager is the component whose job is

**[08:47:09]** to always compare

**[08:47:11]** the current state of the cluster with all the components that exist,

**[08:47:14]** with the desired state that exists in the database.

**[08:47:17]** Meaning: are the nodes up or not?

**[08:47:18]** If, for example, I have 118 nodes

**[08:47:21]** but only 117 are up,

**[08:47:23]** or a node went down,

**[08:47:25]** or a replica is 6, for example,

**[08:47:27]** not configured correctly,

**[08:47:28]** that is the job of the controller.

**[08:47:30]** The controller manager always compares

**[08:47:33]** the configuration that exists in the model at that moment

**[08:47:35]** with the things that exist in etcd.

**[08:47:37]** That is the controller manager.

**[08:47:39]** There is also, besides the controller manager,

**[08:47:41]** the Cloud Controller Manager. This is an optional component.

**[08:47:43]** If you made your deployment on a cloud, it is that way.

**[08:47:48]** So that is the basic component in the manager node or control plane.

**[08:47:55]** With regard to the worker nodes,

**[08:47:57]** why is this in the worker nodes?

**[08:47:59]** Of course, these worker nodes answer and talk to the control plane.

**[08:48:05]** That is true, and this component is called

**[08:48:07]** the kubelet.

**[08:48:09]** Kubelet.

**[08:48:11]** The kubelet is

**[08:48:13]** the agent whose job is

**[08:48:15]** to always talk to the manager, whose job is

**[08:48:19]** to do the actual execution of the things the scheduler asks of it.

**[08:48:23]** Its job is to report the node's status

**[08:48:25]** to the manager, and so on.

**[08:48:27]** So this agent is the kubelet.

**[08:48:31]** There is another component besides the kubelet on every...

**[08:48:33]** kube-proxy.

**[08:48:35]** The kube-proxy is the one related to everything to do with networking.

**[08:48:41]** We will see in a bit.

**[08:48:43]** We have the networking topic, which is much more complex than Docker Swarm,

**[08:48:46]** because it has

**[08:48:48]** the IP of the containers,

**[08:48:50]** the IP of the pods,

**[08:48:52]** the IP of the services.

**[08:48:54]** Services include external ones,

**[08:48:56]** and there is name translation.

**[08:48:58]** The one that manages all this is the proxy.

**[08:49:00]** It also manages load balancing:

**[08:49:02]** traffic to this name goes to this IP, to this pod, to this service, and so on.

**[08:49:08]** So this is generally

**[08:49:09]** the high-level architecture of

**[08:49:12]** the Kubernetes cluster.

**[08:49:17]** Now let us talk about installation, and what the installation options are.

**[08:49:22]** Really, because of the complexity here that we started to show you a little of,

**[08:49:27]** you will find that Kubernetes can be installed in more than one way.

**[08:50:00]** And depending on the installation, even that has types.

**[08:50:05]** For example, through machines in a cloud,

**[08:50:07]** or a native installation on a cloud,

**[08:50:09]** meaning the services exist on the cloud.

**[08:50:11]** Depending on the cloud, all installation methods

**[08:50:16]** are available on all the famous cloud providers:

**[08:50:20]** Microsoft, Amazon, IBM, and others.

**[08:50:22]** So this is the first shape of installation.

**[08:50:24]** Also in installation

**[08:50:27]** there is an easier, faster shape of installation.

**[08:50:32]** Its function, as you will see,

**[08:50:35]** is to install all the components in one place.

**[08:50:38]** Because the control plane follows manager nodes,

**[08:50:42]** like Docker Swarm, and there are worker nodes.

**[08:50:44]** The Kubernetes manager node

**[08:50:47]** installs only on Linux.

**[08:50:49]** While the worker node installs on Microsoft or Linux.

**[08:50:54]** [unclear: he continues the comparison]

**[08:50:59]** You can reach something in the future.

**[08:51:01]** One of the things you will reach in the future:

**[08:51:04]** Kubernetes has a new version every 3 months.

**[08:51:07]** Every 3 months a new version must come out.

**[08:51:09]** So you know how much...

**[08:51:11]** it is worked on.

**[08:51:13]** Half the work is on it.

**[08:51:15]** Back to installation.

**[08:51:17]** Everything:

**[08:51:18]** the whole control plane and worker nodes,

**[08:51:21]** all in one place.

**[08:51:23]** All in one place, like the single distributed mode of Docker.

**[08:51:28]** The Kubernetes installation is all in one place, done through a component called Minikube.

**[08:51:36]** Minikube is an installer whose job is to install all the Kubernetes components in one place.

**[08:51:45]** What I mean by one place is not necessarily one machine...

**[08:51:50]** You have something else, and you can install all this in a virtual machine.

**[08:52:08]** Meaning, a virtual machine, as we took before.

**[08:52:12]** What is a virtual machine?

**[08:52:13]** A virtual machine means, for example, a machine

**[08:52:15]** that has everything related to Kubernetes:

**[08:52:18]** the control plane and the worker nodes.

**[08:52:21]** That is easy.

**[08:52:22]** If you want, you install this virtual machine on another virtual machine,

**[08:52:24]** or you install it on a physical machine.

**[08:52:26]** That is not important. The important thing is that you install a VM that has everything.

**[08:52:29]** The container... installation... you can say I want to install all this instead of

**[08:52:34]** a virtual machine; I install it in a container. So all of Kubernetes is installed inside a container. You have, for example,

**[08:52:40]** the Docker simulator... and all of Kubernetes is installed inside this container.

**[08:52:47]** So anything you create... any container...

**[08:52:53]** and there must be pods... inside the container.

**[08:52:57]** So containers inside a container.

**[08:52:59]** We have seen this before.

**[08:53:02]** You can use the container as a virtual machine.

**[08:53:04]** Since we have containers,

**[08:53:06]** you can do this.

**[08:53:07]** What is available?

**[08:53:08]** This way exists and this way exists.

**[08:53:11]** For Minikube installation, it can install on

**[08:53:13]** Windows, Mac, or Linux, of course.

**[08:53:17]** What is called a driver.

**[08:53:20]** It can install on a hypervisor and a virtual machine,

**[08:53:22]** or it can install on a container like Docker,

**[08:53:26]** or install on a driver.

**[08:53:28]** On Minikube...

**[08:53:31]** The driver does not think much.

**[08:53:33]** It can install on a VM and make a VM.

**[08:53:35]** It can install on Docker.

**[08:53:38]** There is more than one driver.

**[08:53:41]** One of the things... in the websites and docs...

**[08:53:43]** [unclear]

**[08:54:15]** It uses Docker, it uses runc, it uses LXC; all these are container types.

**[08:54:22]** Why? Because it does not know your container type; you are the one who specifies it.

**[08:54:28]** You can say I use this for my containers.

**[08:54:33]** The default is Docker. Docker has the largest market share.

**[08:54:37]** But that could change in the future. The default may not be Docker.

**[08:54:40]** The default may be containerd, or the default may be runc.

**[08:54:42]** And runc, like LXC, any other container runtime, anything that makes containers.

**[08:54:47]** But it does not matter to us, because the container concept itself, the theory of the container itself, is the same.

**[08:54:53]** What... to create the container is not important to us.

**[08:54:57]** It is not important to us.

**[08:54:59]** The default is Docker, as we will see in a bit.

**[08:55:02]** If you want to change this, you can change it.

**[08:55:04]** That is for installation.

**[08:55:12]** Let us do the installation. How?

**[08:55:14]** From the Kubernetes website.

**[08:55:19]** You will find a section for Minikube.

**[08:55:23]** And also on the website you may find the name "K8s".

**[08:55:27]** K8s is the abbreviation for Kubernetes.

**[08:55:30]** Because Kubernetes is a long word, they write K8s.

**[08:55:33]** So you know that K8s means Kubernetes.

**[08:55:39]** Here, at the beginning, it says it needs a minimum of 2 CPUs and 2 GB of free memory.

**[08:55:46]** And these are the requirements for the drivers, and it says you can install Minikube

**[08:55:49]** inside a container or in a virtual machine,

**[08:55:53]** and it needs something like Docker or Hyper-V

**[08:55:56]** or HyperKit or VirtualBox.
