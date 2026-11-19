# English Transcript - Storage

Session: 03:47:31 to 04:22:22
Source: machine transcription of Egyptian colloquial Arabic, translated to English.
Note: `[unclear]` marks places where the transcription itself was unintelligible. Commands spoken aloud were reconstructed from context, not read back verbatim.

---

**[03:47:31]** So storage lives as long as the container and dies with the container when the container is removed.

**[03:47:35]** But many applications need read-write access: they need to write to storage, and that storage must be separate from the container's filesystem.

**[03:47:47]** That is why Docker added drivers that let the container write to storage outside itself.

**[03:48:01]** Before we get into that, let us talk about the two kinds of storage in a container: non-persistent data and persistent data.

**[03:48:11]** Non-persistent data is what we described before — data whose lifetime is the lifetime of the container itself.

**[03:48:16]** An example is what we saw when we copied a file from the Docker host into a Docker container.

**[03:48:23]** The file goes inside the container, but if you remove that container, the file goes with it.

**[03:48:29]** Why does that happen? Why does the data the container creates inside itself die with the container?

**[03:48:39]** If we go back to the architecture of the image: when you pull an image, for example a Python image, the image consists of read-only layers.

**[03:48:44]** The layers are filesystems, and the image is entirely read-only layers.

**[03:48:56]** When you create a container from that image, what happens is that one extra layer is created.

**[03:49:03]** That extra layer is added on top of the image's layers, and that is what the container actually is.

**[03:49:11]** The container is just an additional layer on top of the layers pulled from the image.

**[03:49:16]** That layer is where you write: you create files, you write to them, you produce the application's logs —

**[03:49:23]** the logs of nginx, of Python, of whatever it is.

**[03:49:25]** This layer has the same lifetime as the container and is non-persistent.

**[03:49:31]** It is created as a folder on the Docker host.

**[03:49:36]** As long as the container exists — started, stopped, paused, anything — that folder exists.

**[03:49:44]** When you remove the container, that layer, the whole folder, goes away. Its lifetime is bound to the container's lifetime.

**[03:49:51]** Let us see this in action.

**[03:50:26]** I go in as superuser.

**[03:50:28]** Inside `/var/lib/docker` there are a few directories that matter to us:

**[03:50:35]** among them `containers`, `image`, `overlay2`, and `volumes`.

**[03:50:40]** `overlay2` is now the storage driver.

**[03:50:44]** On Linux, Docker ships with certain storage drivers, just as it ships with different network drivers.

**[03:50:53]** Because the container needs to write to storage —

**[03:51:00]** the same way networking needed a driver, storage needs one too.

**[03:51:04]** The driver used by default is the preferred one: `overlay2`.

**[03:51:10]** They also have an overlay driver for networking, but it is a different thing.

**[03:51:13]** On the storage side it is called `overlay2`.

**[03:51:20]** We will see the idea we are talking about.

**[03:51:54]** Here we have a CentOS image: a single-layer image.

**[03:51:59]** It has only the one layer.

**[03:52:01]** If I go back here and run `ls` again...

**[03:52:06]** Now the folder has changed — there is another folder here.

**[03:52:12]** It has this long name of hex characters.

**[03:52:14]** If you go into it...

**[03:52:16]** this folder, something like `9a8...`.

**[03:52:18]** And now there is a directory called `diff`. If you go into `diff`, there is something like the Linux operating system's directory tree.

**[03:52:32]** This is the layer: when you create a container from that image, Docker copies it and it becomes the container's copy-on-write layer, its read-write layer.

**[03:52:46]** Let us see this.

**[03:52:55]** [unclear]

**[03:53:01]** I say `docker run -it`,

**[03:53:09]** `docker run -it`

**[03:53:12]** `--name`

**[03:53:13]** let us give it a name,

**[03:53:15]** `centos`, from the CentOS image, and `bash`.

**[03:53:25]** Now we have created a container from the CentOS image, and the container is running.

**[03:53:33]** Now I go back to the overlay directory and look.

**[03:53:38]** I type `cd` again.

**[03:54:50]** This is the file in the CentOS container.

