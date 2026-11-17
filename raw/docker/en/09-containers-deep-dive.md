# English Transcript - Containers Deep Dive

Session: 02:48:28 to 03:03:40
Source: machine transcription of Egyptian colloquial Arabic, translated to English.
Note: `[unclear]` marks places where the transcription itself was unintelligible. Commands spoken aloud were reconstructed from context, not read back verbatim.

---

**[02:48:31]** Now more about containers.

**[02:48:35]** The container is the runtime of the image. The image is the VM template — a closed template — and the container is to the image what a running VM is to a template.

**[02:48:49]** Instead of running a whole VM with its operating system, we run a container.

**[02:48:56]** We pull the image first, then create the container from it. We have seen more than one way to do this.

**[02:49:06]** The original way is to create the container, then start it. The much faster way is `docker run`.

**[02:49:16]** `docker run` does everything: pulls the image if it is not present, creates the container, and starts it.

**[02:49:23]** The flag we used a lot is `-it`. It puts you in the container's interactive mode, depending on the application you run.

**[02:49:35]** By default the command looks like this: `docker container run` with your flags, then the image name — repository and tag, official or not — then the application.

**[02:49:51]** That application becomes the container's main application, the one running as PID 1, and the container lives on the basis of it.

**[02:50:02]** If it stops, the container stops. This is very, very important.

**[02:50:08]** That application might be a shell, a bash terminal, `python3` as we saw, or `nginx`.

**[02:50:17]** It depends on which applications the container has, or on what you want to run inside it.

**[02:51:00]** So: operating system, then the image, then the container. We saw the VM template idea.

**[02:51:12]** We ran a container — say Ubuntu — entered its terminal, and with `-it` we were inside the terminal of the Ubuntu image.

**[02:51:23]** Sometimes I write `sh` or `bash` after the image name, and sometimes I do not.

**[02:51:31]** Why do I write it, and why do I not write it? We will see this in the next section, on containerization. It is very important to know which application runs in the container, whether you wrote it or it is already written somewhere else.

**[02:52:24]** [unclear: running the container and checking the state]

**[02:52:35]** There is no running container, so I run one. `docker container ls` shows nothing running — and the container name is strange, so I use the first twelve characters of the ID.

**[02:52:47]** That puts me in the container's terminal.

**[02:53:53]** [unclear: a passage about signals around 02:53:53]

**[02:54:34]** I will do some signals for the process. As soon as this process terminates, the whole container terminates.

**[02:54:43]** It waits ten seconds. If the container does not stop, it kills it and closes.

**[02:54:48]** If the process has many children, they all go with it. It sends another signal called SIGKILL.

**[02:54:55]** SIGKILL is the violent one, so to speak, and it kills the container.

**[02:55:06]** From the graphical interface, if I want, I can just say stop. It takes its ten seconds, and if the container exceeds ten seconds it sends SIGKILL.

**[02:55:20]** So the container is stopped. Then I can click start, and it starts again.

**[02:55:57]** If the process terminates and you did not stop it, the container can restart itself.

**[02:56:06]** You configure that with the restart policy on the `run` command itself.

**[02:56:13]** `docker container run --restart` with the policy: `always`, or `unless-stopped`, or `on-failure`.

**[02:56:52]** [unclear: about a minute discussing host mapping, described as "not the best way", with the alternative not completed]

**[02:57:25]** If I came here and wanted a container for testing, I would run it: pull the nginx image, create a container called `web-server`, and expose port 80.

**[02:57:41]** In the lab we used `curl`, because I did not have access to the graphical interface. Here I have access to the Docker host's graphical interface.

**[02:57:57]** So I go to the browser, `http://localhost`, port 80 — the default port — and this interface is the nginx welcome page.

**[02:58:12]** This page comes from inside the container, because I made the port mapping. I come from the host to port 80.

**[02:58:53]** [unclear: short passage about the container and how it was configured]

**[02:59:06]** For example, if we add `-e` — environment variables — with `ACCEPT_EULA` and the password, and `-p` for the port.

**[02:59:21]** This is port 1433, the SQL Server port. It runs in a detached mode, and the image has to come from MCR — the Microsoft Container Registry — `mcr.microsoft.com`, then `mssql`.

**[02:59:36]** That is the repository name. Then `/server`, and the version `2019-latest`.

**[02:59:44]** If I go back to the command line and do the mapping on the host...

**[03:00:00]** It takes these environment variables, which give it the username and password.

**[03:00:07]** And it exposes port 1433, so I can use the SQL Server inside the container from outside, from the host itself or anywhere else.

**[03:00:18]** The password was what it was.

**[03:00:24]** If I go there and say "add SQL connection" — this is the SQL Server extension, so install it to work with SQL Server — I say: server `localhost`, database `master`, SQL login, and the password.

**[03:00:55]** [unclear: reading the connection dialog]

**[03:01:33]** It should connect to SQL Server. Here it is.

**[03:01:37]** The database here is `master`. I can also create a new database, for example `testdb`.

**[03:01:54]** And it creates it.

**[03:03:30]** Or `-f` to force removal of the image, even if there is a container using it.

**[03:03:36]** That is what there is about containers.

**[03:03:40]** Now networking and storage in containers, but first a small thing with them: the original idea of containers is an isolated application — no container talks to another container, and none talks to the host.
