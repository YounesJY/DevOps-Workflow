# English Transcript - Containerizing an Application

Session: 04:22:22 to 04:55:23
Source: machine transcription of Egyptian colloquial Arabic, translated to English.
Note: `[unclear]` marks places where the transcription itself was unintelligible. Commands spoken aloud were reconstructed from context, not read back verbatim.

---

**[04:22:22]** So this way of working is not optimal for deploying the container.

**[04:22:28]** There is no better way — more practical, more efficient — than building images.

**[04:22:39]** It reaches the same result, and it is much easier to modify: change the file, create another image, and so on.

**[04:22:50]** Remember the steps we did to build that new image.

**[04:22:53]** We went into the container, installed an editor, ran an update, installed the editor, then installed Flask with pip, imported the Flask framework — all those steps by hand.

**[04:23:23]** Instead of doing all of that every time, we can use an instruction file: a plain text file that tells Docker what to do. You tell the Docker engine what to do so it builds the same image —

**[04:23:34]** without creating a container, downloading an image, going into the container, running an update and installing everything.

**[04:23:43]** You write an instruction file, and it is even simpler than a script.

**[04:23:48]** The idea is that I tell Docker what to do without telling it how, step by step.

**[04:23:57]** Just an instruction file: for example, which base image, run this command, change this environment variable, change the working directory,

**[04:24:09]** and when you open a container, open it from this command.

**[04:24:13]** Instead of me doing all of that by hand.

**[04:24:17]** This is what we want to see, and this is what it is called: the Dockerfile.

**[04:24:21]** Let us see how, with a Dockerfile, we can do the same thing we just did, but in a neater and more efficient shape.

**[04:24:32]** We do this through a file called `Dockerfile`.

**[04:24:35]** The file is written like this.

**[04:24:37]** `Dockerfile`, with no extension and nothing else — you will notice it in your editor as plain text.

**[04:24:41]** [unclear]

**[04:24:45]** The file is very, very easy.

**[04:24:49]** It may look a little difficult at first,

**[04:24:51]** but once you get into it,

**[04:24:53]** you find the subject easy and it goes with you.

**[04:25:03]** So let us take a very simple picture of what we did.

**[04:25:38]** [unclear: working in the editor]

**[04:26:10]** We can add empty lines and we can add comments.

**[04:26:14]** For example, before this line I can say: this is to —

**[04:26:19]** a Python image.

**[04:26:24]** So I can add a comment.

**[04:26:25]** I can leave empty lines freely,

**[04:26:27]** but pay attention to one point:

**[04:26:28]** each instruction has to be on its own line,

**[04:26:30]** one after another — they are executed in order.

**[04:26:33]** This one first, then this, then this, then this.

**[04:26:35]** So pay attention: the order matters.

**[04:26:39]** For example, you cannot execute a command and then create the directory you want to execute it in.

**[04:26:47]** So we go one by one, in the same order as if you were doing it from inside a container.

**[04:26:51]** The first thing is the image: `FROM python`.

**[04:26:55]** The next step is `WORKDIR`. The `WORKDIR` instruction tells Docker to change directory to the directory named `/app`.

**[04:27:07]** Pay attention: `/app` may not already exist in the image.

**[04:27:17]** If the directory does not exist, it creates it —

**[04:27:20]** it does `mkdir /app`

**[04:27:23]** and then `cd /app`.

**[04:27:26]** After that, you are in that directory.

**[04:27:29]** You are standing in the terminal in that directory.

**[04:27:33]** The next step is `COPY`. It copies any content from the directory you are standing in into the container.

**[04:27:43]** The directory I am standing in is the one that has the Dockerfile, `hello.py`, and `requirements.txt`.

**[04:28:24]** [unclear: copy to another directory]

**[04:28:31]** If the file is inside a subdirectory, you have to reference it, for example `code/requirements`.

**[04:28:42]** The `.` means the current directory — which is `/app`.

**[04:28:46]** After copying the requirements into `/app` inside the container — inside the image, now —

**[04:28:56]** the next step is to run `pip install -r requirements.txt`.

**[04:29:02]** The requirements file holds the modules, frameworks, or packages I want to import.

**[04:29:09]** Why this file? I could have written `pip install flask` like I did by hand.

**[04:29:17]** Of course you can.

**[04:29:18]** But which is better?

**[04:29:20]** Instead of having to modify the Dockerfile,

**[04:29:24]** or modify inside the image — inside a container —

**[04:29:25]** put all the installation requirements outside.

