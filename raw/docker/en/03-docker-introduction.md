# English Transcript - Docker Introduction

Session: 00:50:14 to 01:07:38
Source: machine transcription of Egyptian colloquial Arabic, translated to English.
Note: `[unclear]` marks places where the transcription itself was unintelligible. Commands spoken aloud were reconstructed from context, not read back verbatim.

---

**[00:50:14]** Before we dive into containers: remember that a container is a concept, exactly like a virtual machine is a concept.

**[00:50:28]** The technology used to implement containers is what changes, just as a VM needs a technology to implement it.

**[00:51:04]** The technology that makes containers work is what we are going to use. The most famous implementation, and the one we focus on today, is Docker.

**[00:51:13]** Docker is a company called Docker, Inc. It used to have another name - dotCloud - around 2010.

**[00:51:32]** Docker is the company that took containers out of the Linux kernel and made them available for people to use.

**[00:51:42]** Docker has a technology, a software component also called Docker. So the company is Docker and the software is Docker, the same way VMware and VirtualBox are both companies and products.

**[00:52:29]** [unclear: about a minute describing Docker editions did not transcribe cleanly]

**[00:52:52]** There are two container types. A container is a container, but it either runs on Windows - a Windows container - or on Linux.

**[00:53:11]** [unclear: a short passage comparing where software can be written]

**[00:54:36]** You can run Windows containers and Linux containers. Windows containers run on the Windows kernel, and Linux containers run on Linux.

**[00:54:45]** On a Mac, Docker Desktop installs a Linux VM for you, so you can run Linux containers inside macOS.

**[00:55:00]** So containers are either Windows or Linux.

**[00:55:06]** If you install Docker Desktop on Windows, it gives you an option, and it also gives you extra features: a dashboard, a way to see containers, images, what is running and what is not.

**[00:55:26]** Those extras do not exist in the Linux world by default, but there are ways to get them.

**[00:55:35]** Before installing Docker on Linux, let us try something first - a website made by Docker itself, called **Play with Docker**.

**[00:55:56]** The address is `play-with-docker.com`. As the name says, it is a lab, a sandbox, in your browser. You do not install anything.

**[00:56:11]** You can try Docker and get a feel for it before installing it.

**[00:56:15]** One problem: at busy times it refuses extra connections. That is normal - too many people. But first you need to log in with a Docker account.

**[00:56:32]** Create a free account at `docker.com`, then log in here with it.

**[00:56:50]** I will log in with my account... and start a session.

**[00:57:13]** Sometimes you get a message - "we are really sorry" - because of the queue. Wait a bit and try again.

**[00:57:30]** If you wait, maybe half an hour or two weeks, it opens. But we want to try Docker now.

**[00:57:40]** Once the session opens, you get about four hours to play.

**[00:57:50]** The first thing to do is start an instance.

**[00:58:53]** Then we run commands. `docker run -it` ... the `-i` and `-t` flags.

**[00:59:20]** With `-i` and `-t`, when the image starts you get a terminal inside the container. If I type `hostname`, it answers with the container's hostname.

**[00:59:36]** If I type `cat /etc/os-release`, I get the version of Linux - here version 3.15, Alpine Linux, and the URLs.

**[00:59:52]** So I am inside the container.

**[01:00:00]** I type `echo hello containers`, and it prints it.

**[01:00:04]** To leave the container, type `exit`. The container's state becomes stopped or exited.

**[01:00:12]** Then `docker container ls -a` shows all containers, running and stopped. It shows the container ID, the image, the command that was run, when it was created, the status, and the name - a random funny name.

**[01:00:36]** You can also run a different image, for example `docker container run -it python`, and it pulls the Python image.

**[01:00:55]** It starts in interactive mode - you can even use the Python interpreter, the interactive mode of Python.

**[01:01:11]** This image is a bit bigger, a bit heavier, because it is not a minimal base image.

**[01:02:01]** As usual, `docker container ls` shows the containers, and `docker image` shows the available images.

**[01:02:12]** Two images: one is `alpine:latest`, the other is `python:latest`. That is the image list, mine and where I pulled it from.

**[01:02:24]** Notice the size difference: the Alpine image is about 5.5 MB, and the Python image is about a gigabyte.

**[01:02:35]** The difference is in the layers inside the image.

**[01:02:42]** Another thing we can do: bring an image that has a web service, something like nginx.

**[01:02:53]** nginx is a web service - actually a web server, reverse proxy, load balancer, with email protocols too. Something like Microsoft's IIS, but open source and lightweight. It is used a lot in containers.

**[01:03:13]** So `docker container run` with `-it` would put me inside the container, but I do not want that.

**[01:03:26]** I want the container to run in the background, because it will be serving a web service.

**[01:03:43]** So I use `-d` instead of `-it`. `-d` means detached: I do not enter the container, I want it running in the background.

**[01:03:57]** I use `docker container run -d` and also map the port: eight zero on eight zero.

**[01:04:05]** The web service listens on port 80. `-p` maps the container's port 80 to port 80 on the Docker host - the machine running the Docker engine.

**[01:04:19]** So anything on this machine on port 80 is forwarded to the container on port 80. It is exposing the port from inside the container to the host.

**[01:04:37]** So: `nginx:latest`.

**[01:04:46]** Notice that after it pulls the image it does nothing else - it just returns me to the host prompt.

**[01:04:58]** Then `docker container ls` shows the new container running.

**[01:05:58]** [unclear: the browser demo of the nginx welcome page]

**[01:06:00]** "Welcome to nginx" is the response from port 80 on the host itself.

**[01:06:09]** So the container is running. If I want to stop it, `docker container stop` with the container ID.

**[01:06:17]** And `docker container ls` shows the container's ID and name.

**[01:07:35]** Now we should install Docker, so we can do this on our own machine.
