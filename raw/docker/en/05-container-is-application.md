# English Transcript - Container = Application

Session: 01:27:17 to 01:43:21
Source: machine transcription of Egyptian colloquial Arabic, translated to English.
Note: `[unclear]` marks places where the transcription itself was unintelligible. Commands spoken aloud were reconstructed from context, not read back verbatim.

---

**[01:27:20]** There is a neat way to shorten `docker create` then `docker start`: `docker container run`.

**[01:27:30]** `docker container run` is exactly `docker create` plus `docker start`. It creates and starts at the same time.

**[01:27:41]** And not only that: if the image is not present, it pulls it first. So `docker run` can replace `docker image pull`, `docker container create`, and `docker container start`.

**[01:27:57]** So `docker container run -it` with the image named `python`.

**[01:28:17]** And it worked — but the shape looks different.

**[01:28:20]** This is Python's interactive mode. If you remember the Python video, this is the same thing.

**[01:29:03]** Exit from the container entirely. And now the important concept we have to cover.

**[01:29:22]** A container is a bundle of the application with all of its dependencies, and the container's job is to run **one process**.

**[01:29:30]** The whole purpose of the container is to run a single process.

**[01:29:39]** If that process terminates, the container is finished — it has no reason to exist.

**[01:29:46]** Let us look at this from the beginning.

**[01:29:53]** If you build a virtual machine — and we always compare with the VM to understand containers — the VM has the operating system.

**[01:30:05]** It has some services, dependencies, and so on. Then it has your application. And it can also have additional applications.

**[01:30:16]** Any extra application you need, you install. Even a web service — the machine itself is also a server.

**[01:31:03]** The container is not like that.

**[01:31:05]** The container is not "all of these things". The idea of the container is that I bundle the application with only... I have my container, it contains only my application.

**[01:31:19]** And the part of the operating system — just enough to run my application.

**[01:31:24]** So my container is this application only. The container **equals** the application.

**[01:31:33]** So if I terminate the application, or exit it, or kill it, the container is useless.

**[01:31:42]** This is not the same for the virtual machine. You can close all the applications and the operating system is still running, and the VM is still alive.

**[01:31:49]** That is not the case with containers.

**[01:31:53]** Even if the container contains nothing but the operating system userland — I pulled a Fedora container a moment ago.

**[01:31:59]** All it contains is the operating-system specifications on top of your kernel. You have a kernel — say the Ubuntu kernel, the Linux kernel for Ubuntu — and you add specifications to it, and you get a distribution like Fedora.

**[01:32:16]** In that operating system there is still an application running. The application is **bash**.

**[01:32:25]** So the container I pulled does contain an application: bash.

**[01:32:35]** If bash exits, if I terminate it, there is no application running inside the container any more.

**[01:32:43]** So every container must have a command that runs the container, or runs inside it. The container equals the command that runs it.

**[01:33:00]** The command that was running in the Fedora container was bash.

**[01:33:08]** So as long as the container is running, bash is what is running. If bash closes, the container closes. And if the container closes, bash closes.

**[01:33:20]** When I pulled the Python container, the command that was running was `python3`.

**[01:33:28]** That command is what runs the container. If the container is terminated in any way, the whole command is terminated with it.

**[01:33:39]** The container is not like the VM, which stands on its own. This command — it is not something you can use like a VM, and then open something else and work with it. Only that same command, and only with another command can you open it.

**[01:35:13]** But I do not want to run `python3`. I want to run bash.

**[01:35:21]** So I get into that container — the same one I entered a moment ago, which was running Python's REPL — but this time I get into it and open a terminal.

**[01:35:34]** If I type `ps`, it shows me the running processes on this machine. In this case it shows the running process, the command I just ran.

**[01:35:50]** The container's process is the one running, because it is always the first process. The PID is **1**.

**[01:36:02]** If PID 1 inside the container terminates, the container terminates.

**[01:36:11]** The container terminates. This is a very, very important point — put it in your head while we work with containers.

**[01:36:22]** Does that mean we cannot run any other process inside the container? No, you can run others, no problem.

**[01:36:27]** But the main process of the container is this process. Remember when we talked about namespaces — the original idea of containers is cgroups and namespaces.

**[01:36:38]** The first process, from which all the other processes branch, is this one.

**[01:36:43]** So here I can type `python3` and run Flask there, and it is fine.

**[01:36:54]** And if I type just `python3`, it opens the interactive mode — as you saw when I ran the container without any command.

**[01:37:08]** So this is ordinary Python interactive mode.

**[01:37:13]** But I exit from here — and it takes me back to the terminal inside the container.

**[01:37:21]** Before, when I typed `exit` from Python, it took me out of the container entirely and stopped it, because that was the only running process.

**[01:37:32]** But when I entered Python from inside the container's terminal, there are now two processes. Python was not PID 1.

**[01:37:42]** The Python here — and here is bash.

**[01:37:47]** If I type `exit` now, it takes me out of Python, but not out of the container. Python terminated, the process ended.

**[01:37:56]** Then the container is useless... [unclear: a short aside] — no process is running the container.

**[01:38:00]** The same as a virtual machine: if there is no process running on it, the VM is off.

**[01:38:41]** Now let us open a terminal in this container and, say, `sudo apt-get update`.

**[01:38:50]** `sudo` does not exist, because I am already root.

**[01:38:56]** You will notice many commands are missing, because I do not need everything inside this container.

**[01:39:04]** Let me run the update, then `apt upgrade`.

**[01:39:07]** It upgrades normally, exactly as if you were working on a virtual machine. There is no problem at all, because all of this is extra layers added on top of the original layers of the image — the template.

**[01:39:22]** Exactly like the differencing disk of the virtual machine.

**[01:39:25]** But once I close this container and remove it, all of this is gone.

**[01:39:32]** That is an important difference, a fundamental difference in the concept between containers and virtual machines.

**[01:39:43]** `docker container diff` — and you can see what the container added.

**[01:40:02]** [unclear: the diff output being read aloud]

**[01:40:21]** It shows only the things you changed. If I run the diff again, it shows everything that was deleted, and here it is.

**[01:40:35]** Let us remove this container too.

**[01:40:45]** The same for images: the same command works on images in the same way, except that for containers I say `container` and for images I say `image`.

**[01:40:52]** Let us look at the images we have: `docker image ls` shows two images.

**[01:41:04]** Then `docker container rm`, and I can use the name or the ID.

**[01:41:11]** It deletes all their layers.

**[01:41:18]** Note the point about layers: the layers are different.

**[01:41:21]** [unclear: reading the layer IDs aloud]

**[01:41:49]** Pull another image — for example, if the Python image were built on Alpine, you could use a layer from Alpine's base layers, and then Docker would not need to download that layer, because it is already present. Images can share layers.

**[01:42:44]** Then it creates the layers.

**[01:42:46]** So the installation is a matter of layers.

**[01:42:52]** We saw the basic commands in Docker: create, enter the container, work inside it as if it were a machine.

**[01:43:07]** So the idea is that every container is an application. The application is tied to the container, and the container is tied to the application. Kill the application and the container goes with it.

**[01:43:27]** Now we go back to the architecture, and I will talk in detail about the Docker engine itself.