**[03:55:23]** Now there is a folder called `tmp`.

**[03:55:25]** If I go into `tmp`...

**[03:55:27]** there is a file there.

**[03:55:30]** I will `touch` a file.

**[03:55:32]** And as you would expect, we see it.

**[03:55:36]** The things I do inside that container —

**[03:55:42]** the changes I make inside the container —

**[03:55:46]** are really a directory on the Docker host.

**[03:55:51]** The container accesses that directory

**[03:55:54]** and makes changes inside it.

**[03:55:57]** Whatever I change, the changes go to that place.

**[03:56:00]** And that is the layer: the read-write layer.

**[03:56:05]** As long as you are inside the container, while it is running, there is no problem.

**[03:56:08]** Get out.

**[03:56:20]** The folder still exists and works. If you want to stop the container, no problem — start it again and the layer is still there, everything as normal.

**[03:56:28]** The problem comes when the user removes the container: `docker container rm`, then go back and run `ls`, and the whole layer goes with the container.

**[03:56:36]** That is why we said the layer created has the lifetime of the container itself.

**[03:56:54]** That is one form of non-persistent data — the idea of non-persistent data.

**[03:57:01]** And that is why anything you do inside a container stays alive only as long as the container is there.

**[03:57:07]** So we start solving the problem this way.

**[03:57:10]** First, you may have a container related to data —

**[03:57:15]** one that creates data or works on that data —

**[03:57:18]** and that data must have nothing to do with the container's filesystem.

**[03:57:21]** Or several containers that need to see the same data together,

**[03:57:24]** because there is, for example, a web server and a database server.

**[03:57:29]** The first and fastest solution is a bind mount.

**[03:57:31]** A bind mount means you mount inside

**[03:57:36]** the container a folder from the Docker host,

**[03:57:40]** and it stays visible inside the container permanently.

**[03:57:44]** Whenever something changes on the Docker host,

**[03:57:46]** it is reflected automatically inside the container.

**[03:57:48]** It is like a shared folder — very, very useful.

**[03:57:51]** How do we do it?

**[03:57:53]** Let us take an example. I think we already took one.

**[03:58:02]** If I use a Python image,

**[03:58:07]** and download Python, or take something first...

**[03:58:11]** I had this file — the one from earlier.

**[03:58:13]** If you remember, we copied it inside the container and executed it, and we said every time you change the file you have to copy it again, and every time from the beginning, to see the changes — which is obviously not practical.

**[03:58:24]** So let us do something: create a directory here called, say, `code`.

**[03:58:29]** Let us put this file inside `code` — the file inside a directory named `code`.

**[03:58:37]** A bind mount: when you create the container, you tell it to take that directory as it is into the container.

**[03:58:47]** But it is not a copy — it is mounting. The container sees a share of the directory that exists on the host.

**[03:58:57]** It is not a copy, it is a mount.

**[03:58:59]** Let us look at an example.

**[03:59:04]** I said `docker`

**[03:59:07]** `container`

**[03:59:09]** `run`

**[03:59:10]** `-it`

**[03:59:12]** and I say `-v`

**[03:59:15]** or `--volume`.

**[03:59:18]** I want it to take the `code` directory

**[03:59:22]** so it becomes a shared folder

**[03:59:24]** mounted inside the container.

**[03:59:26]** What matters here is that you write the path —

**[03:59:29]** the full path of the directory, from the host to the container.

**[03:59:35]** To do that, let us check what the path is. If I go up here, for example:

**[03:59:39]** `cd code` is the best and easiest way to get it, so take this and copy it.

**[03:59:47]** Then I say: from the host, `/home/sami/docker-work/code`

**[04:00:00]** and inside the container, `/app/code` for example. Even if that directory does not exist, Docker will create it inside the container.

**[04:00:10]** And I say `run` with, for example, `python`.

**[04:00:17]** A Python container — and I want to open bash in the container.

**[04:00:22]** Actually let it be plain Python, it does not matter.

**[04:00:55]** Then we go to the path, straight to `/app/code`.

**[04:00:57]** `/app/code`.

**[04:01:00]** And there it is: it really mounted for me

