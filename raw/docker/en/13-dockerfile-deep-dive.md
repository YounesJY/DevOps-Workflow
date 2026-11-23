# English Transcript - Dockerfile Deep Dive

Session: 04:55:23 to 06:05:38
Source: machine transcription of Egyptian colloquial Arabic, translated to English.
Note: `[unclear]` marks places where the transcription itself was unintelligible. Commands and file contents spoken aloud were reconstructed from context, not read back verbatim.

---

**[04:55:23]** A base image adds layers: the intermediate containers create the extra layers, and the extra layers are the ones pulled from the image you name in `FROM`.

**[04:55:32]** You can write more than one form. For example `FROM python`, with nothing after it, and it takes the latest.

**[04:55:38]** Or you can name an image with a tag. `FROM ubuntu`, and you can add the tag.

**[04:55:47]** We already talked about image names: either the name alone, or the name with a tag.

**[04:55:53]** It does not have to be an official image such as Python or Ubuntu.

**[04:56:31]** You can push a new image with the same version, and it overwrites what is on the repository.

**[04:56:42]** Then you have to be careful: the image you have been using all along may have changed under you.

**[04:56:47]** That happens especially when the repository or the registry is not official, such as my own account.

**[04:57:28]** Go to the repository itself, open the Tags tab, and look at the image properties. You will find the tags and their digests there.

**[04:57:38]** There are several methods. The first is to pull it and keep the digest.

**[04:57:43]** The second is to use another registry, not Docker's, such as a Google registry or one of the cloud registries.

**[04:57:54]** A third is a private registry, and a fourth is a local registry, which a company can run internally.

**[04:58:06]** We may look at those later, time permitting.

**[04:58:09]** You can start your Dockerfile `FROM scratch`.

**[04:58:13]** `scratch` is not an image name you can pull. It is literally scratch: an image with no layers at all.

**[04:58:20]** All that is in it is the kernel of the operating system you are building on, and you put whatever you want into that image.

**[04:58:28]** It is as if you started a Dockerfile from zero layers.

**[04:58:32]** That is the `FROM` instruction.

**[04:58:36]** Next are `WORKDIR`, `COPY`, and `ADD`.

**[04:58:40]** `WORKDIR` changes the directory. It sets the current working directory that you work in, or that the build steps execute in.

**[04:58:49]** If the directory does not exist, it creates it in one step, like `mkdir` and `cd` at the same time.

**[04:59:01]** The second form is relative. If you are already in a working directory and you do not give a path with a leading slash, it treats the directory as relative to the current one.

**[04:59:10]** So it is as if the path were under `/app`.

**[04:59:14]** The final result of two commands in a row, `WORKDIR /app` and then `WORKDIR subdir`, is `/app/subdir`.

**[04:59:26]** `COPY` and `ADD` are nearly the same, with one difference: `ADD` adds something extra.

**[04:59:31]** `COPY` always copies files or directories, and it always copies from the build context: the folder or directory you built from, the one that contains the Dockerfile.

**[04:59:47]** It has more than one form. You can say `COPY hello.py /app/hello.py`, and make sure the name is the one you want.

**[05:00:00]** If you are copying a set of files into a directory, make sure to put the slash at the end. If you do not put the slash at the end, it will think this is a file name, and it will rename the files.

**[05:00:14]** Here I give it several files: this file, that file, and that file, and at the end the destination directory.

**[05:00:27]** You can also use wildcards. Copy everything ending in `.py`, or copy the whole directory.

**[05:00:45]** [unclear: reading the file]

**[05:01:15]** The file names are in quotes. This is the exec mode, and this is the shell mode.

**[05:01:26]** The shell way is when you write a command on a shell. The exec way is when you pass the instruction directly.

**[05:01:33]** The file in quotes, then the second file, then the third file, and at the end the directory you are copying to. That is for `COPY`.

**[05:01:42]** `ADD` is another thing. There is a big difference here.

**[05:01:48]** One of the things you have to watch with copying is that you do not want to copy everything.

**[05:01:57]** There are files you do not want to copy, including the Dockerfile itself. I do not want to copy the Dockerfile into the container; it has no business there.

**[05:02:05]** You can create a file in the build context called `.dockerignore`. That is its name.

