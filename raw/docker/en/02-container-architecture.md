# English Transcript - Container Architecture

Session: 00:19:49 to 00:50:14
Source: machine transcription of Egyptian colloquial Arabic, translated to English.
Note: `[unclear]` marks places where the transcription itself was unintelligible.

---

**[00:19:49]** The biggest problem I have - the one that caused all of this - is the operating system inside every VM.

**[00:19:57]** What if we got rid of that idea? What if I take only the application with its dependencies, take it out, and deal with it without the operating system?

**[00:20:51]** That would solve the problem. But how?

**[00:21:35]** Look at what the VM does. The main components: the OS that talks to the hardware, then the graphical interface you log into, then the services and daemons that run inside it.

**[00:22:04]** So there is user mode and there is kernel mode. I do not need user mode - the part inside every VM. I need the kernel, because the kernel is what talks to the hardware. We cannot do without the kernel.

**[00:22:30]** When you boot a VM, it needs a kernel to see the physical hardware.

**[00:22:36]** But that kernel already exists in the host operating system on the physical machine.

**[00:22:44]** So if I run my containers on the physical machine, and drop user mode, and take only the shared kernel that all the VMs already share on the host OS - the problem is solved.

**[00:23:50]** This is the first idea behind containers: the container depends directly on the kernel of the host system.

**[00:24:15]** This is the first milestone in containers. What did I gain?

**[00:24:29]** A container needs only one kernel - the kernel of the VM or physical machine it runs on.

**[00:24:40]** I no longer need a full OS per application. No licensing. No more OS overhead with every VM: a kernel here, a kernel plus user mode there.

**[00:25:02]** I no longer need to do the operations and the security work on every VM, every VM with its own OS, every device driver, every upgrade.

**[00:25:18]** A lot was solved the moment I made the container depend only on the kernel. But how do I actually do that?

**[00:25:30]** Again, through the virtual machine idea. Let us go back to VMs, because there is an important concept there.

**[00:25:39]** In the VM world we work with templates, base disks, and differencing disks.

**[00:26:30]** A VM has a virtual hard disk - VHD or similar. When you finish configuring the VM, that disk becomes the template, called the **base disk** or **base image**.

**[00:27:02]** If you want 30 or 40 VMs in your cluster, you can copy that base image 30 or 40 times, even a hundred or three hundred times. That works, but it is not the right approach, and not only because of disk space.

**[00:27:44]** The efficient approach: use the base disk as a template and create a second kind of virtual disk, called a **differencing disk**.

**[00:28:07]** The differencing disk holds only what changed: the configuration, the hostname, the network settings, the storage settings.

**[00:28:28]** If the base disk is 2 GB, the differencing disk might be 1 GB - only the differences.

**[00:29:23]** And if you take a snapshot, play around, and break the machine, you delete the differencing disk and you are back to the clean state.

**[00:30:02]** Each differencing disk depends on the base. That is how the VM world works, and containers work in a very similar way.

**[00:30:17]** Take the machine, take the kernel you need, and add only the pieces the application requires: some user-mode components, packages, daemons, services.

**[00:31:40]** Then add another layer for the requirements on top of the operating system, a helper layer, and then a layer that is your application itself.

**[00:32:05]** When you run the container on the machine, it started from the kernel and added only the part it needs above the kernel, up to the application.

**[00:32:17]** So it is as if it were a virtual machine, but with everything in the OS that we do not need removed.

**[00:32:34]** And a second container would run on the same kernel with different OS specifications, different libraries, a different application.

**[00:32:45]** Note an important point: the Linux kernel is one. Every Linux kernel in the world is one kernel. The distributions differ in user mode.

**[00:33:13]** What makes Linux Debian, or Ubuntu, or SUSE, or CentOS, or Mint, or Kali, is the user-mode part.

**[00:33:29]** The Linux kernel plus Debian's specifications is Debian. The Linux kernel plus Ubuntu's specifications is Ubuntu. That is the idea.

**[00:33:41]** That is what we want to do with the container: start from the kernel that is fixed in every Linux system, and add only the user mode and the requirements you need.

**[00:34:06]** This is the core, most important idea of containers. The container carries your applications and only the part of the OS user mode it needs, so the application runs without paying for a license and without a full OS. Everything else is already in the original kernel.

