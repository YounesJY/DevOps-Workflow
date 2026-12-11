# English Transcript - Installing Minikube

Session: 08:56:10 to 09:07:56
Source: machine transcription of Egyptian colloquial Arabic, translated to English.
Note: `[unclear]` marks places where the transcription itself was unintelligible. Commands, host names, ports, and outputs spoken aloud were reconstructed from context and from Minikube's documentation where the audio was ambiguous. The published document ends at the 09:06:48 transition into the architecture discussion; that discussion is transcribed with session 04.

---

**[08:56:30]** [unclear: the instructor is adjusting the editor before starting]

**[08:56:36]** I will do the whole thing.

**[08:56:44]** We will change the theme.

**[08:56:55]** It is getting confusing, so let us adjust it.

**[08:57:03]** Let us make it dark.

**[08:57:06]** Dark, and in the settings, for example, choose Extra.

**[08:57:12]** It looks nicer this way.

**[08:57:14]** I will change one more thing: the cursor block is a bit wide.

**[08:57:19]** Let us change the cursor and make the block underline.

**[08:57:25]** Here I will paste the command that downloads Minikube.

**[08:57:33]** Then it will install Minikube.

**[08:57:37]** Here I finish the download and the installation of Minikube.

**[08:57:44]** The Minikube installation does not require anything else.

**[08:57:48]** It is very important that it puts the binary in the user's local bin.

**[08:57:52]** The next step is to install `kubectl`.

**[08:58:01]** And we will install it with the package manager.

**[08:58:04]** For the installation, the official documentation has a section.

**[08:58:08]** Come here.

**[08:58:12]** In the official documentation I will choose Linux.

**[08:58:16]** There are many ways to do the installation.

**[08:58:18]** Here it says install with snap.

**[08:58:23]** Install with snap.

**[08:58:29]** We will do the installation.

**[08:58:31]** After the installation finishes, check the versions of Minikube and `kubectl`.

**[08:58:36]** By default, Minikube comes with `kubectl`.

**[08:58:42]** But let us download each one separately.

**[08:58:44]** For the installation we will do here, we will install on a virtual machine.

**[08:58:46]** I configured the VM so that it supports nested virtualization.

**[08:58:54]** A VM inside a VM.

**[08:58:57]** So the VM...

**[08:58:59]** The first hypervisor we will use is VirtualBox.

**[08:59:03]** Make sure this is VirtualBox Manager and nothing else.

**[08:59:08]** Throughout the installation, make sure the VM is created.

**[08:59:11]** Make sure the VM is created.

**[08:59:14]** The first thing is Minikube.

**[08:59:16]** We will run Minikube with enough resources to imagine the command works with me.

**[08:59:20]** Version 1.25.1.

**[08:59:24]** From the GitHub repository.

**[08:59:28]** And `kubectl`.

**[08:59:32]** Minikube and `kubectl`.

**[08:59:37]** What will we do?

**[08:59:42]** `minikube start` reads the configuration, sees the technology running now, and installs.

**[08:59:50]** But I will also pass `--vm-driver` and say VirtualBox.

**[08:59:55]** If you have something else, there are many options; you specify it.

**[09:00:00]** I want to install on my own VM.

**[09:00:02]** I tell it the driver is VirtualBox.

**[09:00:05]** And I want CPUs, for example four.

**[09:00:08]** Four CPUs.

**[09:00:10]** And the memory for Minikube.

**[09:00:14]** 8 GB.

**[09:00:17]** Anything, 8 GB.

**[09:00:21]** Of course, the more RAM and CPUs you give it, the faster it works.

**[09:00:22]** It also becomes more expensive.

**[09:00:25]** Then the installation starts.

**[09:00:31]** The installation depends on your resources.

**[09:00:36]** It can take ten minutes; it can take four hours.

**[09:00:40]** Let it finish, then we continue.

**[09:00:44]** The installation is done. Make sure the VM was created by going to VirtualBox.

**[09:00:49]** The VM was created.

**[09:00:51]** Its name is `minikube`.

**[09:00:53]** Minikube is the cluster name.

**[09:00:55]** This is its configuration.

**[09:00:57]** You do not need to open it at all.

**[09:00:59]** You will find the names of the configuration inside.

**[09:01:01]** And you will find the Docker ISO.

**[09:01:03]** A container inside it.

**[09:01:07]** We will talk about this later.

