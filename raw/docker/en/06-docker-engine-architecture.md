# English Transcript - Docker Engine Architecture

Session: 01:43:21 to 01:51:17
Source: machine transcription of Egyptian colloquial Arabic, translated to English.
Note: `[unclear]` marks places where the transcription itself was unintelligible. A long passage around 01:45:30 to 01:47:00 was badly garbled; the structure below is what remains legible.

---

**[01:43:27]** Let us go back to the architecture, and this time with a bit more detail.

**[01:43:33]** First, the Docker engine itself.

**[01:43:39]** We saw it has a client side and a server side.

**[01:43:42]** The Docker engine is what creates containers, manages containers, and deals with images, the same way a hypervisor manages VMs in the VMware world.

**[01:43:52]** It is made of three main things: runc, containerd, and the daemon. Let us take them one by one.

**[01:44:00]** What is the daemon? The Docker daemon, or `dockerd` on Linux, is the server side of Docker.

**[01:44:08]** Its job is to let the container talk to the kernel. We said the container needs only a kernel from the OS and builds on top of it. The daemon is what connects the container to the kernel and gives it access.

**[01:44:27]** The daemon is also what receives the commands. When we run `docker image pull`, or `docker container run`, or `docker container create`, every command you type in the Docker client goes to the daemon.

**[01:44:46]** The daemon reads the command and decides what it is about: an image, a network, a container. Then it dispatches it.

**[01:45:00]** If the command is about containers, the daemon passes it to **containerd**. containerd is the component responsible for anything related to containers.

**[01:45:13]** If you create a container from scratch, or run one from scratch, what happens is that containerd executes **runc**.

**[01:45:21]** runc is the container runtime. Every container that is created has one — [unclear: the passage that follows, about 01:45:28 to 01:47:00, is garbled; it describes the diagram of the engine components].

**[01:45:50]** containerd, the daemon, the image store.

**[01:46:02]** When containerd creates the container, runc sees the image the container should be built on, creates the container, and another container gets another runc, and so on.

**[01:46:12]** So containerd is a single component on the Docker host, and the Docker engine itself is installed on the machine.

**[01:46:52]** [unclear: description of the engine diagram]

**[01:47:20]** The point is the dependency of the container on runc, on containerd, and on the Docker daemon itself. If you restart the whole Docker engine, the container does not stop — [unclear: the rest of this passage].

**[01:47:42]** That is the engine itself.

**[01:47:47]** To see the engine you have several ways: see the processes, see the containers, see Docker.

**[01:47:55]** Let us take an example on the machine.

**[01:48:01]** I will type `ps -ef` and filter for anything with the word Docker in it.

**[01:48:10]** [unclear: reading the process list aloud]

**[01:48:50]** A simple example: suppose you run `docker container run` with Python, or Mongo, or anything.

**[01:49:00]** What happens is that the command goes to the Docker API, which is in the Docker daemon.

**[01:49:07]** The daemon sees what has to be done. You asked to create a container, and the container needs to run.

**[01:49:13]** It will check whether the image exists locally or not.

**[01:49:18]** If the image exists locally, it starts by creating the container from that local image.

**[01:49:24]** If the image is not local, the Docker daemon downloads it first — from Docker Hub, for example — and then creates the container.

**[01:49:33]** Then containerd passes the request to runc, and runc starts the container with the layers it needs.

**[01:49:43]** So in general, when we say we create a container and run it, and then store... [unclear: short passage about the container's storage].

**[01:50:00]** The API, Docker, and the container all live on this machine.

**[01:50:59]** I will put this flow in the notes; it does not matter much for us here.

**[01:51:05]** It matters a lot more for people whose whole life is containers in production, but we want it for other reasons too.

**[01:51:11]** So that is the Docker engine in general.

**[01:51:16]** Now let us talk in more detail about images.