**[05:02:14]** It is like `.gitignore`. When you stage a group of files, you exclude some with `.gitignore`. Docker has the same thing: `.dockerignore`.

**[05:02:28]** You put it in the context and write file patterns.

**[05:03:03]** That is a set of patterns. The documentation has many templates, and you can use the same patterns as `.gitignore`.

**[05:03:15]** That is `COPY`.

**[05:03:17]** `ADD` is the same idea exactly, but `ADD` is used for something else: it copies files that are not in the build context.

**[05:03:59]** [unclear] the shell.

**[05:04:04]** Even the shell in the Dockerfile. By default, when you give a command, as you saw in `RUN`, it uses the standard shell: `/bin/sh -c`.

**[05:04:20]** Often you need to change that. I do not want `sh`; I want bash, because bash is the shell you work with on Linux, and the behavior of command execution differs.

**[05:04:40]** In bash, for example, when you type a pipeline and the first command fails, the whole command fails and returns an error.

**[05:04:55]** In `sh`, it considers the command successful if the last command after the pipe succeeded, even if an earlier one failed.

**[05:05:02]** That is why many people prefer not to work with the default shell and to use bash, or another shell whose behavior they understand well.

**[05:05:15]** With this track you have to be careful: you need to understand the commands you run.

**[05:05:28]** From here on, the power of the Dockerfile is the build context.

**[05:05:35]** During build time, all these commands are considered to run under `/bin/sh`, not the shell you are used to.

**[05:05:52]** A trick: you can use Python itself as an executable, and Python has an interactive shell. It is a REPL mode, which is a shell in its own way.

**[05:06:08]** Python, BusyBox, and many of these components have an interactive shell. You can use the interactive shell of the component.

**[05:06:19]** The default shell of the Dockerfile is something else.

**[05:06:26]** `RUN` is one of the things you have to know well, because it can do strange things.

**[05:06:38]** The important part: `RUN` executes commands. By default it executes in the standard shell; to change that you must use `SHELL`, for example bash.

**[05:06:48]** The second point: `RUN` differs from a normal shell in that it cannot take input. You have to be aware of that and test the command you are going to run, because it runs without any input from the user.

**[05:07:32]** [unclear: a difficult point about the build]

**[05:07:35]** For example, Stack Overflow, and being able to search well.

**[05:07:39]** You will find many people who have hit the same problem and asked for help.

**[05:08:00]** Put `SHELL` before this, and pay attention to order. Order matters in 99% of the commands in a Dockerfile.

**[05:08:10]** Order matters very much because Docker executes them one after another. The first thing must be `FROM`, so it knows which image the intermediate containers are built on.

**[05:08:56]** [unclear: execution in the example]

**[05:09:09]** In Docker's documentation they always tell you to use exec mode, not shell mode.

**[05:09:17]** Because many times the shell you expect is not there. The shells that exist in the base image you inherit from may not be what you think.

**[05:09:27]** You may work from a base image that has no shell at all: no standard shell, no bash.

**[05:09:33]** The correct thing is to test inside the image first. You must know your image from the inside, or understand it and test the command from inside a container, as we did the first time with the build and commit.

**[05:10:15]** Anything that comes after the command is the arguments. In the end Docker takes all of it as one line and executes it.

**[05:10:25]** For example, `RUN echo "some command"` and the arguments. That is an execution in shell mode.

**[05:10:32]** [unclear: an example file in the staging file]

**[05:10:37]** The command after that is another line, and the execution happens in order.

**[05:11:14]** [unclear: copying and importing, running a virtual machine]

**[05:11:18]** `RUN` is what you do while you are building the template. Whoever opens it later sees the final result of everything, in order.

**[05:11:32]** It does not execute when I import the virtual machine. It has already executed and is closed.

**[05:11:39]** During the build, as you saw in the small example, the output of `RUN` appears in the output of `docker build`.

**[05:11:54]** That helps you debug. If one of these commands fails while building, the whole image does not build.

**[05:12:06]** If you want to see exactly where it failed and what the shell output was when the command failed, you can add a debug command from time to time.

**[05:12:21]** Make sure things are fine. For example, `apt update`, or something like that.

**[05:12:30]** Then install the JDK, then install Java.