**[09:01:09]** In general, you do not need to open it at all.

**[09:01:13]** From the Kubernetes cluster or `kubectl`...

**[09:01:18]** If you run `minikube status`, it shows the running configuration.

**[09:01:23]** It checks the configuration and the running state.

**[09:01:26]** It has `minikube start`, `minikube stop`, and similar commands.

**[09:01:32]** It tells you the cluster name, the control plane, the host running, the kubelet running, the API server running, and the kubeconfig configured.

**[09:01:42]** Then with `kubectl cluster-info`.

**[09:01:46]** `kubectl cluster-info`.

**[09:01:48]** I think it was like that.

**[09:01:52]** It prints the cluster.

**[09:01:55]** It says the Kubernetes control plane.

**[09:01:58]** This is the cluster IP.

**[09:02:00]** We will see how they use it.

**[09:02:04]** And they talk to it.

**[09:02:10]** The first thing I want to see is the dashboard.

**[09:02:15]** Let us open another one.

**[09:02:19]** A bit bigger.

**[09:02:22]** `minikube dashboard`.

**[09:02:25]** The dashboard is an addon.

**[09:02:27]** One of the addons in Kubernetes.

**[09:02:30]** It is downloaded with Minikube, so it is enabled as the first addon.

**[09:02:35]** By default it is disabled.

**[09:02:37]** It enables it, and after it finishes completely...

**[09:02:39]** It shows you the URL and port of the dashboard.

**[09:02:44]** Then it opens the dashboard in the browser.

**[09:02:48]** Of course, by default you will find nothing at all.

**[09:02:52]** You will find many components.

**[09:02:55]** This is where the difficulty of Kubernetes is.

**[09:02:58]** The many components.

**[09:03:00]** How they talk to each other and configure each other.

**[09:03:04]** You will find Deployments — there are none; Jobs — there are none; there are no pods.

**[09:03:08]** Most of these things are new to us.

**[09:03:12]** If you go to Settings, it shows you the settings of the cluster.

**[09:03:19]** You can change the interface from here if you want.

**[09:03:23]** You can hand this design to another tool.

**[09:03:34]** Or another cluster tool.

**[09:03:48]** We will do cluster management: a big dashboard, nodes, and so on.

**[09:03:57]** There is a default namespace, and there are configurations.

**[09:04:02]** It goes to the default namespace.

**[09:04:06]** Namespaces.

**[09:04:07]** It is a logical grouping; you group components related to a service, a deployment, or a specific application.

**[09:04:13]** The node that exists, the single node, if you open it, tells you CPU, memory, and how many pods.

**[09:04:25]** Nine pods, all related to Kubernetes configuration; there is nothing else.

**[09:04:32]** All of this was installed by Kubernetes itself.

**[09:04:35]** This is the dashboard in general, and it is one of the things you need to interact with.

**[09:05:11]** We use `kubectl` commands and YAML files.

**[09:05:15]** This is the idea we explained in Docker Swarm and Docker Stack.

**[09:05:20]** The installation is working and runnable, and we can follow it.

**[09:05:26]** We will do the things we know.

**[09:05:30]** Let us open two terminals and adjust them one by one.

**[09:05:36]** Many people...

**[09:05:40]** `kubectl get nodes`.

**[09:05:46]** It shows the nodes, for example `minikube`.

**[09:05:50]** `Ready`; this is the control plane, the master.

**[09:05:53]** Its age is five minutes.

**[09:05:56]** If you want more information, this is the organization of things.

**[09:06:00]** If you want more information about the same thing...

**[09:06:03]** Use `-o wide`; it gives you more.

**[09:06:08]** It gives you the container runtime.

**[09:06:11]** This is the basic installation of Minikube.

**[09:06:16]** All the components are in one place.

**[09:06:18]** Even this one is a single machine for now.

**[09:06:21]** The same configuration.

**[09:06:23]** If instead of this start command...

**[09:06:26]** I said `--driver`.

**[09:06:29]** `--driver` here is Docker.

**[09:06:33]** If we used it,

**[09:06:41]** we would have a container with the cluster itself inside it.

**[09:06:48]** The next step is a basic deployment.

**[09:06:51]** But before we do the basic deployment...

**[09:06:53]** We want to talk more about the architecture detail.

**[09:06:55]** So we do not get into an argument about it.

**[09:06:59]** We will start talking about the architecture detail of Kubernetes.
