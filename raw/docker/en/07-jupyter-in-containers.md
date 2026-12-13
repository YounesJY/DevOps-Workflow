# English Transcript - Jupyter in Containers

Session: 10:05:52 to 10:18:41
Source: machine transcription of Egyptian colloquial Arabic, translated to English.
Note: `[unclear]` marks places where the transcription itself was unintelligible. The automatic transcript is noticeably garbled from about 10:11 to 10:15, so those lines are marked rather than smoothed into confident claims. Commands and image names were reconstructed from the visible demo and checked against the Jupyter Docker Stacks documentation. The course map places this session at 10:05:52; the first spoken line is at 10:05:53.

---

**[10:05:53]** We downloaded the thing.

**[10:05:55]** We work with images, remove the container, and create a new container.

**[10:05:59]** The matter is very simple.

**[10:06:01]** Of course, we are talking about installation. We talked about installing, for example, Jupyter Notebook.

**[10:06:05]** We talk about installation and understand how it works and how to install components.

**[10:06:10]** How it works, and we understand the architecture and the installation and so on.

**[10:06:13]** After that we work cleaner, better, and faster.

**[10:06:17]** Because we work on this container-first.

**[10:06:20]** For example, from now on we will work with Jupyter Notebook for everything that comes later.

**[10:06:25]** Jupyter itself, on its official website, you will find that it already has official images.

**[10:06:32]** For everything, there is no need to install anything; you can use Jupyter Notebook for it.

**[10:06:39]** You will find images for R, images for Python, images for Spark, images for PySpark, images for scikit-learn, images for data science, TensorFlow, everything. All the images exist.

**[10:06:53]** And if you need to modify anything,

**[10:06:55]** you can modify it.

**[10:06:56]** For example, if you go here in Docker,

**[10:06:59]** in the Jupyter Docker Stacks,

**[10:07:01]** on the official website, if you go to "Select Image" for example,

**[10:07:03]** you will see the available images.

**[10:07:05]** For example, the image that is

**[10:07:06]** base-notebook,

**[10:07:07]** base-notebook.

**[10:07:08]** minimal-notebook has a few packages, not many.

**[10:07:11]** For example, R-notebook,

**[10:07:12]** SciPy-notebook,

**[10:07:13]** TensorFlow,

**[10:07:14]** data science, and so on.

**[10:07:45]** Besides that, even if you go to Docker Hub and to Jupyter's page, you will see the repositories; each image has its own repository. For example, the notebook, SciPy, the R notebook, and so on. You can also see how to download the image.

**[10:08:07]** This also makes Docker Compose with all the images you might need.

**[10:08:11]** Notice here there are millions and millions of people who downloaded these images.

**[10:08:15]** No one is going to install conda, and I do not know what, from scratch.

**[10:08:20]** No one does that anymore.

**[10:08:22]** In all the things you will work with,

**[10:08:26]** you will find that people work with images; the images exist.

**[10:09:30]** If you come here, you will work with a few services, including, for example, the minimal one.

**[10:09:35]** The minimal one, for example: I know Matplotlib is not installed in it, nor NumPy.

**[10:09:41]** For example, I run this image, and I publish the port, port 8888.

**[10:09:47]** 8888. You can run more than one Jupyter Notebook image at the same time.

**[10:09:51]** They all work on 8888, so you have to either run each one

**[10:09:55]** separately, or give each one a port mapping to a different host port.

**[10:10:03]** For example, I will map a mount for the notebooks folder.

**[10:10:08]** The folder that contains my notebook, the folder named `work`, for example.

**[10:10:15]** `/home/jovyan`.

**[10:10:16]** `jovyan` is the user that exists in all the Jupyter images.

**[10:10:19]** They have a user in the images, jovyan.

**[10:10:22]** Then in the home directory, `/home/jovyan/work`,

**[10:10:26]** [unclear] there is a Docker Compose or an image.

**[10:10:32]** And there is an execute.

**[10:10:36]** After the container exists,

**[10:10:39]** I can open the local

**[10:10:42]** and JupyterLab comes up.

**[10:10:45]** This JupyterLab is the same one.

**[10:10:48]** It opens the local

**[10:10:51]** it opens the home.

**[10:10:53]** It opens the home.

**[10:10:56]** Or inside `work` here, or inside your work folder, so you find the notebooks you work with.

**[10:11:03]** Like, I have this notebook, for example.

**[10:11:07]** If I came, for example, and ran this minimal image with [unclear].

**[10:11:12]** If you try, for example, `import matplotlib` and run it, it will tell you the matplotlib module is not installed.

**[10:11:51]** [unclear]

**[10:12:03]** [unclear] through the installation [unclear].

**[10:12:10]** [unclear] you have to separate it in the if or block [unclear].

**[10:12:16]** I went here [unclear] execute the slides.

**[10:12:22]** It is like we finished the installation and the version together.

**[10:12:24]** They also explained the installation and this version.

**[10:12:28]** Here in the slides that draw the scenario,

**[10:12:32]** the summary and the scenario diagram.

**[10:12:35]** But make sure that any notebook you create inside the container,

**[10:12:40]** you do this on the volume mount.

**[10:12:43]** Otherwise, for example, if the container [unclear], because it will go with the container.

**[10:12:47]** So you must pay attention to this.

**[10:12:49]** And also pay attention that it does autosave.

**[10:12:53]** So even the autosave saves the notebook.

**[10:12:58]** [unclear] in this notebook [unclear] and I came back again.

**[10:13:01]** A little, and I opened it and found the autosave itself had saved it.