**[05:12:35]** `RUN java -version`. It should print the Java version.

**[05:12:40]** When I run the next command, it needs Java.

**[05:12:46]** I do not know whether it failed. Maybe Java is in the installation that I did.

**[05:12:52]** The installation was correct, I downloaded the Java binaries, extracted them, and it was not right.

**[05:13:00]** I did not see the output. I did not see it.

**[05:13:03]** But I can add `java -version` here to see the output while Docker builds, so when it fails later I know the problem was not Java. If Java was not downloaded for some reason, the output says "who is Java? I do not know Java." Then when the build fails, I know there is a difference in the result.

**[05:13:26]** That is one of the things you can do. It is a simple form of build debugging.

**[05:13:38]** Those are examples of `RUN` execution.

**[05:13:45]** `RUN` creates layers. It creates intermediate containers and layers. `WORKDIR` creates layers, `COPY` creates layers, `ADD` creates layers. Anything that changes the container's filesystem creates a layer.

**[05:14:01]** Now the metadata side.

**[05:14:06]** Some instructions in the Dockerfile change nothing in the image's filesystem and nothing at runtime.

**[05:14:20]** They are just information. Volume info, for example. You can search with it and filter with it.

**[05:14:35]** For example, there is an instruction called `LABEL`. A label is just a label, nothing more.

**[05:14:43]** It says, for example, that this image belongs to such-and-such. You will find this information in the image inspection.

**[05:14:52]** When you run `docker image inspect`, you will see it. You can search and filter with it.

**[05:15:02]** It does not affect anything inside the image, nor outside it.

**[05:15:06]** Some metadata does affect the image, such as `ENV`.

**[05:15:14]** `ENV` configures environment variables. If you run `env` normally, you see the variables.

**[05:15:19]** For example, in the container image we built earlier, with Bash and so on.

**[05:15:27]** If you want to configure the environment, for example...

**[05:16:32]** It is related to the terminal you open, the profile. If the terminal is opened...

**[05:16:45]** It is not hardcoded. It is not static.

**[05:16:49]** When I run the second `RUN`, what happens is that a new layer is created. From time to time, to make these layers, Docker creates intermediate containers, as we saw.

**[05:17:01]** Every time it creates an intermediate container, and then removes it. What happened to the shell that executed the command?

**[05:17:10]** When the shell is closed, the process that ran the command is terminated.

**[05:17:16]** What process? The intermediate container's shell. It runs the command, then the shell process is removed when the container is removed.

**[05:17:29]** When the shell process is closed, every environment variable you defined with `export` dies with it.

**[05:17:39]** So that method does not work. `export` works normally on Linux, but it does not work with us here in Docker.

**[05:17:45]** The solution is to use an instruction called `ENV`.

**[05:17:48]** The `ENV` instruction is metadata. It is part of the metadata, so it is carried across the whole image, across all the layers and all the intermediate containers created during the build.

**[05:18:08]** So it is the way I define variables. There are two ways to define them.

**[05:18:13]** The first is to say `ENV` and then the name, space, and the value. But that defines only one variable.

**[05:18:22]** If I want more than one variable, I can say the variable name equals the value, for example `SQL_PASSWORD=password`, and so on.

**[05:18:34]** If it is only one, I do not need the equals sign.

**[05:18:37]** Another way is to use an existing variable.

**[05:18:43]** [unclear: existing variables during execution]

**[05:19:18]** This is the image I used. You can take it from Python. Python is based on a Debian image.

**[05:19:26]** All the metadata in the Python image, written before `FROM`, is inherited inside the Dockerfile, inside the rest of the layers you create.

**[05:19:38]** We also said the difference between an image and a container is like the difference between a class and an object.

**[05:19:47]** When we say, for example, `PATH` equals `PATH` plus something like `/app`.

**[05:19:51]** The `PATH` variable is all the variables that exist in the path inherited from `FROM`, from the image in `FROM`.

**[05:20:01]** If you install Hadoop, the things in the path will be the Hadoop path and so on. If it is Python, they will be all the Python things in it.

**[05:20:45]** For example, you can append to `PATH` another path such as `/app`. There is another way too, present in bash and Linux in general.