**[04:01:03]** the folder named `code`,

**[04:01:07]** and inside it there really is the `.py` file.

**[04:01:09]** So if you remember we said, for example:

**[04:01:11]** `python file.py` — no, `open /app/code/file.py`.

**[04:01:17]** `/app/code` / `file.py`.

**[04:01:22]** The file is there.

**[04:01:24]** And we execute the file.

**[04:01:38]** We run it.

**[04:01:50]** Execute it again from the same container — and the amazing thing that happened is

**[04:01:54]** that it was created directly in the Docker host's filesystem.

**[04:01:58]** It is not a copy, it is a mount.

**[04:02:01]** So we found the way, and it is called the bind mount.

**[04:02:04]** Now remove this container and open another one in its place.

**[04:02:08]** Python will still work normally, no problem, because the data — the storage — is persistent here on the host.

**[04:02:18]** And we mount it on any container.

**[04:02:20]** That is one of the ways to do persistent storage.

**[04:02:26]** But there is another, better way: a Docker volume.

**[04:02:32]** The Docker volume —

**[04:02:34]** [unclear] we have the volume, we have `/var/lib/docker`.

**[04:02:41]** A Docker volume is a directory

**[04:02:47]** created by Docker,

**[04:02:50]** but it exists in a specific place —

**[04:02:52]** the place we are in.

**[04:02:54]** Let us go to the second place.

**[04:02:56]** The second place is

**[04:02:58]** `cd /var/lib/docker`.

**[04:03:03]** It tells us there was

**[04:03:05]** a directory called `volumes`.

**[04:03:07]** If I look at `volumes` now,

**[04:03:09]** there are only a few created things:

**[04:03:11]** databases and things like that.

**[04:03:13]** There are no volumes created.

**[04:03:15]** So that we create a volume...

**[04:03:17]** Let us come here.

**[04:03:53]** There is a volume — `myvol` — so you can use it.

**[04:04:04]** Here is `myvol`.

**[04:04:12]** Now it is registered.

**[04:04:18]** It comes as a place, and it goes inside the container.

**[04:04:24]** The same way we created a container earlier:

**[04:04:27]** `docker container run -it -v`

**[04:04:35]** `--name` ... `myvol`, without any path or anything, because Docker already knows where it is.

**[04:04:44]** It knows the place, where it is on the Docker host.

**[04:04:46]** And mount it, also, at `/app/code`.

**[04:04:50]** And `python`.

**[04:04:53]** This time let me use bash — let me enter and type.

**[04:04:57]** It does not matter, we end up in the same place anyway.

**[04:04:59]** `cd /app`

**[04:05:03]** `ls` — here is `code`.

**[04:05:05]** `cd code`

**[04:05:07]** `ls` — there is nothing, because I have nothing in the volume we created on the host.

**[04:05:14]** If I go back to the host here,

**[04:05:16]** and do `cd` into the directory, and do `echo`, for example:

**[04:05:25]** `print`

**[04:05:27]** or, say, `docker volume`...

**[04:05:33]** Let us be a bit more distinctive, like this.

**[04:05:38]** So we do not confuse ourselves.

**[04:05:41]** Or leave it as it is.

**[04:05:46]** There is a file `1.py`.

**[04:05:52]** Now I have this file,

**[04:05:55]** it exists here. I go back to the container and say

**[04:05:58]** `ls` — now the file is there. And I can say

**[04:06:01]** `python file1.py` and I can execute it.

**[04:06:06]** It is the same idea, a similar idea to what we did.

**[04:06:10]** We just did it in a more persistent form,

**[04:06:12]** and also in a form that is

**[04:06:14]** more like a variable.

**[04:06:16]** As we know, when you start from any Docker host,

**[04:06:23]** you do not need to know where the directory called `code` is on the host.

**[04:06:30]** We know that every volume is created in the same place on any Docker host.

**[04:06:35]** So when you move to any other host,

**[04:06:40]** we know where that place is — it is fixed on every host.

**[04:06:44]** This form of mount is the bind mount we saw, and volumes are what `docker volume create` makes.

