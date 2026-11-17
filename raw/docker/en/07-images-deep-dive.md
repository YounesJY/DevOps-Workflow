# English Transcript - Images Deep Dive

Session: 01:51:17 to 02:37:17
Source: machine transcription of Egyptian colloquial Arabic, translated to English.
Note: `[unclear]` marks places where the transcription itself was unintelligible. Commands spoken aloud were reconstructed from context, not read back verbatim.

---

**[01:51:16]** Now let us talk in more detail about images.

**[01:51:20]** We had a general idea, saw the shape of an image, and saw its layers. Now let us go into more detail.

**[01:51:26]** This will help us with containers, and it will help when we build images ourselves.

**[01:51:32]** The image is the packaged application, or the bundled application.

**[01:51:40]** It contains all the layers — all the files, starting from the files above the kernel.

**[01:51:48]** The kernel comes from the operating system, from the Docker host. Then above it there are some things you need: services, applications.

**[01:52:01]** All of this is stored in the image's layers.

**[01:52:03]** In fact, this image is the description of the template itself.

**[01:52:13]** The image is a plain file that describes the image that was created: what it started with, what it downloaded, which files it copied, which application it installed, which port it opened, and so on. Just a description — that is what the image is.

**[01:52:30]** The layers — the physical layers — are where the actual files are.

**[01:52:34]** So the image has its description file, or its build file, and it has the layers.

**[01:53:13]** For example, scripts to install something, to modify an IP address, anything like that.

**[01:53:18]** The things you did on the virtual machine so that it becomes a template — those are called **buildtime** commands.

**[01:53:25]** The commands you used to build the image are the buildtime of that image.

**[01:53:37]** Then when you run a container from that image, you add other commands — the ones you work with, like bash, or executing Python.

**[01:53:52]** Those are called **runtime**. Any command run during the build and creation of the image is buildtime. Any script or anything done when you create a container is runtime.

**[01:54:04]** This will matter a lot later.

**[01:54:09]** We build the image, then create the container. Everything in the image is called buildtime; the container created from it is called runtime. Anything you do in that container is runtime.

**[01:54:34]** When we talk about create, then start, or run directly — run is the two of them: create and start.

**[01:54:42]** When we pull an image we built — whether it is Alpine, Ubuntu, Python, anything — the image should by default be very small.

**[01:54:59]** It should be small because, in principle, you do not work directly on the image.

**[01:55:03]** The design is: you pull it, then build your customizations on it in a container.

**[01:55:08]** You take the image and add whatever you need. The image should not come ready-made...

**[01:55:18]** Unless it is an image like Ubuntu — you want an Ubuntu image, and nobody can give you something lighter that is still Ubuntu.

**[01:55:31]** Here you have Ubuntu, you have Fedora, you have Alpine Linux — base images you build on.

**[01:55:42]** You customize with your application, then you build another image.

**[01:55:49]** You take a base image, add layers, and export a new image.

**[01:55:55]** Exactly like a Windows virtual machine. Windows contains only Windows, but that is not enough — you want to install other things.

**[01:56:13]** So you take the base Windows image, apply updates, install some things, change the configuration, install applications, packages...

**[01:56:27]** Then you make a new template. It is a template built from a template.

**[01:56:40]** That is why the original image you pull should be as small as possible.

**[01:56:46]** You find images of one megabyte — really one megabyte — up to five megabytes, up to gigabytes.

**[01:56:57]** It depends on what the image contains: the configuration, the applications installed, and so on.

**[01:57:04]** If you think that the image name never changes — [unclear: transition into the naming section].

**[01:58:45]** And this is a repository as well.

**[01:58:49]** What is a repository? It is a store of all versions of a particular image.

**[01:59:02]** I have the Ubuntu repository, for example — the repository called `ubuntu`, containing all the Ubuntu images, all their versions.

**[01:59:13]** Every time you change the image — say you install an update — it is like doing a commit.

**[01:59:20]** You modify your project, commit, and that is a new commit. The history shows a second commit, a third commit, and so on.

**[01:59:40]** Every time you did that, there was an option called **tag**.

**[01:59:46]** The tag means: come to a specific commit and label it — this one is version 1.

**[02:00:00]** Then later, label another commit version 2. That is a tag. Tags exist in Git too.

**[02:00:06]** We said the repository is one image with different versions. So here is version 1, then version 1.2, then version 1.3.

**[02:00:24]** The version's name is the **tag** — the Docker tag.