**[05:20:57]** The brace mode: instead of saying dollar sign and the variable name, put the variable name inside curly braces.

**[05:21:05]** That exists. One of the most common examples is adding to the container's shell.

**[05:21:43]** If you notice, all the containers we worked on, almost all of them, or specifically all of them, used the root user account.

**[05:21:55]** Every container we made was always root. That is fine, but sometimes people do not like it.

**[05:22:02]** They want the image they created to use a user account during the image build.

**[05:22:09]** I want it to be a normal user account, not the superuser, not root.

**[05:22:16]** How do I do that? There is a problem.

**[05:22:19]** The problem is that many base images, official images such as Ubuntu, Python, and others, come without the user authentication subsystem.

**[05:22:32]** So you cannot create a user, cannot create a user, cannot modify the UID and GID and change permissions and so on.

**[05:22:43]** Many images come without that subsystem.

**[05:22:46]** The solution is to use an instruction called `USER`.

**[05:22:52]** The `USER` instruction helps you change the user account that will work during the build.

**[05:23:00]** Create a group, call it a master group, and put the user account named `hadoop` in the group named `hadoop`.

**[05:23:13]** I say `USER hadoop`.

**[05:23:17]** When you say `USER hadoop`, it is as if you ran `su hadoop`.

**[05:23:27]** The account I created is `hadoop`, because the command that switches the user is `su`. If the user does not exist in all images, as we said, the subsystem is not present in every image.

**[05:23:40]** Linux images usually have it; if not, you have to add it.

**[05:23:46]** That is how it is used. To try it, come here.

**[05:23:52]** For example, a Python image, and a Dockerfile with only Ubuntu.

**[05:24:07]** Ubuntu, `RUN groupadd`, and so on. You have to put them.

**[05:24:13]** The Dockerfile, and you try to build the image and execute. While building, you will see the output of `id`.

**[05:24:22]** `id` brings everything related to the user and groups: their IDs and so on.

**[05:24:29]** When you build the image, you should see the output during the build to check the user ID.

**[05:24:45]** [unclear: many things]

**[05:24:47]** I try to simplify as much as possible.

**[05:24:50]** There is an instruction called `ENTRYPOINT` and an instruction called `CMD`. They almost do the same thing.

**[05:24:59]** This thing executes a command. When you write a command...

**[05:25:09]** `ENTRYPOINT` and `CMD` do not run during the image build.

**[05:25:17]** They put metadata into the image.

**[05:25:23]** They tell Docker: when you create a container based on this image, the first command to execute is this one.

**[05:25:30]** `ENTRYPOINT` and `CMD` make the command that runs the container.

**[05:25:34]** We made the interactive shell of the Python container. The Python image opens the Python REPL for us. How does it know that when I run a container from the Python image, it should open a Python REPL?

**[05:25:56]** The Python container is, at the end of the day, a Linux container.

**[05:26:30]** In the image metadata there is the `CMD` command.

**[05:26:33]** `CMD` is `/bin/sh -c`, and at the end `CMD` executes Python 3.

**[05:26:49]** It is as if it says: Docker, when you create a container based on this image, and there is no interactive mode because the user did not write any command, if they just say `docker container run -it image` and nothing else, automatically open Python 3 and run the Python 3 command.

**[05:27:19]** Of course we can override this, but later. Now let us go back to `ENTRYPOINT` and `CMD` to see the real difference.

**[05:27:30]** The original `ENTRYPOINT` and `CMD` may be a little strange to you.

**[05:27:35]** The original `ENTRYPOINT` and `CMD` are two commands in one.

**[05:27:38]** `ENTRYPOINT` is the original command, and `CMD` is the arguments for `ENTRYPOINT`.

**[05:27:46]** For example, if I say `ENTRYPOINT /bin/bash -c`...

**[05:28:57]** You can use `CMD` alone. Some commands behave better with `ENTRYPOINT`, depending on the command's behavior: the shell command, the Python command, the `apt` command.

**[05:29:10]** Some commands you will find work well in `ENTRYPOINT`, and you can put them in `CMD`. You can also make your container with neither, or with something else entirely.

**[05:29:24]** You can override the command when creating the container.

**[05:29:31]** We did that before: by default it opens this, and I override it while creating the container.

