# English Transcript - Installing Docker

Session: 01:07:38 to 01:27:17
Source: machine transcription of Egyptian colloquial Arabic, translated to English.
Note: `[unclear]` marks places where the transcription itself was unintelligible. Commands spoken aloud were reconstructed from context, not read back verbatim.

---

**[01:07:38]** Now let us install Docker locally, so we can start working with containers.

**[01:07:46]** There are three possible installation paths: Docker Desktop for Mac, Docker Desktop for Windows, and Docker for Linux.

**[01:07:58]** There is no Docker Desktop for Linux. What you do is go to the website — `docs.docker.com` — and from there to Docker for Linux.

**[01:08:12]** You choose the distribution you are installing on, and confirm the instructions for that distribution.

**[01:08:59]** There are the steps listed in the documentation. There is also an easier way: a shell script that Docker itself provides, called **Get Docker**.

**[01:09:16]** The script performs the installation for you: it checks the requirements, checks whether Docker is already installed, and verifies your Linux version.

**[01:09:26]** It checks the requirements against your distribution and prints anything that failed, so you know what to fix.

**[01:09:56]** So: download the script, then `sudo sh` the Docker script, and type your password.

**[01:10:10]** It does not take more than a few seconds. The advantage of the script is that it checks everything: the version, the requirements, the installation, and it downloads the binaries and does a quiet install of Docker.

**[01:10:26]** When that is finished, we can move on to working with images and containers.

**[01:10:38]** But before we continue with the commands, let me go back to the architecture for a moment.