**[02:00:36]** The image itself, from the repository, is called for example `ubuntu`, and the tag is the version.

**[02:00:52]** The repository is `ubuntu`, and the tag is `v1.0`. You can name the tag whatever you like.

**[02:01:05]** So the repository, then the tag: together that is the image name.

**[02:01:14]** The image name equals the repository plus the tag.

**[02:01:32]** There is an image like `python:3.2`. There is an image like `ubuntu:20.04`. The part on the left is the repository, the part on the right is the tag.

**[02:02:06]** So the registry is a collection of repositories. Each repository is a single image with different tags.

**[02:02:14]** You cannot put an unrelated image inside the Ubuntu repository — that makes no sense.

**[02:02:23]** You will find a repository called `hadoop-sudo`, another called `web`, another called `hdp`, and so on.

**[02:02:36]** There is another note about pulling images.

**[02:02:42]** When I say `docker image pull python`, or `python:3.9.7`, are these repositories? [unclear: the phrase here is garbled].

**[02:03:11]** There are images you can call **official**.

**[02:03:20]** The official images come from the project itself — from Microsoft, from MongoDB, from Apache.

**[02:03:33]** The official image needs no prefix: you just write `python`, and you mean the official Python image.

**[02:03:41]** But if someone modest, like me, made an image and called it `hadoop-sudo`...

**[02:04:02]** If you pull `hadoop-sudo` alone, it fails, because that is not an official image — it belongs to some account.

**[02:04:14]** So what do you do to get a non-official image? You put the account name before the repository.

**[02:04:31]** So it becomes `a76/hadoop-sudo`: the account `a76`, then the repository, then the tag `version1.0`.

**[02:04:53]** For Python: I have the `python` repository with many versions — 2.7.8, 3.8.2, 3.9.7, and so on.

**[02:05:15]** So if you want an image from them, you say `docker image pull python:2.7.8`, `python:3.8.10`, and so on.

**[02:06:05]** This is just a keyword: when Docker Hub sees `latest`, it knows you want the very last thing — the last tag in the repository called `python`.

**[02:06:20]** Let us see an example on Docker Hub, from the registry that is Docker Hub.

**[02:06:32]** `hub.docker.com`, sign in with your account so you can browse.

**[02:06:46]** `a76` is my account, so you can take images from me.

**[02:07:00]** The first thing that opens is your own repositories.

**[02:07:06]** I have four repositories: `hadoop`, `hadoop-sudo`, `docker-host`, and something like `new-web`.

**[02:07:20]** If you open `hadoop-sudo`, it is an image with all of Hadoop installed, with sudo, with everything.

**[02:07:34]** You will even find the Dockerfile there — like a README on GitHub, it shows you how the image was built.

**[02:07:44]** The image name is `docker push` plus the image name.

**[02:07:53]** Then the tag. If you open the tags, you find version 1.0 and so on.

**[02:08:04]** If you ask for `version1.0`, or for `latest`, or write nothing, it always gives you the last tag in that repository.

**[02:08:18]** Look at Explore. It shows some official images, and you can search.

**[02:08:37]** You will see the famous ones, like `busybox`.

**[02:08:45]** Look at how many times an image was downloaded — a billion times.

**[02:09:01]** Alpine is a Linux distribution, very small, very famous, used a lot with containers because it is lightweight. The image is five megabytes — almost empty.

**[02:09:21]** Ubuntu, Python — Python also has a billion pulls.

**[02:09:32]** If you open Python you get a description, some references, and a README file — Markdown, like a GitHub repository.

**[02:09:39]** Then the tags: you can use whichever version you want.

**[02:09:53]** You will notice some other things: a version of Python whose OS and architecture is Windows, another for Linux, and so on.

**[02:10:13]** That is the second point, but let us finish this one first.

**[02:10:18]** To get the image you say `docker pull python`, and that is it.

**[02:10:29]** The second point is about the name, and about the registry.

**[02:10:35]** We said the registry is named repositories, each repository has the same image in different versions.

**[02:10:41]** The registry section talks about official and non-official repositories.

**[02:11:26]** On the Explore page there is a filter: do you want a base image, a database, DevOps tools, monitoring, operating systems?

**[02:11:46]** It asks you which operating system you want for the container, and which architecture.

**[02:12:25]** Every architecture is available, so you can choose the OS — will it run on a Windows container or a Linux container — and the architecture of the Docker host.

**[02:12:43]** Here is a curious point: if I pull the Python image, and I work with Linux containers or Windows containers, how does Docker know my operating system and my architecture?