**[05:29:45]** Do you remember when we ran the Python container with `docker container run -it python`?

**[05:30:00]** I opened the normal Python container, whose original behavior is to open Python 3 and the Python interactive shell. Yet I opened it in the shell because at the end of the `RUN` command I wrote the name of the command I wanted the container to run.

**[05:30:16]** What happened here is that I overrode the `ENTRYPOINT` and `CMD` inside the Dockerfile, inside the image metadata.

**[05:30:29]** Let us put two or three points here.

**[05:30:31]** `ENTRYPOINT` and `CMD` are the commands that run at runtime. They run when you create a container from this image.

**[05:30:42]** For example, in a virtual machine, you build the template. In the template's configuration you can say that when someone runs a virtual machine from this template, the startup command opens Google Chrome.

**[05:31:09]** When you open your computer at home, school, or work, there are applications that run by themselves when you log in. There are startup applications and startup services.

**[05:31:40]** It is the same idea exactly. While your computer is off, these things are not running. They run when you open the machine.

**[05:31:58]** The same idea in `ENTRYPOINT` and `CMD`.

**[05:32:02]** `RUN` helps me build the virtual machine itself, or the image itself, inside the layers.

**[05:32:10]** But `ENTRYPOINT` and `CMD` never run and are never executed until you create a container. This is the first time we understand the difference between build time and runtime.

**[05:32:20]** The second point: even if that happens, it is not a problem. I can still override anything related to runtime, such as environment variables, metadata, `ENTRYPOINT`, `CMD`, while building the container.

**[05:32:44]** I am building the container itself here. From the options I set, I can say `--entrypoint`, or `--cmd`, or change everything at the end.

**[05:33:03]** Even the `ENTRYPOINT` and the things written in the image metadata have nothing to do with it. I want to execute this command. All of that is possible.

**[05:33:15]** The third thing: many people use `CMD` to execute more than one command. Do not do that. A container is one application, one container is one application.

**[05:33:34]** The original idea is that it is very small and not complex, not many processes. It can run more than one process; we saw containers running several processes, but it is not recommended at all. You are ruining the container idea and trying to make it a virtual machine.

**[05:34:00]** You can override and do it if you insist on the wrong way.

**[05:34:09]** If I actually want, when the container starts, to execute more than one command, do it with a shell script.

**[05:34:16]** This is the second point about the Dockerfile as an addition.

**[05:34:20]** Use a Linux shell script. The same applies on Windows.

**[05:34:31]** Let us see the last thing here: a few words about `ARG`.

**[05:34:37]** `ARG` also talks about variables.

**[05:34:42]** The `ARG` instruction defines variables, but within the Dockerfile's scope.

**[05:34:52]** It is like an environment variable, but the environment variable ends up in the layers, in the environment itself.

**[05:34:58]** Many times I need it in a very large Dockerfile. It may look a bit complex, but in a large Dockerfile you use variables a lot.

**[05:35:40]** The idea of an environment variable, but inside the Dockerfile, not inside the image.

**[05:35:43]** How do I do that inside the Dockerfile?

**[05:35:46]** Do it exactly the same way as an environment variable.

**[05:35:49]** Say `ARG`, and `ARG` for anything, such as the image name and the image tag, because I will use it a lot.

**[05:35:59]** For example, `ARG SQL_PASSWORD`, and say `SQL_PASSWORD=password`.

**[05:36:21]** I will tell you something about passwords, because it looks scary.

**[05:36:24]** Many times I need to use usernames and passwords. People write them openly like this, and everyone can see the Dockerfile and the password.

**[05:36:40]** It is a funny thing. We will discuss it more later.

**[05:36:45]** The container is not supposed to contain any secrets at all. It is not supposed to contain data.

**[05:36:52]** Your data is in the volumes, in persistent data. Data inside a container is a very fragile thing. The container is supposed to be disposable.

**[05:37:05]** Be aware of that: data inside a container and its password are things you should not be happy about.

**[05:37:12]** Sometimes passwords are important, and we will solve that later.

**[05:37:18]** That is an example of using `ARG`.

**[05:37:21]** Let us go back to the shell script story.

**[05:37:25]** How do we get past more than one problem here?