**[04:29:28]** This is a way of doing

**[04:29:31]** dependency management

**[04:29:33]** for your environment.

**[04:29:36]** In the future you may need to change this Flask version, for example from one version to another.

**[04:29:41]** You change it in the requirements file.

**[04:29:44]** You can say, for example, Flask version 2.0.2.

**[04:29:49]** So you can change those versions.

**[04:29:53]** It is better to keep this outside the image itself:

**[04:30:02]** I install the requirements,

**[04:30:04]** whatever they are, Flask and so on.

**[04:30:06]** The next step is a second `COPY`.

**[04:30:08]** Copy what? Copy `hello.py`.

**[04:30:14]** `hello.py` is in the same build context,

**[04:30:16]** in the same directory I am building from.

**[04:30:18]** And the current working directory is still

**[04:30:21]** `/app`.

**[04:30:23]** Remember, if I change that here,

**[04:30:25]** or change the working directory,

**[04:30:27]** it changes the container.

**[04:30:30]** Imagine you are the container.

**[04:30:37]** After the copy,

**[04:30:39]** we set the runtime.

**[04:30:52]** The last thing, to specify the runtime.

**[04:31:29]** It must execute inside the image.

**[04:31:33]** The image must have a command that runs inside it.

**[04:31:40]** If the shell is closed, for example,

**[04:31:43]** "execute what?" — the shell is closed to begin with.

**[04:31:48]** There are commands, instructions in the Dockerfile, that do not execute at all

**[04:31:54]** until the container runs.

**[04:31:59]** When you start a container from this image,

**[04:32:02]** those things

**[04:32:04]** only run at the container's run time.

**[04:32:08]** They are stored while you build the image,

**[04:32:11]** and when you create a container from it,

**[04:32:13]** the first thing executed in the container is that command.

**[04:32:17]** And usually it is the only thing, because

**[04:32:19]** a container is a single process running.

**[04:32:24]** If you have things like these

**[04:32:28]** that do not execute until you create a container,

**[04:32:31]** they are baked into the image itself.

**[04:32:33]** They exist in the image's metadata.

**[04:32:36]** The image has its layers and its metadata.

**[04:32:40]** And the instructions

**[04:32:42]** make changes.

**[04:33:15]** Any instruction that changes the filesystem creates a new layer.

**[04:33:24]** How does Docker do this?

**[04:33:28]** We will see when we execute and build the image.

**[04:33:32]** We will see how Docker does this and look at the output.

**[04:33:36]** So now we have the steps, nearly the same steps we did.

**[04:33:43]** I start with the Python base image,

**[04:33:46]** create a directory and change into it,

**[04:33:49]** install Flask —

**[04:33:54]** the module or framework —

**[04:33:57]** I wrote the code before that,

**[04:34:01]** and told it to copy the file inside.

**[04:34:04]** I did not need to go inside the image, install the modules, write them, and copy-paste code. I wrote the code on the side and copied it into the image.

**[04:34:13]** Then I said: when I create a container from the image I built, expose port 5000 and run this command.

**[04:34:27]** Let us see this in action.

**[04:34:29]** To tell Docker to build an image based on the instructions in this Dockerfile,

**[04:34:37]** we say `docker build`.

**[04:34:42]** After `docker build`, I have to give the image name, like we did with `docker commit`.

**[04:34:46]** When we finished the container, got out, and ran `docker commit`...

**[04:34:49]** Here I say `docker build`, and I give it the tag of the image.

**[04:34:54]** The image was named `a76`,

**[04:35:00]** and that was version 1.

**[04:35:02]** So I say `a76`,

**[04:35:04]** slash,

**[04:35:06]** `pyflask`.

**[04:35:08]** The same name exactly, but this time I change the tag

**[04:35:10]** to 1.1.

**[04:35:12]** And after that I have to give it a context.

**[04:35:14]** I have to tell it where to build from.

**[04:35:16]** Where is the Dockerfile you are building from?

**[04:35:18]** There are several ways.

**[04:35:20]** The nice thing about Docker:

**[04:35:22]** you can

**[04:35:24]** point it to

**[04:35:26]** the build location in more than one way.

**[04:35:28]** So I say `.` — the same folder I am standing in.

**[04:35:32]** It looks for

**[04:35:34]** a Dockerfile named `Dockerfile`.

**[04:35:36]** If it finds one, fine.

**[04:35:38]** You can also give it

**[04:35:41]** a GitHub location.