**[02:13:14]** I did not tell it anything. If I say pull, will it pull Windows or Linux? I did not specify my architecture.

**[02:13:23]** This is an important concept: the **manifest** file.

**[02:13:32]** Look at the manifest file — I will not go too deep, but we will come back to it.

**[02:13:37]** The manifest file exists with the image.

**[02:13:42]** When we opened Python, we saw the image for Windows, the image for ARM, the image for x86, the image for IBM Z, and so on.

**[02:14:03]** Part of what you do when you push your own image is build more than one image and create a manifest file for the repository.

**[02:14:13]** The manifest file says: I have Windows images and Linux images; the Windows images use these layers, the Linux images use those layers; I have images for these architectures.

**[02:14:32]** This is called the **manifest list**.

**[02:14:37]** The manifest list says my repository has this, this, this, and this.

**[02:14:44]** When you come to Docker Hub, it detects that you asked for the image on Ubuntu, on an x86 system.

**[02:14:57]** It opens the manifest list and looks at the Linux AMD64 image, then looks at its manifest.

**[02:15:08]** The manifest says: take this layer, this layer, and this layer.

**[02:15:11]** That is one of the reasons the layers are separate from each other.

**[02:15:15]** And it means I do not keep copies of images — I keep base layers, and the difference between one image and another is the different layers.

**[02:15:29]** So the base layer of Linux architecture is shared, and the difference between one architecture and another is the layers above it.

**[02:15:45]** Through this manifest list, you specify exactly which operating systems the repository downloads for.

**[02:16:02]** If there is only AMD64, a Windows container fails.

**[02:16:18]** That is the idea of the manifest file.

**[02:16:22]** Now the other part: the architecture of the image.

**[02:16:31]** As we said, the image is a set of read-only layers — exactly the idea of the base disk of a virtual machine.

**[02:16:39]** Then a second disk, a differencing disk, then another differencing disk, then a snapshot, and so on.

**[02:16:44]** Each disk is the previous disk plus something. That something is a modification, an addition, a deletion, or whatever.

**[02:16:51]** The same idea exactly: layer one is the first layer above the kernel; then the second layer; then a third layer that might contain environments, dependencies, applications, and so on.

**[02:17:09]** That is the last layer the image needs. Then you close it — and this is automatic when you build.

**[02:17:55]** All of this is the digest.

**[02:18:03]** Every one of these layers is in the ID.

**[02:18:09]** So if I want to use another image, I download it, and if that image contains a layer that is already present, I do not download it again — it is already here.

**[02:18:26]** That is one of the advantages of layers.

**[02:18:32]** For example, I pulled the Python image. It has a few layers: the first is Ubuntu, the OS layer, which is natural, then the Python installation layer.

**[02:19:07]** A layer is just files. The first layer might be files related to the kernel, the second a few command lines.

**[02:19:23]** Each layer can add files: layer one has files 1, 2, 3; layer two has 4, 5, 6, and does not touch the first.

**[02:19:34]** But layer three might have file 7, and file 7 might be a modification of file 5.

**[02:19:48]** What happens is that Docker stacks them: the first layer, then the one above it, then the one above that, which modified file 5.

**[02:20:01]** So the final result of the three layers is 1, 2, 3, 4, 5 modified, 6.

**[02:20:09]** That is the shape of the layers.

**[02:20:18]** 1, 2, 3, 4, 7, then 6 — where 7 is the modification of 5.

**[02:20:24]** Let us see an example of an image. Let me pull an image of mine.

**[02:20:36]** Let us go back to Ubuntu and run the commands.

**[02:20:50]** `docker image ls` — no images. No containers either, because containers are created from images.

**[02:21:05]** Let us run a container. I think it was `-it`.

**[02:21:14]** From the repositories on my Hub account.

**[02:23:03]** Together, this is an image: the repository, then the tag.

**[02:23:14]** The repository is `a76/hadoop-sudo`, then the tag.

**[02:23:23]** Then `bash`, because I want a terminal with `-it`.

**[02:23:48]** The command is a shell script. I made the script and put it inside the container, so that when I run a container it executes this script.

**[02:24:03]** The script contains the Hadoop commands: it starts all the services and daemons of Hadoop.

**[02:24:10]** This is a common practice: if you have a complex container — one with many services — we agreed that a container runs one application.

**[02:24:26]** So make that one application the shell script, and the script starts the applications from inside.