**[05:37:32]** The first challenge is `RUN`, because it is used to build the image and does not always give you full freedom. There are restrictions, such as no input, or the behavior when I want to redirect standard input or output, or pipe. The behavior may be as you expect, or it may not.

**[05:37:58]** The second problem: I have many commands, a lot of commands, and I want to execute them. Am I going to write ten thousand `RUN` commands in the Dockerfile? Docker is limited in that.

**[05:38:14]** While building the image, it should not be complex.

**[05:38:19]** Another thing: at runtime, I create a container from this image and I need to execute more than one command. I want to start several things.

**[05:38:37]** `CMD` cannot see more than one command. If you write more than one `CMD` or more than one `ENTRYPOINT`, only the last one is in effect.

**[05:38:50]** Docker takes only the last `CMD` and ignores the ones before it.

**[05:38:54]** So how do I execute several commands?

**[05:39:01]** The solution is that the command is a shell script. In that script you write whatever you want, all the commands you want.

**[05:39:09]** Let us see an example. The example I built is a Hadoop image.

**[05:39:19]** First I clone the repository from GitHub.

**[05:39:32]** It is a repository where I put some container examples.

**[05:39:40]** `git clone`, then `cd containers`.

**[05:39:47]** I made two examples for containers.

**[05:39:52]** We go to the first one, `solodist`.

**[05:39:54]** `solodist` is supposed to be the Dockerfile for building Hadoop.

**[05:40:03]** A Hadoop image with distributed storage and so on: all the Hadoop services.

**[05:40:09]** There are several ways to stop the services, but each one inside the virtual machine.

**[05:40:17]** You can go back to the sessions on containers to get more details.

**[05:40:22]** This is `solodist`. Let us open it.

**[05:40:30]** `containers/solodist`. You will find a Dockerfile here.

**[05:40:35]** Let us look at this Dockerfile one by one. It is bigger than the files we opened, but it is not complex, because it is the same instructions, just repeated.

**[05:40:43]** The original idea is to know how you build this Hadoop machine, how you do it in steps. The steps are in the video.

**[05:40:55]** In general: install Java on the machine, the JDK that Hadoop needs. Be aware of the Java version compatible with Hadoop.

**[05:41:07]** Then download Hadoop, install Hadoop. Edit the Hadoop configuration files. At the very end, after the services are configured, there is a shell script inside Hadoop that starts them.

**[05:41:31]** [unclear] I do not want to say that the whole thing runs in a Docker way, but consider it a component that runs the same way.

**[05:41:44]** The first thing: I want to start from Ubuntu.

**[05:41:51]** Ubuntu latest. Be careful: there was a component, I think it was 21.2 or something.

**[05:42:00]** The correct thing is to always use the latest image you worked with and know it works with you. Do not use something with no guarantees.

**[05:42:11]** I think it was 21.2 or something like that.

**[05:42:18]** After that, set the working directory to `/usr/local`.

**[05:42:24]** Then copy `hadoop_bootstrap.sh`, a shell script, and copy it over here, in this path.

**[05:42:38]** Then copy everything in `src`. I have a directory called `src`, and I copy it to `/usr/local/src`.

**[05:42:54]** The current directory is `/usr/local`.

**[05:43:00]** After that, configure environment variables: the Java and Hadoop environment variables.

**[05:43:06]** After the environment variables, notice that here I append to `PATH`. I add the Java and Hadoop paths.

**[05:43:18]** The next step: `chmod` to make the shell script executable, then execute it. This is the `hadoop_bootstrap.sh` script.

**[05:43:33]** `start-hadoop.sh` is inside the `src` directory I copied.

**[05:44:18]** When you want to execute it when the container opens, when you run the container at runtime, I have many things I want to run. I do not know how to put them in `CMD`, because it takes only one line.

**[05:44:34]** So I put them in `CMD` only, as a script.

**[05:44:40]** Let us look at it one by one. The first thing: execute the bootstrap script.

**[05:44:44]** This `hadoop_bootstrap.sh` does the Hadoop bootstrap.

**[05:44:52]** It does `apt-get update`, `apt-get upgrade`, `apt-get install`, `curl`, and so on.

**[05:45:00]** The packages are required for Hadoop.

