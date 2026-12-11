# English Transcript - Docker Stack

Session: 08:04:17 to 08:27:15
Source: machine transcription of Egyptian colloquial Arabic, translated to English.
Note: `[unclear]` marks places where the transcription itself was unintelligible. Commands, host names, ports, and outputs spoken aloud were reconstructed from context and from Docker's documentation where the audio was ambiguous.

---

**[08:04:24]** We saw that Kubernetes has more concepts because it has a cluster: scheduling, desired state, services, and so on. Docker also has desired state for services, replicas, and update methods.

**[08:04:36]** Most of the Docker commands I used are long, especially the ones for desired state, replicas, and updates.

**[08:04:46]** Instead of writing all of that by hand, we can make deployment easier with a YAML file.

**[08:04:54]** It is very similar to what we did before, but it is called Docker Stack.

**[08:05:02]** Docker Stack is a file plus a utility inside Docker that automates the deployment of services according to the desired state we discussed.

**[08:05:14]** I will use the easiest example I can find so the explanation stays simple.

**[08:05:21]** There is a famous repository called Docker Samples. It belongs to Docker, and it has samples for Docker deployment.

**[08:05:34]** The repository is `dockersamples` on GitHub. Let us clone it and look at the Docker Stack sample, how it is written, and how it deploys.

**[08:05:46]** First I clone the repository. It is at `github.com/dockersamples`.

**[08:05:57]** The repository is a website that sells something. The application is called Atsea, and the sample is `atsea-sample-shop-app`.

**[08:06:12]** Let us clone it and go inside the folder.

**[08:06:20]** Inside there are several things. I will inspect them one by one; we do not need all of them.

**[08:06:25]** The application is a web application. It is built with Java and Spring Boot.

**[08:06:33]** It has a reverse proxy, and it has a diagram showing how the parts are supposed to connect.

**[08:06:41]** In the end we want to reach this shape.

**[08:06:44]** I have five services.

**[08:06:46]** I have a reverse proxy.

**[08:06:48]** I have a database.

**[08:06:49]** I have an app server.

**[08:06:50]** I have a visualizer.

**[08:06:51]** The visualizer is the one we saw in the Docker Swarm chapter, the one that shows the containers.

**[08:06:57]** It is not really part of the application. It is there to show the services.

**[08:07:01]** And I have a payment gateway.

**[08:07:04]** These are the services.

**[08:07:06]** Here you will find the networks we want.

**[08:07:10]** We will pass over all of them.

**[08:07:12]** The file looks more complex only because it has more services, nothing more.

**[08:07:15]** There are three networks.

**[08:07:18]** `front-tier`.

**[08:07:20]** `back-tier`.

**[08:07:24]** And `payment`.

**[08:07:31]** The file is declarative, as I said. It is similar to Docker Compose.

**[08:07:47]** Let me go to the file and show you what I mean.

**[08:07:51]** I said it is similar to Docker Compose.

**[08:07:54]** I will clone the repository so we have the file locally.

**[08:08:02]** Here is the Docker Stack file.

**[08:08:07]** The sample stack uses the same YAML syntax as Docker Compose.

**[08:08:13]** It is the same YAML syntax.

**[08:08:16]** There are four top-level keys: `version`, `networks`, `secrets`, and `services`.

**[08:08:24]** If you remember Docker Compose, we talked about secrets.

**[08:08:30]** At that time you had to write the username and password in the file, and you might even write the password in clear text.

**[08:08:37]** To avoid that, and to keep the password hidden, Docker Stack has a way to keep it out of the file.

**[08:08:46]** The password is shared only with the nodes that need it. That is why we create another Docker object called a Docker secret.

**[08:08:55]** A Docker secret can be anything you do not want to be known. It can be a certificate, a password, or a key.

**[08:09:07]** Any of these sensitive things can be a secret, so that it is shared with the Docker nodes and added to the swarm.

**[08:09:17]** Docker Stack works on a swarm. You can also deploy it on a single host, but that host still has to be a swarm of one node, the same way you use Docker Compose on one host.

**[08:09:20]** The interesting part is that a single-node swarm is enough for the command to work.

**[08:09:30]** If you use Docker Compose, you deploy on a single host. If you use Docker Stack, it should be on a swarm.

**[08:09:44]** But it can also run on a single node, because there is a difference.

**[08:09:49]** Some desired-state options work on a swarm and on a cluster, and cannot work on a single host.

**[08:09:56]** We will go through some of them as we go.

**[08:10:00]** Let us look at the secrets one by one. There are four secrets declared.

**[08:10:35]** The word `external: true` means the object must already exist in Docker.

**[08:10:41]** It must be created before you deploy the Docker Compose file or the Docker Stack.

**[08:10:47]** Before you deploy the services, you have to create the object.

**[08:10:53]** For example, a secret called `postgres_password`, and a secret called `staging_token`. They must exist first.