**[02:24:36]** Almost everyone has this. There is even a well-known convention for the shell script inside the container.

**[02:24:49]** So I put a bootstrap in it, and I press Enter.

**[02:25:00]** When the run starts the container, the first thing it does is download the layers. There are many here.

**[02:25:11]** It downloads, then extracts, then the pull completes.

**[02:25:17]** You will find some layers very large — a gigabyte and a bit — which is natural, because inside there is Java, a Hadoop installation, and a thousand things.

**[02:25:40]** If you go back to the Hadoop installation video, you see how long the installation takes.

**[02:25:44]** The Hadoop course starts with the fact that you need containers.

**[02:25:52]** It took hours to install Hadoop: install, configure, edit, configure again, and so on.

**[02:26:04]** In this easy way, I put all of Hadoop in one container, and I have a node with all the services and daemons, without effort.

**[02:26:21]** Of course, this is exactly what I did on the virtual machine. But downloading a VM with Hadoop and an OS on it takes a long time.

**[02:26:31]** Here everything is ready.

**[02:26:35]** In the Hadoop series, you start the name node, the data node, the secondary name node, the resource manager, the node manager.

**[02:26:49]** If I type `jps`, it puts me inside the container's terminal, and you notice the container's hostname is the name of the OS inside.

**[02:26:58]** If I want to see the container's name: `docker container ls`, and it contains Hadoop. The container's name is that strange name, or its alias — `hadoop`.

**[02:27:51]** The OS name inside the container is also `hadoop`.

**[02:27:58]** If I type `jps`, I see all the daemons running: node manager, data node, resource manager — everything.

**[02:28:13]** That is because I know Hadoop comes with a web interface that shows the resources that are running.

**[02:28:26]** `ip addr` — and a container gets an IP address by default. Here the address is `172.17...`, which is the default.

**[02:28:42]** If I go to `http://172.17...:9870`, [unclear: browsing the HDFS interface].

**[02:30:00]** Port 9000 was HDFS.

**[02:30:04]** `hdfs dfs -ls` — there is something I typed wrong in the command, but it understood.

**[02:30:23]** `hdfs dfs -ls` — and I think the port was 9000.

**[02:30:39]** So it listed all the folders in HDFS.

**[02:30:51]** It shows a directory called `test`, for example.

**[02:31:02]** `hdfs dfs -mkdir` with something like `test-user-hdfs`.

**[02:31:11]** Then I refresh the container and the directory appears.

**[02:31:15]** Now I have a directory there, created from inside the container.

**[02:31:21]** So I have a container running HDFS, Hadoop, MapReduce, YARN, name node, secondary name node — everything.

**[02:31:30]** If I exit from here and look at the containers, it is exited.

**[02:31:51]** Here is an important point: the directories I created — where did that happen? Inside the container.

**[02:32:01]** If the container is stopped, fine, everything is still inside.

**[02:32:04]** But if you remove the container, everything inside is gone.

**[02:32:11]** If you do not remove the container, everything is still inside it, no problem.

**[02:32:17]** But if you remove the container, everything inside is deleted, because none of it is stored in the image. The image is still as it was.

**[02:32:21]** That is the job of volumes, or storage, which we will cover. Now you need to know this.

**[02:32:31]** Let us look at something: `docker image ls`. This is the image I made.

**[02:32:40]** This is the repository, this is the tag, this is the image ID, created eleven days ago, and this is the size.

**[02:33:01]** If I have images like this and want to know what is inside them, I use `docker image inspect`.

**[02:33:15]** `docker image inspect`, or `docker container inspect`, or `docker network inspect`.

**[02:33:51]** You get a JSON file with everything related to that image.

**[02:34:02]** Created, commit, the commit message, the configuration: hostname `hadoop`, the exposed ports — the ports I declared while building the image, which must be opened when a container runs from it.

**[02:34:52]** For the HDFS stack, that is this port and that port.

**[02:34:59]** You also find environment variables, and the command.

**[02:35:07]** If I inspect a container, under `Cmd` you find the command: `bash` and the bootstrap script.

**[02:35:47]** The same way, `docker container inspect` with the container ID, and it gives you a JSON file with everything related to that container.

**[02:36:14]** `docker inspect` — you get very similar information to what was in the image.

**[02:36:26]** Status: exited, running, paused, restarting.

**[02:36:36]** The driver used, the platform — Linux — and the network settings.

**[02:36:54]** In the network settings you find everything, including the IP address of the container.