**[05:45:05]** After that, `apt-get`, and I went to the software sources and said insecure repositories, and so on. I did that because of the images I was working with.

**[05:45:15]** When I ran `apt-get update`, it told me the package repository is not certified. It gave an error. I had to accept it.

**[05:45:24]** Anything that is not certified, I agree.

**[05:45:33]** Then `curl` and so on.

**[05:45:38]** `curl` downloads the file. I will show you one by one, but be patient.

**[05:45:51]** This is the JDK file for Java. You have to make sure you add all of this when you write it. Do not copy it blindly. Try it by hand, inside the image, not on your machine, then inside a container.

**[05:46:09]** Then extract the Java archive, rename the Java directory, and run some commands so Java can execute from its new location. If Java was already installed, it would be from there.

**[05:46:38]** Then, if the firewall is enabled, disable it.

**[05:47:13]** [unclear: configuring the machine]

**[05:47:30]** Then `apt-get update`, then download Hadoop.

**[05:47:39]** Then extract, rename, and change the Hadoop executables so they can execute.

**[05:47:49]** Then add some variables inside the `sysctl` configuration file to disable IPv6.

**[05:48:01]** All of this is for Hadoop.

**[05:48:04]** Some variables are in the Hadoop shell script itself, in the Hadoop environment.

**[05:48:14]** Then `hadoop namenode -format`.

**[05:48:26]** All of this is configuration. I did not execute any of Hadoop's executables.

**[05:48:34]** All of this was in the Dockerfile, and all of this execution is inside the image, executed by `RUN` inside the image.

**[05:48:52]** If I run the Hadoop components and start the services with `RUN`, it will start inside the image with no problem. But when I create the container, they will not be running, because they terminate when the container terminates.

**[05:49:41]** The script that runs the Hadoop services, I put it in another script called `start-hadoop.sh`.

**[05:49:52]** Let us see `start-hadoop.sh`.

**[05:49:56]** It is small. All it does is start SSH, in case something from the old layers failed, then start `start-all.sh`.

**[05:50:43]** We will finish the build and see another city.

**[05:50:53]** We say build from the current build context, from the directory it is in.

**[05:50:59]** Build with the Dockerfile, and execute the build.

**[05:51:12]** You finish the build in four minutes, but it takes you time to talk about another place, extraction, and so on.

**[05:51:27]** There is only one small problem: depending on the terminal you use, the output may not show everything. The output can be very large because it shows everything.

**[05:51:37]** If the output is really large, you can redirect it to a text file.

**[05:51:44]** The same command I used, redirect the output to a text file, for example `build.txt`.

**[05:51:55]** Then go back and read the file. Everything is working. You will not see anything; everything goes to the file. Only errors appear on the terminal.

**[05:52:06]** Let us see what happened.

**[05:52:08]** I have an image called `ps-hadoop`. If I inspect it, I ran `RUN`.

**[05:52:25]** If I inspect it, the environment variables are there, defined in the Dockerfile.

**[05:52:36]** The idea is that what is in the metadata is available for inspection.

**[05:52:40]** Here you find another thing: the `ENTRYPOINT` is written here, and the `CMD` is here, executing `start-hadoop.sh`.

**[05:52:59]** If I go into Docker and look at the Dockerfile to make sure the things I did are correct or wrong...

**[05:53:08]** You will see the working directory is `/usr/local`, as I said. If I run `ls`, there is the Hadoop directory.

**[05:53:24]** Here is `hadoop_bootstrap.sh`, copied exactly as I said, to `/usr/local`.

**[05:53:34]** Here is the `src` directory, where I said copy everything to `/usr/local/src`.

**[05:53:39]** If I `cd src` and `ls`, here are the configurations. These are configuration files I edited.

**[05:53:53]** I made the edits here and copied the existing Hadoop files over so they take the new configurations.

**[05:54:03]** [unclear: a note about the services and resource manager]

**[05:54:17]** There is a point we tried during the first installation and saw that it was not needed.

**[05:54:29]** I will show you again, not to try something else but to make another point.

**[05:54:34]** While working, I noticed that among the things I did in the bootstrap, I downloaded the JDK and installed Java.