**[08:11:01]** What happens if it does not exist?

**[08:11:03]** If it does not exist, and you did not write `external: true`, Docker will create it for you.

**[08:11:07]** But if it is already there, Docker will not create it again.

**[08:11:13]** That is what `external: true` means.

**[08:11:19]** Let us look at the networks.

**[08:11:22]** We said there are three networks.

**[08:11:24]** There is the front network.

**[08:11:26]** The back network.

**[08:11:28]** And the payment network.

**[08:11:30]** The payment network has an overlay driver.

**[08:12:02]** You can also see the encryption option in the file, so the traffic on that network is encrypted.

**[08:12:13]** As we saw with Docker, we will see more in the services.

**[08:12:16]** The first service is the reverse proxy.

**[08:12:20]** The first service is the reverse proxy.

**[08:12:24]** It is similar to Docker Compose.

**[08:12:27]** The syntax is the same as Docker Compose.

**[08:12:46]** The secrets are not supposed to be inside the image.

**[08:12:53]** They must be mounted.

**[08:12:56]** They are not known inside the image as secrets.

**[08:13:03]** They are available at `/run/secrets` on Linux.

**[08:13:06]** The container gets them from Docker Swarm. It does not look for them inside the image.

**[08:13:12]** That is what a secret means.

**[08:13:14]** It is shared only with the node that needs it.

**[08:13:16]** The container gets it from Docker Swarm.

**[08:13:19]** So the `source` is the secret in Swarm, and the `target` is the file inside the container.

**[08:13:26]** The reverse proxy has a source and a target for the certificate and the key.

**[08:13:39]** The target can be the same name, or it can be different.

**[08:13:45]** The target is the file name inside the container.

**[08:13:49]** The secret is mounted as a file. Here it is a file inside the container.

**[08:13:56]** The next image is the app server.

**[08:14:00]** This is its image, and it is connected to the networks according to the diagram we saw.

**[08:14:09]** These are the networks it is supposed to be connected to.

**[08:14:11]** In this file is the desired state we talked about.

**[08:14:15]** First, there is a desired state for the networks. The network must exist; if it does not exist, the service is not configured and not running.

**[08:14:25]** In Docker Swarm, the service is not running even if a container is running, as we saw before.

**[08:14:30]** In the deployment I want two replicas.

**[08:14:33]** In the update config, when I do a rolling update like we did before, the file tells it to roll back to the old image version if the update fails.

**[08:14:48]** In the placement, I want the two replicas of the app server to be on a worker, not on a manager.

**[08:14:56]** These are some of the options you can set.

**[08:15:00]** All of these configurations in the file are options that already exist in the commands you use to deploy a service.

**[08:15:07]** All we did is write the command once per service, and put all of them in one file.

**[08:15:15]** Docker Compose translates the file into commands for you.

**[08:15:20]** Docker Stack does the same, but with the desired state.

**[08:15:30]** [unclear: he lists the services again]

**[08:15:40]** The password secret is sent to the database.

**[08:15:50]** The application server is connected to the password secret.

**[08:15:57]** The password is stored as a secret.

**[08:16:00]** The visualizer is not important for the application. It shows the Docker Swarm containers.

**[08:16:14]** The last one is the payment gateway, and this is its image.

**[08:16:22]** It needs a secret called `staging_token`, and inside the container it is called `payment_token`.

**[08:16:28]** In the deployment I need the failure action to roll back.

**[08:16:34]** And in the placement I need it to be placed on a worker.

**[08:16:39]** And the node it runs on must have a label.

**[08:16:42]** The label can be anything. You might have 30, 40, or 50 nodes, and you can distinguish them with labels.

**[08:16:49]** The label is just a label. It can be any key and value.

**[08:16:55]** Here it means the node is running PCI DSS security standards.

**[08:17:00]** You cannot put a label on a node from the file. You have to add the label to the node itself.

**[08:17:05]** You use `docker node update` to add the label. But that is beyond what we need here; the idea is the important part.

**[08:17:13]** You might have nodes for a specific region, or nodes with a specific label, and you do not want a container that needs that label to run on another node.

**[08:17:20]** This is similar to what happens in infrastructure clusters.

**[08:17:58]** To do this you need `docker node update` and `--label-add`. But that is a detail; the point is the idea.

**[08:18:09]** Before we deploy, we must make sure the secrets exist, because the file says `external: true`.

**[08:18:19]** So the secrets must be created first. The GitHub repository has the commands.

**[08:18:26]** The first thing is to generate the key.

**[08:18:30]** First, generate the certificate.

**[08:18:35]** The command is `openssl req`.

**[08:18:43]** You generate the certificate and the key.

**[08:18:47]** You answer the questions it asks.

**[08:18:52]** It generates the certificate.

**[08:18:55]** In the end you have two files: the certificate file and the key file.

**[08:19:03]** After generating the certificate and key, create a Docker secret for the certificate and a Docker secret for the key.