**[00:34:44]** The same as in the VM world with base disk and differencing disk - the same thing is done in containers through layers.

**[00:35:00]** We start from the Linux kernel, then install, for example, Fedora's OS specifications. That first layer is the base operating system.

**[00:35:30]** Say a container from Fedora, running on a Linux kernel on a Fedora machine, a CentOS machine, or a SUSE machine. The container takes the kernel and adds Fedora's userland.

**[00:36:00]** Then you add your requirements: Python, packages on top of Python, an editor, anything. Each change is another layer.

**[00:36:24]** If you later go back and modify an earlier layer, that is also a layer. Every layer is a change: files added, files removed, files modified.

**[00:37:02]** Each layer has a checksum, and the final result of the container is the stack of all its layers up to the installation of the application.

**[00:37:20]** When you run that container on a Debian machine or an Ubuntu machine, it behaves as if it were its own virtual machine.

**[00:38:36]** That stacked set of layers is turned into something called an **image** - a container image, or just image.

**[00:38:43]** The image is exactly the VM template: a closed, read-only container, all layers read-only, whose job is to be copied to produce a container.

**[00:39:06]** So a container relates to an image exactly as a running VM relates to a VM template.

**[00:39:25]** The image originally was a container we assembled: install this, install that, install the other, then close it and convert it to an image - the same as in the VM world.

**[00:40:24]** In VMs, converting a running machine to a template is called export, and creating a machine from a template is import. For containers, turning an image into a running container is `pull` plus `create`.

**[00:40:58]** The important concept: your container template is called an image. It consists of layers of the filesystem, and each layer is a change that happened - an addition, a deletion, or a modification on top of the layer below it.

**[00:41:55]** [unclear: short passage comparing kernel names across Windows versions]

**[00:42:14]** In this way, if an application depends on a specific OS, you do not need Fedora and Linux and SUSE and Windows 8 and Windows 10 and Windows Server. The application runs where it should.

**[00:43:43]** This concept is also from the 1970s. It is not new at all; it is fifty years old. Unix systems and Linux systems were already built on containers internally, inside the kernel.

**[00:44:21]** They use something called **cgroups** and **namespaces** inside the kernel.

**[00:44:39]** cgroups, or control groups: a way for Linux or Unix to monitor and limit the resources a process uses.

**[00:45:00]** A process starts, takes some memory, some CPU, and so on. cgroups let you monitor that, the way a task manager does when you look at all your applications and their resource use.

**[00:45:33]** You can say: this process must not take more than 1 GB of memory, or more than 3 cores, and so on. That is cgroups - a technology implemented in Linux and Unix a very long time ago.

**[00:45:59]** It monitors and limits the consumption of a process and all of its children.

**[00:46:20]** Namespaces are a little different: they monitor the hierarchy of processes. Process 1 starts process 2, process 2 starts process 4, process 3 starts process 5 and 6.

**[00:46:55]** The job of the namespace is to make sure that all of these processes can access each other, see each other's memory space, and see each other - while nothing outside can see them.

**[00:47:10]** cgroups plus namespaces together are almost exactly the idea of a container.

**[00:47:21]** A container is a technology that starts from a single process called the entry process - the "run C" - which is the OS specification, plus a set of processes: Python starts, Python runs `exec`, installs a package, and so on.

**[00:48:06]** Fundamentally it is one process - PID 1 - with its whole hierarchy beneath it. Linux deals with them all as one unit.

**[00:48:20]** Through namespaces, all of these processes are isolated from everything else in the operating system. They do not see the rest, and the rest does not see them.

**[00:48:32]** That is cgroups and namespaces, and that is what containers are, even if historically the term was applied loosely to name Linux features.

**[00:48:43]** Linux can treat them as one unit, and can also send signals to them - for example, terminate - to the first process. When PID 1 terminates, everything goes down, and the whole container stops.

**[00:49:16]** Because cgroups and namespaces exist in the Linux kernel, I need nothing but that kernel. It is the same in Fedora, Debian, CentOS, and SUSE.

**[00:49:41]** When implementing containers, I do not need more than the kernel: cgroups and namespaces are what let me do it.

**[00:50:14]** Remember that a container is a concept, the same way a virtual machine is a concept. The technology used to implement it is what changes.
