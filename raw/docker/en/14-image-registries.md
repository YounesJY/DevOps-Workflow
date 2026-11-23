# English Transcript - Image Registries

Session: 06:05:38 to 06:16:10
Source: machine transcription of Egyptian colloquial Arabic, translated to English.
Note: `[unclear]` marks places where the transcription itself was unintelligible. Commands and image names spoken aloud were reconstructed from context, not read back verbatim.

---

**[06:05:41]** [unclear] you build it with a pull, and you rebuild it from scratch.

**[06:05:46]** In that case we need to start with these images.

**[06:05:52]** So that we can store these images in it.

**[06:05:54]** As we said before, its name is the registry.

**[06:05:56]** A registry is storage for images.

**[06:06:30]** [unclear: the cloud providers and the ports]

**[06:06:36]** You can use many cloud registries.

**[06:06:41]** Amazon ECR, Azure Container Registry, Google Container Registry.

**[06:06:50]** There are many, many image registries. Some are public and some are private.

**[06:06:55]** The most famous of all is Docker Hub.

**[06:06:59]** Docker Hub is an image registry run by Docker Inc. itself.

**[06:07:07]** It handles the official images and things like that.

**[06:07:10]** We will not talk about it much.

**[06:07:12]** It is not like GitHub. GitHub is something else.

**[06:07:14]** Docker Hub is considered just storage for your images.

**[06:07:19]** All the images we have pulled from Docker so far came from Docker Hub.

**[06:07:28]** When you create a Docker ID, you find your repositories there. If you go to the repositories page,

**[06:07:35]** you find the repository looking like this. We said a repository is a group of versions of the same image.

**[06:07:40]** If you go, for example, to the Hadoop repository, here is the list of tags, or the versions that exist for the same Hadoop image.

**[06:07:51]** The same thing with another repository. If you go to the repository of `a76/solodist`, and to the tag that is version 1,

**[06:08:02]** you find details about the image and the tag, and you also find the number of layers that exist and exactly how they were created.

**[06:08:15]** In general, some images have very large layers, and so on.

**[06:08:20]** To start pushing an image to Docker Hub, the account must be created.

**[06:08:31]** The first thing you must do is `docker login`, from the terminal you are pushing from.

**[06:08:39]** The second thing is to create the repository name.

**[06:08:43]** The repository name is not the image name as it is.

**[06:08:47]** The repository name is like this.

**[06:08:50]** Here is an example of when you build a new version of the repository.

**[06:08:58]** Use the command.

**[06:09:00]** That is what we will actually use.

**[06:09:03]** The first thing to create is the name.

**[06:09:06]** If you want to push an image called `ps-hadoop`,

**[06:09:12]** the push will fail,

**[06:09:13]** because it will be an official image called `ps-hadoop`,

**[06:09:17]** and this is not right.

**[06:09:20]** The repository is not called that.

**[06:09:22]** The repository is called `a76/ps-hadoop`.

**[06:09:26]** So we have to fix that before pushing.

**[06:09:30]** The first thing I will do is `docker login`.

**[06:09:32]** It is a fast login.

**[06:09:34]** It asks for the username, and you write it.

**[06:09:38]** [unclear: the account]

**[06:09:40]** These containers are disposable.

**[06:09:42]** There is nothing permanent in them.

**[06:09:44]** So I write my account.

**[06:09:46]** I write the password.

**[06:09:49]** And that is it, login succeeded.

**[06:09:53]** The next step is to make sure the name is right before the push.

**[06:09:57]** To fix the image name,

**[06:10:00]** I must use a command called `docker tag`.

**[06:10:03]** If the name is not right, you have to use a command like tag.

**[06:10:05]** [unclear: the image and the tag]

**[06:10:08]** Tag the image whose name is `ps-hadoop`

**[06:10:10]** [unclear: `ps-hadoop:latest`]

**[06:10:14]** `latest`.

**[06:10:15]** I want to give it another tag.

**[06:10:18]** [unclear: `a76`]

**[06:10:22]** `a76/ps-hadoop`

**[06:10:25]** Any name, it does not matter.

**[06:10:30]** And give it the tag version 1.1.

**[06:10:37]** That changes the image's tag.

**[06:10:41]** Its name becomes [unclear].

**[06:10:45]** `ps-hadoop`

**[06:10:47]** This is a new image with a new tag.

**[06:10:50]** The next step is to push.

**[06:10:53]** I say `docker`

**[06:10:55]** `image`

**[06:10:57]** `push`

**[06:10:59]** and give the image name I want to push.

**[06:11:01]** It is my name,

**[06:11:02]** `a76/ps-hadoop`.

**[06:11:37]** Then we have to wait for the upload.

**[06:11:39]** Wait until it finishes, then come back.

**[06:11:43]** The upload finished, and the push of version 1.1 is done.

**[06:11:47]** If I go back to the repository,

**[06:11:51]** I refresh,

**[06:11:55]** here is a new repository that was created,

**[06:11:59]** because I did not have a repository called `ps-hadoop` before.

**[06:12:04]** So a new repository was created. There is another way to create a repository too.

**[06:12:38]** Suppose I made a change to the image,

**[06:12:44]** and I rebuilt it from scratch, or I retagged it, instead of 1.1

**[06:12:52]** I called it `latest`.

**[06:12:56]** Now there is another tag called `latest`.

**[06:13:03]** If I push the image and call it `latest`,

**[06:13:12]** you will see something very interesting.

**[06:13:14]** It compares the image with the repository on Docker Hub before uploading.

**[06:13:22]** It checks whether the layer already exists on Docker Hub,

**[06:13:28]** in the same repository.

**[06:13:30]** It will not upload it again from scratch.

**[06:13:32]** If the layer is not there, it uploads it.

**[06:13:34]** This is a very nice optimization.

**[06:13:36]** Most of the time,

**[06:13:38]** most of the time when you rebuild,

**[06:14:11]** and we see how it works, and the repositories.

**[06:14:18]** Now this repository, I will open it. It has two tags.

**[06:14:24]** I have a tag that is 1.1, and a tag that is `latest`.

**[06:14:28]** This is also how people handle `latest`.

**[06:14:32]** They change the versions, and one of them they rename,

**[06:14:37]** or give it another name, `latest`.

**[06:14:39]** For Docker Hub, of course, it does not copy the image. The tags point to the same layers.

**[06:14:45]** So if this image is 2GB, for example,

**[06:14:50]** it does not mean there are 4GB of disk space on Docker Hub. There is good optimization and good compression.

**[06:15:00]** I think that is the most important thing. I do not think there is anything more important than this.

**[06:15:07]** So that you can continue the game in this subject, because we can see the important part.

**[06:15:12]** You talk about a new chapter, and we see an application running in Docker or containers.

**[06:15:19]** Until now, you understand that you have an application.

---

End of Docker track: 06:16:10.
