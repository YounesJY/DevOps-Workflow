# English Transcript - Docker in VSCode

Session: 02:37:17 to 02:48:28
Source: machine transcription of Egyptian colloquial Arabic, translated to English.
Note: `[unclear]` marks places where the transcription itself was unintelligible. Commands spoken aloud were reconstructed from context, not read back verbatim.

---

**[02:37:17]** The terminal is getting a bit crowded, so the good news is that we can add an interface to work with.

**[02:37:28]** We will do this in Visual Studio Code. Let us use the directory to add the files we will work with.

```bash
mkdir docker-work
cd docker-work
code .
```

**[02:39:28]** Docker was the person who loads the boxes onto the ship — that is where the name comes from.

**[02:39:47]** But I need Docker itself, so that is enough about the name.

**[02:39:56]** Let me just enlarge the interface a little so you can see it clearly.

**[02:40:08]** [unclear: adjusting the editor layout]

**[02:40:43]** Here is the repository — I do not remember the exact name — and its tag, `version01`.

**[02:40:48]** If I hover over it, it gives me some information about it, including the exposed ports.

**[02:40:58]** If I go to the container itself, the same thing: it tells me which image it is built on. It also shows whether it is running or exited, and it shows a green marker when it is running.

**[02:41:17]** So here it shows the container, and it shows the image.

**[02:41:21]** In the same way, if I say `docker image` — let me pull Python `latest` — you will see it pulling the Python layers.

**[02:41:43]** At the end you will see the Python image with the `latest` tag, and here it appears in the interface.

**[02:42:01]** So the interface is the same idea as `docker image ls`.

**[02:42:05]** Here I have two images: mine and Python. I can also inspect from here, the same `docker image inspect` we did before.

**[02:42:55]** [unclear: reading the inspect output, including the bytes and entrypoint]

**[02:43:09]** If I want to know the command that runs — as we saw with `python3` — it shows me the layers and so on.

**[02:43:23]** Right-click here → **Run Interactive**.

**[02:43:31]** Run Interactive means: create a container from this image, in interactive mode, with a terminal for the shell.

**[02:43:38]** So it opens another terminal here in Visual Studio Code, at the bottom, named `python:latest`.

**[02:43:51]** And you will find it opened the container's terminal — it created a container here.

**[02:43:57]** You will see the green marker, and the container name is visible. It creates a container with a strange random name.

**[02:44:45]** [unclear: describing the terminal and the running process]

**[02:45:00]** This is the container, this is its terminal, and it is running.

**[02:45:08]** If you want to exit, or delete, this container — if I delete it here, you will find it left the terminal.

**[02:45:18]** And a moment later you will find the container is gone.

**[02:45:22]** I think it is still running... [unclear].

**[02:46:27]** If I say `docker image ls`, it shows the images. If I say `docker image ls -q`, it gives me the image IDs.

**[02:46:41]** If I put that in a variable and say `docker image rm`, and take all the output of the command, it removes them image by image.

**[02:47:06]** There is news that may sound bad to some people — and it is better you hear it from me than from a stranger.

**[02:47:15]** If you want to be strong in Docker containers and images and so on, you must know the basic Linux commands.

**[02:47:27]** Not the very basic ones only — the things we have been doing.

**[02:47:33]** There are things you need to know: commands related to files, directories, users, groups, and permissions. This matters, and it matters a lot.

**[02:47:47]** And it is required because of Docker, and because of data engineering in general. If you want to be a good data engineer, you should know Linux.

**[02:47:57]** If you want, I can make a video explaining the commands you need to be a data engineer.

**[02:48:06]** Back to images: we saw `pull`, `ls`, `inspect`, `manifest` — which we discussed — and `buildx`, which we have not covered yet, and `rm`.

**[02:48:22]** That is what there is to say about Docker images in detail. Now more about containers.