**[05:54:48]** While working, I discovered that it was already in the image. The Debian image, the Linux image, had the latest JDK version I needed.

**[05:55:02]** So I removed the part that installs and extracts Java and configures Java, before installing Hadoop.

**[05:55:14]** It was already in the base image on Docker Hub.

**[05:55:18]** So I did not need to do that part; it was already in the official image. That ensures the important things are in the installation.

**[05:55:26]** This is a design decision: if there is an official image, it saves you a large part of the build. Use the official image.

**[05:55:38]** When should you not use the official image? If I need something specific, or the configuration is not exactly as I want, or there is a security consideration.

**[05:55:51]** For example, my security team needs to review the image before it exists, and my security team requires me to start from scratch so that I do not use Docker Hub and I know what I am running.

**[05:56:12]** I opened Docker Hub and pulled some tags. Among the images was one called... [unclear: OpenJDK].

**[05:57:21]** I pulled this image, opened it, and went inside. I found the Java environment correct, the version correct, and that it works with Hadoop.

**[05:57:52]** The first part I had done, downloading and extracting Java, was not needed.

**[05:58:00]** So I made a second Dockerfile for Hadoop based on this image, and continued from where the first one ended, after Java.

**[05:58:14]** Let us see it. I go back to the GitHub repository and clone it.

**[05:58:20]** I made a second directory called `solodist-db`, for Debian, because the Java runtime inside this image is on Debian, not Ubuntu.

**[05:58:37]** `solodist-db`, the same file exactly.

**[05:58:47]** Let us look at the Dockerfile of this image, or this directory.

**[05:58:52]** Here, instead of starting with Ubuntu, it starts with `openjdk`.

**[05:59:03]** [unclear: the image and tag]

**[05:59:10]** Then `COPY`, the same lines exactly, the same bootstrap exactly. But I do not need to add Java; it is already there.

**[05:59:21]** I do not need to download the JDK. I skip it and continue with the configuration.

**[05:59:37]** Then I build with `docker build -f Dockerfile.db`.

**[05:59:51]** Let me show you the build context.

**[05:59:55]** Build context, for example `build.txt`, and move all the output here.

**[06:00:02]** `docker build --tag`, to tag it.

**[06:00:11]** Notice there is no output, because all the output goes to the file as long as there are no errors.

**[06:00:23]** The build finished. The output is very large, about thirty thousand lines.

**[06:00:34]** The output is huge. But since the output is in the file and gave me nothing after the build, and the standard output went to `build.txt`, it means the image was built correctly.

**[06:00:55]** If I go there, I find another image called `ps-hadoop-db`.

**[06:01:04]** I also find the OpenJDK image I pulled with `FROM openjdk`. It was downloaded as Ubuntu was.

**[06:01:12]** When you build, all the images you requested are pulled.

**[06:01:23]** This is the way I use the build.

**[06:01:28]** [unclear: the instructions you can do in a Dockerfile]

**[06:01:44]** Here I will run `docker run -it`.

**[06:01:53]** `-P`, with the exposed ports, or `-p` with a specific port.

**[06:02:05]** `-P` means publish all exposed ports.

**[06:02:10]** I say `docker container run` on the image called `ps-hadoop`.

**[06:02:26]** [unclear: the container starts]

**[06:03:00]** [unclear: checking the container]

**[06:03:08]** In the metadata, in `docker inspect`, you find the metadata.

**[06:03:16]** This is the image metadata.

**[06:03:21]** In the metadata you find the `CMD`.

**[06:03:27]** [unclear: reading the JSON]

**[06:04:45]** When you run `docker build`, if you do not find the image, or you built it incorrectly...

**[06:04:51]** The step that should happen: I used the image for personal purposes.

**[06:04:58]** There is nothing else to do; use it as you like.

**[06:05:04]** But normally you start to share these images with others, or even for yourself, if you work in a team and need to build the image again.

**[06:05:14]** You have the Dockerfile. The Dockerfile is the thing you build the image with, along with the files in the build context.

**[06:05:20]** Put the shell scripts and the rest of the build context in GitHub, as we are doing.

**[06:05:24]** It becomes easy. You have many images, and the build takes a long time.

**[06:05:30]** [unclear: closing remarks]

---

End of session: 06:05:38.