**[04:35:43]** Say: go to the GitHub repository

**[04:35:45]** and from inside that repository find the Dockerfile and build the image.

**[04:35:49]** This does very nice things.

**[04:35:52]** The Dockerfile might be in a tarball,

**[04:35:55]** and you build the image from the Dockerfile inside the archive.

**[04:36:05]** You have several options.

**[04:36:07]** These are some of the great things in Docker,

**[04:36:10]** and they are what makes collaboration between Docker and GitHub possible.

**[04:36:18]** Execute.

**[04:36:24]** Let us see one of the steps

**[04:36:27]** so we understand the build.

**[04:36:33]** First of all,

**[04:36:41]** to run `docker build`,

**[04:36:44]** the command is sent to the Docker daemon.

**[04:36:47]** The first step:

**[04:36:48]** Step 1 of 7.

**[04:36:49]** From Python.

**[04:36:51]** So the first thing

**[04:36:52]** is to create a layer.

**[04:36:55]** What does that layer represent?

**[04:36:57]** The pull of the Python image.

**[04:37:00]** The next step:

**[04:37:01]** `WORKDIR`.

**[04:37:02]** Since the directory may not exist,

**[04:37:05]** it creates another layer.

**[04:37:08]** Where does it create these layers?

**[04:37:13]** In intermediate containers.

**[04:37:16]** Every time it needs to make a change,

**[04:37:18]** it needs a layer.

**[04:37:20]** These layers are handled like this:

**[04:37:22]** it does exactly what you did by hand when we built the image.

**[04:37:31]** You did it inside a container, made the change,

**[04:37:36]** and after all the changes you got out of the container

**[04:37:40]** and built an image, a commit of the image, based on that container.

**[04:37:45]** That is roughly what Docker does in the background. But it does it so that every

**[04:37:49]** instruction you write that changes the filesystem is captured

**[04:37:53]** and becomes a layer. Whereas what you did, and then committed, all happened in the copy-on-write

**[04:38:03]** read-write layer — the storage driver layer we talked about — so everything you did was one layer.

**[04:38:12]** Here it works on more than one layer.

**[04:38:15]** The first step creates a layer, the next creates another layer, then it removes the container,

**[04:38:20]** then takes those layers.

**[04:38:24]** The third step:

**[04:38:26]** `COPY requirements.txt` creates a layer.

**[04:38:28]** `RUN pip install` —

**[04:38:31]** the requirements, which installed Flask —

**[04:38:34]** creates a layer.

**[04:38:36]** And the output of the command you ran is included:

**[04:38:40]** `RUN` shows you the output of Flask, because it does not know what Flask is or how to install it.

**[04:38:47]** When the command finishes, it removes the intermediate container.

**[04:38:54]** So one by one: it creates an intermediate container, makes the change in a layer, closes the container,

**[04:39:01]** makes another change in a layer, closes the container, and so on.

**[04:39:05]** When everything is finished, that is what we have.

**[04:39:42]** One is version 1.0 and the other is version 1.1.

**[04:39:51]** Let me inspect the image.

**[04:39:54]** Look at the image inspection.

**[04:39:59]** You will find this

**[04:40:00]** is the image's metadata.

**[04:40:02]** It tells you what the image is.

**[04:40:04]** This is the image's description.

**[04:40:07]** You will find the repository name.

**[04:40:14]** Go down a little.

**[04:40:24]** [unclear: reading the metadata]

**[04:40:30]** [unclear]

**[04:40:36]** There is a command here.

**[04:40:38]** And in that command

**[04:40:40]** [unclear]

**[04:40:44]** I want to talk about the shell command.

**[04:40:48]** [unclear]

**[04:40:53]** By default it knows you want to run the shell command.

**[04:40:56]** Execute Python, whatever the file is.

**[04:41:04]** I say the exposed port — `EXPOSE 5000`.

**[04:41:10]** So the image we built earlier — look at it.

**[04:41:14]** Let me inspect the image we built earlier.

**[04:41:17]** Look at `ExposedPorts`. It did not put in its metadata that we exposed a port.

**[04:41:58]** So we run the new image.

**[04:42:00]** I say `docker`

**[04:42:05]** `container`

**[04:42:06]** `run`

**[04:42:08]** `-d`,

**[04:42:10]** so it works in the background,

**[04:42:12]** and I give the image name.

**[04:42:16]** Like we did before.

**[04:42:19]** [unclear]

**[04:42:24]** `--name pyflask`.

**[04:42:27]** And at the end the image name,