**[04:06:59]** We get out of here, we are done with it.

**[04:07:03]** I say:

**[04:07:05]** `docker volume`

**[04:07:07]** `ls`

**[04:07:10]** It shows me the volumes I have.

**[04:07:12]** And I can

**[04:07:13]** `ls`, and also inspect it —

**[04:07:15]** like any other Docker object.

**[04:07:17]** Other things you can do:

**[04:07:19]** even the volume that exists in

**[04:07:23]** the path under `volumes` —

**[04:07:25]** you can also mount it on

**[04:07:27]** any other external volume

**[04:07:29]** on the Docker host.

**[04:07:31]** It might point to a SAN,

**[04:07:34]** it might point to NAS,

**[04:07:36]** it might point to a cloud driver.

**[04:07:39]** This way you make your container

**[04:07:42]** see the volume as if

**[04:07:45]** — it sees the share,

**[04:07:46]** whether it exists on your host or not.

**[04:07:51]** Let us recap quickly.

**[04:07:53]** We said

**[04:07:54]** the basic idea is that the container...

**[04:08:28]** A directory with a slash in it — the container is created in the path with a slash in it — you can mount it inside the container.

**[04:08:35]** And so you separate the storage's filesystem from the container's filesystem.

**[04:08:41]** The other way is to create a volume.

**[04:08:44]** A Docker volume is a directory created inside `/var/lib/docker/volumes`.

**[04:08:52]** And you can add any third party to it.

**[04:08:56]** And so on.

**[04:08:58]** So wherever it points —

**[04:09:00]** this directory —

**[04:09:01]** wherever it points,

**[04:09:04]** whether a mount point, for example,

**[04:09:06]** or a share, for example,

**[04:09:08]** to a cloud drive

**[04:09:10]** or a storage share, for example,

**[04:09:12]** on a SAN or anything like that —

**[04:09:14]** the container will have access to it.

**[04:09:16]** We did the inspection

**[04:09:18]** to see where the path is.

**[04:09:20]** So that we can do the same volume for more containers,

**[04:09:25]** so that the containers can see the shared storage.

**[04:09:28]** That is what we did with `ls`,

**[04:09:32]** and we also did the shared volume.

**[04:09:37]** But we can do more of the sharing,

**[04:09:39]** so that the containers can read and write in the directory.

**[04:09:43]** Okay, so that was it.

**[04:09:46]** Even more, on container volumes.

**[04:09:50]** Let us move to the second of the topics here.

**[04:09:52]** Now I want to build an image from a container.

**[04:09:58]** I start with a container from a specific image,

**[04:10:00]** and I want to build my application.

**[04:10:02]** After I build my application,

**[04:10:04]** I want to be able to reuse that application on more than one host.

**[04:10:09]** Naturally, if you are a developer, or an engineer, or whatever,

**[04:10:14]** you have your development hosts.

**[04:10:16]** You create a container from a specific image, start modifying that container,

**[04:10:21]** put your data files, your code, your environment

**[04:10:25]** variables, create your directories, and so on, until

**[04:10:30]** the application is up and running. After the application is running and the container

**[04:10:34]** is doing what you want, you use that container.

**[04:10:39]** One of the options is to turn that container, after you modify it and install your deployment, into an image.

**[04:10:48]** That image is then something you can pull on more than one host, more than one environment,

**[04:10:55]** and reuse the container without redoing all the deployment work from scratch in different environments.

**[04:11:01]** One of these ways is to build a container image.

**[04:11:05]** Build a container image: start with a base image,

**[04:11:08]** and when you want to change it and turn the container, after all the modifications, into a new image —

**[04:11:14]** I will do this.

**[04:11:16]** I will treat the container like a virtual machine.

**[04:11:19]** So let us start with a small Python project,

**[04:11:22]** and it will be a simple Flask app.

**[04:11:26]** Flask is a Python framework

**[04:11:29]** that makes web pages.

**[04:11:32]** It makes web pages, or pages generally.

**[04:11:35]** It also has inside it Flask's own thing that runs a web server —

**[04:11:41]** it makes your application a web server and runs the Python code you wrote with Flask inside it.

