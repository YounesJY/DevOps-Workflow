# English Transcript - Containers: Introduction

Session: 00:00:00 to 00:19:49
Source: machine transcription of Egyptian colloquial Arabic, translated to English.
Note: `[unclear]` marks places where the transcription itself was unintelligible. Nothing was paraphrased into fact.

---

**[00:00:00]** Good morning. In this video we talk about containers in general.

**[00:00:04]** We talk about an introduction to containers, about Docker, about working with containers and working with images.

**[00:00:12]** After that, networking and storage.

**[00:00:14]** We talk about Docker Compose, then Docker Swarm and Docker Stack.

**[00:00:18]** And after that a short introduction to Kubernetes.

**[00:00:21]** Then at the end we will see how we can put the snakes in the box. Stay with us.

**[00:00:28]** Let's go straight to containers.

**[00:00:35]** As always, we start with a definition: what containers do, then what we want from them, and whether this topic will help us or not.

**[00:00:51]** First, a quick definition of containers. It may sound vague, and it may raise more questions than it answers, but bit by bit it will become clear.

**[00:01:07]** A container is an easy, fast, lightweight way to bundle a given application with its requirements, and to deploy that application, or more than one thing, as efficiently as possible.

**[00:01:32]** Put simply: a way to take an application, put it in a box with its dependencies and its requirements, and be able to use it and run it anywhere.

**[00:01:38]** But can a virtual machine not do that? No, a virtual machine cannot.

**[00:01:44]** We keep coming back to virtual machines, and that comparison matters a lot in this video.

**[00:01:51]** We will compare containers with virtual machines throughout, and the comparison is not about which one is better.

**[00:02:06]** The first reason for the comparison is to understand what containers are. The closer we put a container next to a VM, the clearer the difference becomes.

**[00:02:16]** The second reason is to know when to use which.

**[00:02:24]** Not to say "use VMs only" or "use containers only". We start from the VM to see what problem it was created for, what it solved, and then see the step that comes after it.

**[00:02:49]** The story starts in the 1960s. The idea of virtualization appeared then. Do not be surprised - it is very old, like almost every concept we use in computing. The ideas are old; they are just presented differently today.

**[00:03:14]** Go back to the beginning: you had a physical server, an ordinary server, with hardware - CPU, processor, RAM, disks, network.

**[00:03:32]** You install an operating system on that server, and on that OS you install your applications with their dependencies.

**[00:03:49]** With one application, fine. Then you need a second application, so you get a second physical server, install another operating system, install the applications again, and so on.

**[00:04:04]** The problem appeared when the hardware got bigger: servers with 16 cores, and much more than that, and RAM measured in hundreds of gigabytes.

**[00:04:32]** [unclear: the exact core count given here did not transcribe cleanly]

**[00:04:37]** You bring a physical server like that and install a single operating system on it. You have wasted those resources.

**[00:04:43]** Then you need another server running Linux, a third running Windows, a fourth for something else. Every time you buy a physical server and install one operating system and one type of application on it.

**[00:05:00]** Security and performance often force this: the server has to be dedicated, one server just for the web tier, one just for the database.

**[00:05:11]** Because of this waste, and the management difficulty of resources, performance and security, the concept of virtualization appeared.

**[00:05:22]** [unclear: roughly forty seconds here did not transcribe as coherent speech]

**[00:05:45]** With virtualization, on the same hardware, you install more than one virtual machine, and each virtual machine has its own operating system.

**[00:05:56]** A VM is a server that has an operating system and an application inside it, but behaves as if it were completely independent - as if it does not know it was installed on top of a physical server.

**[00:06:12]** You can run another VM here, a Linux VM there, and another one there.

**[00:06:24]** So you use the server's resources better, and you no longer need a new physical server each time you need a new service.

**[00:06:40]** But how do we do this? There are two components. The first is the layer directly above the hardware, called the hypervisor layer.

**[00:06:55]** The hypervisor is the layer that virtualizes the hardware. It is what makes the operating system inside the virtual machine believe it is talking to the hardware directly.

**[00:07:17]** So if you give this VM 4 cores, and the server itself has 256 cores, you have taken 4 of them.

**[00:07:41]** The story is bigger than that: you can bring another physical server, run more VMs on it, and even cluster between machines and a second physical server.