**[10:13:06]** So you have another way: go to Kernel.

**[10:13:11]** [unclear] we used to see the idea as very scary.

**[10:13:21]** Because the idea [unclear] the other interpreter.

**[10:13:27]** [unclear]

**[10:13:31]** So I always stood [unclear].

**[10:13:34]** And we saw your example.

**[10:13:36]** We saw the idea [unclear].

**[10:13:37]** We will kill the container.

**[10:13:39]** Install, I mean the container.

**[10:13:41]** You can work on another image.

**[10:13:43]** Let it be, for example, [unclear].

**[10:13:45]** It was [unclear] SciPy.

**[10:13:47]** SciPy, this image.

**[10:13:49]** Matplotlib is installed in it.

**[10:13:51]** NumPy is installed in it.

**[10:13:53]** So we do not need to do

**[10:13:55]** the installation we saw at the beginning.

**[10:13:57]** So we run the same command.

**[10:13:59]** But instead of saying `up`,

**[10:14:03]** [unclear] we say `up scipy`.

**[10:14:05]** It will do the same.

**[10:14:07]** And also [unclear], you do not need to [unclear].

**[10:14:10]** [unclear] terminal [unclear] because [unclear].

**[10:14:14]** I can, even if I closed the container, [unclear] I did Ctrl-C.

**[10:14:17]** And I did it again, because when I say `up -d`, for example,

**[10:14:22]** it runs in the background like we saw in detached mode.

**[10:14:25]** It will run silently like this and close.

**[10:14:28]** You might ask me and say, okay,

**[10:14:29]** of course we convert to the machine [unclear].

**[10:14:33]** [unclear]

**[10:14:36]** [unclear]

**[10:14:37]** [unclear]

**[10:14:38]** Docker Compose.

**[10:14:40]** [unclear]

**[10:14:41]** [unclear]

**[10:14:43]** [unclear]

**[10:14:44]** [unclear]

**[10:14:47]** in it.

**[10:14:49]** it opens us.

**[10:14:50]** the matter.

**[10:14:53]** [unclear]

**[10:14:54]** [unclear]

**[10:14:55]** the interaction.

**[10:14:56]** also.

**[10:14:57]** Because the notebook is the same.

**[10:14:59]** But [unclear].

**[10:15:00]** No need to do the installation because the SciPy image

**[10:15:02]** has Matplotlib installed and has NumPy installed.

**[10:15:07]** And here it executes [unclear] the same scenario again.

**[10:15:12]** So you have these images already.

**[10:15:14]** They exist on Docker Hub and they exist on GitHub.

**[10:15:18]** So you can go into the files.

**[10:15:21]** In another example as well, for example,

**[10:15:23]** if you like, for example, I can come here,

**[10:15:25]** or look at the owners of the SciPy image and install in it, for example, the World Bank data.

**[10:15:35]** This is a package containing World Bank data.

**[10:15:38]** And population, and I do not know [unclear] and these things.

**[10:15:41]** So you start with the base Jupyter image and build on it.

**[10:15:46]** The idea in the end [unclear] all this talk in this video

**[10:15:50]** so we see in the end how we put the snake in the box.

**[10:15:54]** These things are not only important for running containers.

**[10:16:03]** Billions and billions of containers.

**[10:16:05]** This is very important for working in any respectable company, and you must [unclear].

**[10:16:10]** Even if you do not have Docker, you will necessarily find Kubernetes.

**[10:16:17]** Second, you do not need to understand everything about everything.

**[10:16:22]** But the concept, and always remember:

**[10:16:25]** whatever it is, if you cannot know all the technology and all its specifications and these things,

**[10:16:33]** first, know the concept.

**[10:16:35]** Second, know what can be done and why it cannot be done.

**[10:16:39]** Third, know, if you need information, where to get it and how.

**[10:16:43]** You cannot go into containers not knowing anything; impossible.

**[10:16:47]** Impossible. Besides, it helped your career and your work.

**[10:16:52]** I see that containers push forward very much,

**[10:16:56]** very much in technology development.

**[10:16:58]** That you develop yourself,

**[10:16:59]** that you remember,

**[10:17:00]** that you [unclear].

**[10:17:01]** Imagine the map of components you need to remember.

**[10:17:05]** And work on it, try it yourself [unclear].

**[10:17:08]** For example, data engineering.

**[10:17:10]** I can show you the map.

**[10:17:12]** And at some point the time will open to see the maps.

**[10:17:14]** Data engineering or [unclear].

**[10:17:15]** And as you see, the number of components in it.

**[10:17:18]** Every component [unclear] install [unclear] and troubleshoot [unclear], run what, stop what, ports, configs, and this talk; impossible.

**[10:17:27]** Impossible.

**[10:17:28]** [unclear] a clean workspace.

**[10:17:31]** You have your infrastructure; you want something, run a container; [unclear] turn off the container and finish.

**[10:17:37]** And almost everything.

**[10:17:39]** Everything from these images.

**[10:17:41]** Everything from any source [unclear].

**[10:17:45]** That you be [unclear].

**[10:17:48]** [unclear].

**[10:17:51]** [unclear].

**[10:17:54]** Even like Docker.

**[10:17:56]** We work [unclear].

**[10:17:58]** So necessarily you will find images for it.

**[10:18:01]** If it is not in the images,

**[10:18:02]** you will find how to make it.

**[10:18:03]** If you do not have it,

**[10:18:05]** invest in yourself a little.

**[10:18:07]** While you are doing the installation.

**[10:18:39]** Thank you, and see you in another video.