**[04:11:47]** Personally I know nothing at all about Flask, so I used the very simple example — the Hello World — from Flask's official website. It is all there, very simple, no trouble at all.

**[04:12:02]** After that we will look properly at how it works.

**[04:12:07]** So we make a container from a Python image.

**[04:12:11]** We want `docker container run -it`

**[04:12:17]** and we name the container `python-flask`.

**[04:12:20]** We start from Python,

**[04:12:23]** and this time I want a shell,

**[04:12:26]** with the Python interpreter, because I will write code and scripts.

**[04:12:35]** I made the container, and now I am inside it.

**[04:12:40]** First thing I want to do, of course, is make sure Python is installed — it is the only thing I need, I do not need to download it.

**[04:12:45]** There is an installation already, because the Python image comes with it.

**[04:12:50]** The step after that: I want to write my code.

**[04:12:54]** Flask code — the simple Flask code.

**[04:12:57]** So that it becomes my script.

**[04:12:59]** So I say, to write:

**[04:13:01]** create a directory named

**[04:13:03]** `app`,

**[04:13:05]** and inside it I will work.

**[04:13:08]** Of course, inside containers

**[04:13:10]** there are no code editors.

**[04:13:12]** Most likely you will not find one,

**[04:13:13]** especially in base images

**[04:13:14]** like Python and Ubuntu.

**[04:13:15]** You might find something like `vi`.

**[04:13:16]** So I said, let us use `nano`, for example.

**[04:13:18]** But I need to install it. Remember, images come with what is available pre-installed.

**[04:13:26]** So we have to install it.

**[04:13:27]** If I say `apt install`, it will give me an error —

**[04:13:33]** because the Debian image, which this Python image is based on...

**[04:13:39]** In the Python image, unfortunately, the repositories for applications are not set up.

**[04:14:17]** So I download it, and step by step I start downloading my requirements and dependencies before I run my application and before I test it.

**[04:14:27]** These are requirements and dependencies, so let this upgrade finish and we continue.

**[04:14:32]** The upgrade is done, so now we say `apt install`.

**[04:14:38]** Now it knows where things are, and where to install them.

**[04:14:45]** It added the package repository on Debian, so now I know where.

**[04:14:51]** So now I say: create a file named `hello.py`.

**[04:14:57]** I will open the editor for it.

**[04:15:00]** This is the code — the one I copied from the website.

**[04:15:11]** We take a sample from here and paste it.

**[04:15:19]** This is the default code on the website.

**[04:15:24]** So that is it for the code.

**[04:15:29]** Let us just confirm it is fine — the Python code is there.

**[04:15:34]** If I run it now and say `python` and execute `hello`, it gives me an error —

**[04:15:40]** because Flask is a framework, not part of Python's standard library.

**[04:15:44]** So I have to install it.

**[04:15:46]** For Flask, I have to go and say

**[04:15:50]** `install flask`.

**[04:15:53]** It will do the Flask installation.

**[04:15:57]** After the Flask installation finishes,

**[04:16:00]** now I say

**[04:16:01]** `python`

**[04:16:02]** `execute`

**[04:16:04]** — that is `hello`.

**[04:16:06]** So now I have it.

**[04:16:08]** The container is working,

**[04:16:10]** the web server is working,

**[04:16:12]** serving Flask with "hello".

**[04:16:13]** The environment tells me: do not use this in production.

**[04:16:17]** The Flask server is not a production server.

**[04:16:19]** And it is now running and listening on the port.

**[04:16:22]** That is it — that is what we need.

**[04:16:25]** I have my installation in place.

**[04:16:28]** Of course, a lot of things in the environment can go wrong,

**[04:16:30]** and we will see how to deal with that later.

**[04:16:31]** But let us say we are done:

**[04:16:33]** we did the installation, the code, we downloaded all the requirements, we installed Flask, and we executed the command

**[04:16:41]** to make sure everything is running.

**[04:16:44]** Good. Now I want

**[04:16:46]** this whole container, after I have finished it, to be turned into an image, so that I can use this image on more than one host.