**[08:19:08]** The certificate is one secret, and the key is another.

**[08:19:19]** I create two secrets from the key file, and one from the certificate.

**[08:19:23]** I will use the certificate once.

**[08:19:29]** I run `docker secret create`.

**[08:19:31]** The first secret is the reverse proxy certificate.

**[08:19:36]** I create it from the certificate file.

**[08:19:43]** The second secret is the reverse proxy key.

**[08:19:48]** I create it from the key file.

**[08:19:52]** Each one is a separate object inside Docker.

**[08:19:58]** I need four secrets.

**[08:20:02]** The Postgres password I create from the domain key.

**[08:20:08]** The last one I create from a text value.

**[08:20:13]** The text file is the staging token, and I create the secret called `staging_token`.

**[08:20:23]** `docker secret ls` shows four secrets.

**[08:20:29]** One is made from the certificate.

**[08:20:33]** Two are made from key files.

**[08:20:35]** And the last one is made from the text called staging.

**[08:20:38]** After that, the file is ready to deploy the stack.

**[08:20:44]** The deploy command is `docker stack deploy`.

**[08:20:51]** Then `-c` for the compose file.

**[08:20:55]** And the stack name.

**[08:21:02]** [unclear: he runs the command]

**[08:21:08]** Stack understands the file. It can create the networks with it.

**[08:21:14]** It creates the networks.

**[08:21:21]** It gives you the desired state. The difference is that you do not write `docker service create` or `docker service update` commands; the file gives the desired state.

**[08:21:37]** After it finishes, run `docker service ls` and you will find the services.

**[08:21:52]** There are five services, as we agreed: the app server, the database, the payment gateway, the reverse proxy, and the visualizer.

**[08:21:58]** The networks are created. I do not see any containers here, because this is the service list.

**[08:22:10]** These are the replicas. The app server has two replicas, and the others have one.

**[08:22:15]** Let us try it and see if it works.

**[08:22:20]** How does it work?

**[08:22:25]** It works on localhost.

**[08:22:28]** Go to localhost.

**[08:22:32]** [unclear: he opens the browser]

**[08:22:37]** It is just a sample. The certificate is self-signed, so the browser may warn.

**[08:22:44]** The service itself is running.

**[08:22:49]** [unclear: he navigates the site]

**[08:22:57]** The payment gateway took some time to start. It is not a problem with the service; it may be a problem with the nodes or the network.

**[08:23:05]** The website is a demo, not a real shop. It has a simple design.

**[08:23:11]** [unclear: he describes the page]

**[08:23:19]** It is a sample application.

**[08:23:29]** The visualizer is the one we saw before. It is on port 8001.

**[08:23:39]** It shows the five nodes.

**[08:23:44]** There are five nodes, and the tasks are distributed.

**[08:23:51]** The app server has two tasks, and the other services have one each.

**[08:24:04]** This is the visualizer, and this is the reverse proxy.

**[08:24:10]** They are all running, and the containers are distributed across the nodes.

**[08:24:15]** All of this is to show you that when Docker Swarm deploys, it can deploy by service and desired state.

**[08:24:23]** It deploys across the Docker hosts, not just one host.

**[08:24:27]** You can deploy with the service concept and the desired-state concept.

**[08:24:31]** The desired state in the service is how Docker Swarm helps you with orchestration.

**[08:24:38]** The last note about Docker Swarm is that it is free, and it has many drawbacks.

**[08:24:47]** One of the drawbacks is volumes. Volumes are local to each node; they are not shared.

**[08:24:56]** Another problem is the image cache. It is also per node.

**[08:25:01]** If you have a container on a node and the node fails, and you want to move the container to another node, it has to pull the image first.

**[08:25:11]** Because there is no shared image cache between the nodes.

**[08:25:15]** This can be a problem if you have many images and many containers built on them.

**[08:25:20]** Things like this make us say that Docker's orchestration and service management in the community edition is not something to rely on in production.

**[08:25:38]** I am not saying it is bad. I am saying it is not a production platform.

**[08:25:48]** The next thing I want to reach is Kubernetes.

**[08:25:53]** [unclear: he repeats the transition]

**[08:26:05]** [unclear]

**[08:26:11]** That was the idea of Docker Swarm.

**[08:26:14]** As a change, let us move to the next point.

**[08:26:18]** The next point is the graphical interface.

**[08:26:22]** A graphical interface for Docker Swarm, Docker, and the Docker host.

**[08:26:32]** Let us see another solution.

**[08:26:37]** It shows me, in a general way, the nodes I have, the containers, and their appearance.

**[08:26:51]** It also lets me control them.

**[08:26:56]** It is an application or service called Portainer.

**[08:27:00]** Let us install Portainer and see.

**[08:27:04]** [unclear: he starts the installation]

**[08:27:11]** Take a look at this and tell me what you think.

**[08:27:16]** If you search for Portainer, you will find its URL.