**[04:42:33]** the repository with the tag.

**[04:42:38]** Execute.

**[04:42:42]** Now it is executing, the container is running.

**[04:42:49]** And you find the port is 5000.

**[04:42:54]** [unclear]

**[04:42:55]** I forgot to add `-p`.

**[04:43:00]** Remove this container and try again, sorry.

**[04:43:06]** I come here,

**[04:43:10]** I say `-p`.

**[04:43:46]** [unclear: the page loads]

**[04:43:50]** [unclear] to finish this one.

**[04:43:53]** I come to `hello.py` and change it here.

**[04:44:08]** Save with Ctrl+S.

**[04:44:17]** Then rebuild, for example version 1.2. Execute.

**[04:44:28]** Execute the command again.

**[04:44:36]** I get an error: cancelled, waiting for container. So I stop it.

**[04:44:42]** Go, refresh.

**[04:44:49]** We changed it a little.

**[04:44:53]** So now I build a new image, and I do not need to open a container and go in and do the work. I do not need the whole film.

**[04:45:00]** Everything is in the shared storage or the build location.

**[04:45:07]** Everything that is there...

**[04:45:09]** the same build context.

**[04:45:13]** I make it a git repo and push it to GitHub.

**[04:45:16]** The image is built from it.

**[04:45:19]** When I need it, I download the image or whatever.

**[04:45:22]** Anyone can clone this repository

**[04:45:27]** and execute `docker build`

**[04:45:29]** and build the image.

**[04:45:58]** And we have the context from the book.

**[04:46:03]** We worked from it,

**[04:46:05]** but it worked with a different example.

**[04:46:07]** I calculated that example for you and left you its GitHub repository to try.

**[04:46:12]** So the idea: build your code,

**[04:46:16]** put all the code aside,

**[04:46:17]** the requirements aside,

**[04:46:18]** your dependencies aside,

**[04:46:19]** the Python scripts aside,

**[04:46:23]** as many as you want.

**[04:46:25]** Then the build context, the image, and so on.

**[04:46:28]** Then you point it at the files it needs to copy.

**[04:46:32]** Every directory: you can put all the code, the data, everything in a directory.

**[04:46:36]** The whole thing

**[04:46:37]** inside your container.

**[04:46:40]** These are the steps in general:

**[04:46:44]** you write your code,

**[04:46:46]** you make the Dockerfile like we did,

**[04:46:49]** you build from it, create a container, make sure everything is fine,

**[04:46:55]** then push it to the registry, for example Docker Hub.

**[04:46:58]** [unclear]

**[04:47:00]** You can take more of these parts,

**[04:47:04]** because you will have more of them.

**[04:47:07]** [unclear]

**[04:47:10]** But there are many tricks

**[04:47:12]** you have to deal with.

**[04:47:14]** [unclear] the tricks you have to deal with,

**[04:47:17]** and you have to write them as we go.

**[04:47:19]** The idea is to shift your thinking:

**[04:47:21]** switch the context to thinking

**[04:47:23]** in terms of building an image or building a container.

**[04:47:26]** It is the idea of build, container, and runtime.

**[04:47:30]** That is the direction to focus on.

**[04:47:34]** Another point to focus on:

**[04:47:36]** `docker build` builds a container and deletes it.

**[04:47:41]** Every time it builds a container and deletes it.

**[04:47:44]** You have to keep that in mind: when it deletes it,

**[04:47:45]** if you need something from it to move with you to the new one...

**[04:47:48]** I know it is a bit confusing,

**[04:47:50]** but we will focus on it more,

**[04:47:52]** and talk about it more

**[04:47:53]** when we go into the instructions in more detail.

**[04:47:55]** Here is an example for you, and I left you the GitHub repo — [unclear: name], JavaScript.

**[04:48:05]** He wrote the code, wrote a Dockerfile for JavaScript,

**[04:48:14]** a simple thing that works with Node.js: starts from a Node image, downloads Node, and downloads...

**[04:48:25]** So this JavaScript code at the end runs and that is it — simple.

**[04:48:30]** Exactly because we started with JavaScript and Node.js, and here we did it with Python and Flask.

**[04:48:36]** Exactly, not much different.

**[04:48:39]** Connect it to the context; we work in the same channel here.

**[04:48:47]** In the image, the very first line is `FROM node`.

**[04:48:52]** That is the first line in his Dockerfile.

**[04:48:55]** That is the base layer.

**[04:48:58]** After that, `RUN npm install`.