**[04:16:54]** For example, on another host, and then pull it, and run it on another machine.

**[04:17:02]** So let us exit from here.

**[04:17:06]** I typed `exit` and got out.

**[04:17:09]** The container, of course, is still there, but it is stopped.

**[04:17:13]** So I can say

**[04:17:15]** `docker commit`.

**[04:17:17]** It is very similar to git, actually — the git commands.

**[04:17:22]** So `docker commit` takes two arguments.

**[04:17:26]** The first parameter is the container.

**[04:17:32]** The first one is the container.

**[04:17:36]** The second argument is the full repository name,

**[04:17:38]** the image path.

**[04:17:42]** So it takes the container

**[04:17:44]** and makes...

**[04:17:57]** The naming does not matter, the version does not matter, the tag does not matter.

**[04:17:59]** But it is better

**[04:18:01]** to follow a convention for naming the image,

**[04:18:04]** so it is easier later when you

**[04:18:06]** push to Docker Hub.

**[04:18:08]** Execute it.

**[04:18:12]** When it finishes, I will run two commands to show you

**[04:18:15]** the image I created — and it appears on the left as well.

**[04:18:18]** You have a new image

**[04:18:19]** that was not there before.

**[04:18:22]** The image name — the repository name — is `a76/pyflask`,

**[04:18:28]** and the tag is `version1.0`.

**[04:18:32]** Now, if I delete this container, it is done.

**[04:18:38]** Now I can create a container from this new image.

**[04:18:42]** So `docker container`

**[04:18:45]** `run -it`

**[04:18:49]** `--name pyflask`, enough.

**[04:18:57]** I will write the new image name we made.

**[04:19:01]** So you can see how easy it is, so you do not have to type it all by hand.

**[04:19:07]** You can just copy from here

**[04:19:12]** and paste it.

**[04:19:14]** And remember, I need to execute bash, or

**[04:19:19]** I can start bash by executing a command directly.

**[04:19:24]** I can come up with a full command and...

**[04:19:31]** but the command executes something else entirely and comes to execute a full command.

**[04:19:40]** It is `python /app/hello.py`.

**[04:19:43]** I can say:

**[04:19:45]** `python /app/hello.py`

**[04:19:53]** And of course, if you want to see this from the host, you can export the port — say port 5000, if I remember correctly.

**[04:20:05]** That is the default. Just make sure the spacing and everything is right so it does not break.

**[04:20:12]** It is executing, the container is running, and you find that the command exported — exposed — the port. Port 5000, 5000.

**[04:20:24]** And this is a running container.

**[04:20:26]** So we see it — I open the browser

**[04:20:28]** on port 5000,

**[04:20:31]** on `localhost:5000`,

**[04:20:33]** `localhost:5000`.

**[04:20:40]** Here it is, from Flask — "Hello".

**[04:20:43]** So this

**[04:20:45]** is the image build,

**[04:20:47]** the runtime,

**[04:20:49]** the container run.

**[04:20:51]** If I wanted to [unclear], the name — I do not remember — let me check.

**[04:21:02]** The action — that was the strange thing we did.

**[04:21:08]** Its name — I will check.

**[04:21:13]** Take this and copy it.

**[04:21:16]** And go here.

**[04:21:20]** As before, it will not work.

**[04:21:22]** Okay.

**[04:21:24]** So far,

**[04:21:26]** everything is fine, no problem.

**[04:21:28]** But

**[04:21:30]** this way is not the best way. Why?

**[04:21:35]** This way, if someone else comes along and wants to modify the website —

**[04:21:41]** wants to modify the code — and says, for example, "I do not want this page" —

**[04:21:48]** what will they do? They will create another container,

**[04:21:52]** go into the container, modify the code — the `hello` code —

**[04:21:56]** hard-coded in the image, modify the code,

**[04:22:00]** save it, get out of the container, commit, and make a new image.

**[04:22:06]** And every time, a new image. Every time someone changes something, they go in, make the change, and make a new image.

**[04:22:12]** So this way is not optimal

**[04:22:14]** for the container's deployment work.

**[04:22:20]** [unclear: beginning of the next topic]