**[01:10:53]** There is an important message related to... it mentions Python, and a Docker daemon — [unclear: the installer's note about rootless mode and post-install steps].

**[01:11:07]** Remember what we said about Docker, or about containers in general: they work with the kernel of the operating system.

**[01:11:15]** I have a virtual machine, an Ubuntu machine, and the Docker containers will run on the Linux kernel of that Ubuntu machine.

**[01:11:24]** And because they work with the kernel, you would need to work with root privileges — running everything with `sudo`.

**[01:11:36]** To get rid of that there is a solution, which is what we are about to do.

**[01:11:43]** After the installation finished, I ran `docker info`.

**[01:11:50]** It tells me the client and the daemon are there — [unclear: the exact wording of the error].

**[01:11:55]** Docker is two components: a client component and a server component. The server component is the Docker daemon, and it is the one responsible for the actual work — it is what creates the container.

**[01:12:10]** The client component is the command line: you use it to work with images, work with containers.

**[01:12:21]** So here the server part tells me there is an error: **permission denied**.

**[01:12:27]** It was trying to access `docker.sock` — `/var/run/docker.sock`. That is the daemon component, the API of Docker.

**[01:12:38]** It receives the commands — `docker container`, `docker image` — and executes them.

**[01:12:45]** For that to work, I need to put `sudo` first: `sudo docker info`.

**[01:12:50]** Then it works, and the server component returns the number of containers, how many are running, how many are not running, the number of images, and so on.

**[01:13:03]** So the client asked and the server answered, which means Docker is installed correctly and everything is fine.

**[01:13:11]** If I want to stop typing `sudo docker` before every command, the solution — other than working as root — is to put my user account in a group called `docker`.

**[01:13:27]** Docker creates a group called `docker` during installation. Verify it:

```bash
sudo getent group docker
```

You will see a `docker` group there.

**[01:13:43]** Then check which users are in that group — you will see the `docker` user.

**[01:13:56]** To put my account in the group:

```bash
sudo usermod -aG docker <username>
```

**[01:14:05]** If you run the group check again, it may not update immediately — you need to log out and log in again so the account picks up the group token.

**[01:14:16]** But if you log out and back in, then `getent group docker` shows the group now contains the account.

**[01:14:25]** You should not worry: log out, log in, or restart, and the account has the Docker permissions.

**[01:14:40]** I restarted the daemon and checked again, and now the account is in the group. If I say `docker info`, it answers without `sudo`.

**[01:14:49]** Now let us go step by step through working with images and containers.

**[01:15:30]** The first thing: anything I do on images — pull, push, list — starts with `docker image`.

**[01:15:46]** Anything I do at the container level — create, start, stop — starts with `docker container`.

**[01:16:05]** So, for example, `docker image pull`. You give it the image name.

**[01:16:23]** Each layer is downloaded separately.

**[01:16:49]** As I said, everything in Git has a SHA-1 hash — 40 hex characters.

**[01:17:06]** The same thing exists in Docker, except Docker uses SHA-256: 64 hex characters, not 40.

**[01:17:25]** Everything in Docker gets a SHA-256 hash.

**[01:17:33]** After the download finishes, let us look at the images present. There are images, there are containers, and there are commands to list them.

**[01:17:53]** `docker image ls` says I have one image, called `fedora`.

**[01:17:57]** The tag is `latest` — we will talk about tags later — and this is the image ID.

**[01:18:04]** The image was created seven days ago, and its size is 153 MB.

**[01:18:17]** You will see the sizes of images, from less than one megabyte upward.

**[01:18:22]** Next I create a container from Fedora. Then I start it.

**[01:18:30]** I create the container, then attach to it.

**[01:18:38]** Everything related to the container starts with `docker container`, then `-it`.

**[01:18:44]** You already know what `-it` means: `-i` is interactive, `-t` is terminal — a TTY.

**[01:19:21]** Then the image ID — from the image called `fedora`.

**[01:19:30]** So I create a container in interactive mode, so I can deal with its terminal, because it is a Linux container.

**[01:19:38]** Inside the Fedora image — Fedora is a Linux distribution — the command I work with interactively is bash.

**[01:19:53]** As usual you will see the digest, the SHA-256 of the container.

**[01:19:59]** It starts with 9b, then the rest, 64 hex characters.

**[01:20:05]** To see the containers I have:

```bash
docker container ls
```

**[01:20:14]** But `docker container ls` on its own gives only the containers that are running.

**[01:20:20]** A container has more than one status: it can be created, started, stopped, paused, exited.

**[01:20:32]** To see all containers, running and not running, add `-a`.

**[01:20:44]** Without `-a` it gives me nothing, because the container I created is stopped.

**[01:20:50]** Here it shows the container ID — the first twelve hex characters of the ID or digest — the image name it was created from, which is `fedora`, and the command it was created with, which is bash.

**[01:21:11]** It was created a few seconds ago and its status is **created**. There is also a strange name, a random one.

**[01:21:20]** You will see how to work with names later; a name is easier to use than an ID.

**[01:21:28]** So the container is created: the template was downloaded and the container was created on top of it.

**[01:21:38]** To start it:

```bash
docker container start -i <container-id>
```

**[01:22:03]** Use the container name or its ID — or the first few characters of the ID.

**[01:22:22]** When I do that, I get a prompt inside the container, a root prompt with a strange-looking hostname.

**[01:22:30]** The user is root, and the machine name is... the machine is named something.

**[01:22:38]** You will find that `hostname` is not installed, so let us use `cat /etc/hostname`.

**[01:22:53]** You will find the machine name inside the container — and you will find that it is the same as the container ID.

**[01:23:03]** The container ID is the same as the hostname.

**[01:23:08]** Also, `ps` gave me nothing — it is not installed. And that is because this is a minimal Fedora: everything we said about the operating system, we do not need it here. We need only the minimum.

**[01:23:27]** I will open a second window to look at the container from the host side.

**[01:24:40]** [unclear: a demonstration in a second terminal]

**[01:24:47]** An important point: `ps` is not installed, so a command you expect may simply not exist; you can see that from inside another container.

**[01:25:00]** If I type `exit` here, it exits the shell. If you are in any terminal and type `exit`, it terminates that shell.

**[01:25:14]** But here, `exit` took me out of the container entirely and returned me to the host prompt.

**[01:25:23]** And if I ask for running containers, it says there are none.

**[01:25:28]** If I ask for all containers, it shows the container — and its status is **exited**, meaning stopped.

**[01:25:41]** The exit code was **127**.

**[01:25:49]** Why? Why did the container stop the moment I exited the shell? Why did the container terminate?

**[01:25:59]** That is the second, important point, and it is where we start focusing.

**[01:26:04]** But before that, let me try another container: one that has a Python image.

**[01:26:21]** `docker image pull python`. It downloads all the layers of that image.

**[01:26:31]** Notice that here there are more layers, which is natural and logical.

**[01:26:35]** This container has an operating system, and not just an operating system — a complete operating system.

**[01:26:39]** It is missing the basic commands... [unclear: a comment about what the Fedora image lacked versus this one].

**[01:26:43]** Here there is an operating system, packages, a Python environment, and Python itself is installed — version 3.x.

**[01:26:52]** Then `docker image ls` lists everything.

**[01:27:00]** Now there are two images: `fedora`, which we pulled, and `python`, tag `latest`, with its image ID and size — created three days ago, about 907 MB.

**[01:27:15]** Now let us try to create a container and do this properly.