**[04:49:01]** `npm` is the package manager for Node,

**[04:49:06]** like `apt` for Ubuntu and Debian.

**[04:49:09]** So after `FROM node`

**[04:49:12]** it runs `npm`.

**[04:49:15]** Then it copies everything in the build context to `/src`

**[04:49:21]** in the Alpine image.

**[04:49:24]** Here pay attention: that directory must exist.

**[04:49:27]** `COPY` will not create the directory for you,

**[04:49:29]** so make sure of it.

**[04:49:30]** If it does not exist and you need it, create it first.

**[04:49:33]** Then `npm start`.

**[04:49:37]** And at runtime it runs the JavaScript.

**[04:49:51]** Then you give the tag,

**[04:49:55]** as we discussed before,

**[04:49:57]** and that makes it easy to push afterwards.

**[04:50:04]** Then you run the container

**[04:50:07]** exactly like `docker container run -it`,

**[04:50:07]** and you give the ports and the name, and at the end the image name you created.

**[04:50:19]** So in general, the context, the instructions, anything you need...

**[04:50:29]** We will talk about multistage in a section,

**[04:50:33]** before section 1 [unclear].

**[04:50:36]** Let us review what we did in this Dockerfile and what we did.

**[04:50:40]** We pulled the Python image,

**[04:50:44]** then ran the instructions so it does them,

**[04:50:48]** and we said any instruction that makes a change creates a layer.

**[04:50:53]** Let us see that in action, whether it happened or not.

**[04:51:58]** [unclear]

**[04:52:00]** We have the Python image.

**[04:52:03]** If you inspect it,

**[04:52:06]** look at the image down at the bottom: the layers of the Python image.

**[04:52:12]** Let us take these layers

**[04:52:17]** and save them to a file.

**[04:52:21]** Save, for example, to a file `diff`.

**[04:52:25]** Paste the layers there.

**[04:52:27]** Then go back to Docker and look at the image I built.

**[04:52:31]** Inspect it to see whether the layers are connected.

**[04:52:37]** I find some layers here too.

**[04:52:39]** Take those layers as well,

**[04:52:41]** like I did with Python.

**[04:52:45]** And compare them with `diff`.

**[04:52:47]** [unclear]

**[04:52:52]** This is honestly a bit strange.

**[04:52:54]** These layers are the layers

**[04:52:56]** at the top:

**[04:52:58]** they are the Python image layers,

**[04:53:01]** and these are the new pyflask image layers.

**[04:53:05]** So the build is a bit like this, but here there are nine images.

**[04:53:11]** So the pyflask image has nine images.

**[04:53:14]** The new image has — 11, 23, 13, 11, 13 — thirteen layers.

**[04:53:23]** One important thing here:

**[04:53:26]** if I select a layer,

**[04:53:29]** look at this layer, the first layer in the Python image.

**[04:53:36]** The first layer in Python is functions [unclear].

**[04:53:42]** It takes the same layers as the Python image, and starts building on top of them.

**[04:53:46]** I expect that if I select the first one, it is here.

**[04:53:50]** If I select the second layer, it is here.

**[04:53:52]** Until I select the ninth layer, it is here.

**[04:53:55]** And after the ninth layer, there are four more layers that were not there before.

**[04:54:02]** Those are the layers created by the instructions we talked about:

**[04:54:07]** `WORKDIR` because it created a directory,

**[04:54:09]** the `COPY` and `RUN` for Flask, and the `COPY` for the requirements.

**[04:54:13]** I wanted to clarify this point, and I think it is clearer now — how Docker works with Dockerfiles, or how it builds images based on Dockerfiles.

**[04:54:27]** Let us dig a bit into Dockerfiles,

**[04:54:29]** because there are important points to talk about.

**[04:54:31]** There is still more on Dockerfiles —

**[04:54:33]** there are many instructions,

**[04:54:37]** but there are considerations to take into account,

**[04:54:39]** and you have to practice a lot,

**[04:54:42]** try, fail, try again, search, and find the problem. That is normal.

**[04:54:47]** But I am convinced you will not struggle much with this.

**[04:54:53]** If you work heavily on a specific image, it takes the most time.

**[04:54:58]** Most images come ready for work.

**[04:55:01]** So let us go through the commands, or the instructions, of the Dockerfile one by one.

**[04:55:07]** The first one you do is a specific image.

**[04:55:22]** A specific image — [unclear] creates extra layers.

**[04:55:29]** The extra layers are the layers pulled from the image.