**[00:07:58]** Note that I said you need two components. The first is the hypervisor. The second is the management software: software that lets you manage your virtual machines.

**[00:08:08]** DevOps is an important concept here. DevOps is two words: Dev and Ops.

**[00:08:20]** In the virtual machine world, the Dev part is creating the VM, installing it, configuring it.

**[00:08:42]** The Ops part is managing it: moving a VM from one physical server to another, and everything that is not inside the machine - create, delete, backup, restore, snapshots, and so on.

**[00:09:10]** That needs management software. For example, if you work with VMware, there is Workstation: that is the layer that lets you create and manage virtual machines.

**[00:09:32]** [unclear: product names here are partly garbled; VMware, VirtualBox and Hyper-V are mentioned]

**[00:09:52]** Whatever the hypervisor, there are types. Type 1 installs directly on the hardware. Type 2 installs on top of an existing operating system.

**[00:10:06]** With a bare metal hypervisor, you install directly on the physical server without a host OS, so the first thing the server does is virtualize.

**[00:10:19]** Either way, the hypervisor makes the VM see the physical hardware that exists and virtualizes it.

**[00:10:30]** All of this groundwork is so that we understand containers well, because the best way to understand a container is to compare it with a virtual machine.

**[00:10:46]** [unclear: about a minute of audio here did not transcribe as coherent speech]

**[00:11:35]** ... more requirements, more optimization for performance, and the DevOps side - this is very important.

**[00:11:44]** What problems appeared? The first challenge we need a solution for: is there something better than a virtual machine here?

**[00:11:52]** You know that a VM is a machine just like a physical one.

**[00:12:32]** Everything you do inside a VM before you reach installation and configuration of the application is work you do only so that the application runs. Resources are carved out for the VM - 8 GB of RAM, 4 or 6 or 8 cores, disk, and so on - and not all of it is dedicated to the application.

**[00:13:03]** A big part of it is lost on the dependencies of the application, which include the operating system of the VM itself.

**[00:13:11]** So there is overhead in resources, and the overhead gets worse as you scale.

**[00:13:19]** If you have a web application taking a thousand requests per second, you may need a cluster of 40, 50, 60 front end instances, plus the same on the back end.

**[00:13:42]** Every one of those VMs has its own operating system, its own requirements, its own dependencies, and its own resource consumption.

**[00:13:55]** You are paying a tax. It is even called that - the operating system tax.

**[00:14:07]** The tax includes resources, and it is not only resources.

**[00:14:12]** Every time you need an application, you also need the license of the operating system it runs on.

**[00:14:21]** If it is Windows, you need a license; Linux or a distribution also has support costs. There is no free lunch.

**[00:14:39]** You may find ways to make licensing easier or cheaper, but in the end you pay for the OS that supports the operating system inside the virtual machine.

**[00:15:30]** And it may be more than the cost of the application itself.

**[00:15:36]** So this is one of the challenges. It is still much better than physical servers - no doubt - but is there a better way?

**[00:15:50]** There is another point, also related to DevOps.

**[00:16:27]** Can I bring a virtual machine and create templates from it?

**[00:16:37]** Yes: create a VM, configure it, install Node, Hadoop, a database, everything it needs, add whatever you want, then export it as a template and lock it.

**[00:17:27]** A template is like a read-only copy. You do not write to the template; you take a copy of it and modify the copy.

**[00:17:47]** It is the same with virtual machines. If installation takes an hour, you do not repeat that hour every time. You build a VM once, configure it, export it as a template, and later import a copy and adjust its configuration.

**[00:18:21]** [unclear: a short passage here did not transcribe cleanly]

**[00:18:30]** But there is still a problem: someone has to understand this technology to build templates.

**[00:18:40]** And DevOps wants something else: I want to hand over a bundle of applications - web, Hadoop, Spark, anything - in any number of copies, to any environment, without the receiver knowing how the installation is done, or even what is inside.

**[00:19:09]** For that to work without shipping a template for every single thing, there has to be a better way.

**[00:19:18]** There is a better way, and containers solve exactly this problem.

**[00:19:24]** Again: we are not saying containers are better. You will see that there are cases where [continues into the next session]
