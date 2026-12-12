# English Transcript - Sample Deployment

Session: 09:23:26 to 10:00:22
Source: machine transcription of Egyptian colloquial Arabic, translated to English.
Note: `[unclear]` marks places where the transcription itself was unintelligible. Commands, object names, ports, and outputs spoken aloud were reconstructed from context and from the official Kubernetes tutorial where the audio was ambiguous. The course map marks session 05 at 09:23:26 and the next session at 10:01:21, but the instructor turns to VSCode at 10:00:22; that turn opens the next transcript.

---

**[09:23:26]** This is the tutorial.

**[09:23:29]** You will find it gives you some information.

**[09:23:32]** The graphical interface shows what we want to do and where.

**[09:23:36]** This is the namespace...

**[09:23:39]** and this is the Deployment we said creates.

**[09:23:43]** The first thing you create is a Deployment.

**[09:23:46]** Not a pod or a container.

**[09:23:48]** The Deployment determines what it creates for you.

**[09:23:51]** Then the interactive tutorial starts, like a workshop sandbox.

**[09:23:55]** It lets you type commands live.

**[09:23:59]** Type the commands and go one by one.

**[09:24:01]** This is really nice: read it by hand the first time.

**[09:24:04]** There are also versions and code you can copy.

**[09:24:15]** Docker, if you like.

**[09:24:18]** But honestly I think this is better than the official walkthrough for learning the topic.

**[09:24:22]** Let us go one by one.

**[09:24:25]** I took the same commands and things here and started with them one by one.

**[09:24:35]** You know the commands. If you say `kubectl get nodes`...

**[09:24:43]** `kubectl get` is like `ls`.

**[09:24:46]** Like `docker node ls`.

**[09:24:52]** Like `docker container ls`.

**[09:24:54]** `docker image ls` shows things of the type you chose.

**[09:25:34]** As we can see.

**[09:25:36]** This is what we want to start with, one by one.

**[09:25:39]** Through that organization...

**[09:25:43]** `kubectl cluster-info`.

**[09:25:45]** It shows the cluster IP.

**[09:25:47]** Through it you can do the expose of the application.

**[09:25:51]** Through it and the port, we see the application.

**[09:25:55]** The application we are doing now.

**[09:25:59]** We will do a very simple one now.

**[09:26:01]** It has a Go web service.

**[09:26:03]** There is a difference: one line says hello and shows the pod name.

**[09:26:10]** Let us go one by one.

**[09:26:12]** The first thing is to create the web service and the Deployment.

**[09:26:22]** It is similar to the container create command.

**[09:26:58]** And we mean exactly Docker Hub.

**[09:27:00]** The Docker Hub registry, its name is `docker.io`.

**[09:27:02]** So here I say...

**[09:27:05]** The image exists in the Google registry.

**[09:27:07]** The Google registry, and the image name is...

**[09:27:09]** `google-samples`

**[09:27:11]** `/kubernetes`

**[09:27:13]** `-bootcamp`

**[09:27:15]** And the tag is `v1`.

**[09:27:17]** And we want to see version 2.

**[09:27:19]** When we do an update...

**[09:27:21]** A rolling update...

**[09:27:23]** Like we saw in Docker Swarm.

**[09:27:25]** We try as much as possible...

**[09:27:27]** To do it on Kubernetes and see the extra things.

**[09:27:33]** This is what `kubectl create deployment` does.

**[09:27:36]** After `kubectl create deployment` it may take some time...

**[09:27:40]** Depending on the machine.

**[09:27:46]** Here it tells me the Deployment.

**[09:27:48]** Here it tells me there is a pod, a Service, and a Deployment.

**[09:28:23]** The name is `kubernetes-bootcamp`, and at the end...

**[09:28:28]** Exactly: one Deployment with one pod, and a ReplicaSet.

**[09:28:35]** The ReplicaSet has one, one Deployment.

**[09:28:38]** Okay, this is the first step. Let us see the Deployment.

**[09:28:44]** `kubectl get deployments`.

**[09:28:50]** We are talking about `kubernetes-bootcamp`.

**[09:28:53]** The next step: we want to see...

**[09:28:55]** The configuration...

**[09:28:58]** Which can...

**[09:29:08]** I do not see a configuration.

**[09:29:10]** Because we access the configuration...

**[09:29:14]** So we use a `kubectl` command.

**[09:29:16]** [unclear: he reads the command from the page]

**[09:29:18]** [unclear: the sentence breaks up]

**[09:29:24]** [unclear: mentions Docker inspect]

**[09:29:38]** In `kubectl`...

**[09:29:41]** The path of all components...

**[09:29:43]** In Kubernetes starts like this:

**[09:30:32]** No more, no less.

**[09:30:34]** `default`, then `/pods`.

**[09:30:36]** Then `/pods/<name>`.

**[09:30:38]** Here is the pod name.

**[09:30:40]** Take the pod name...

**[09:30:42]** Copy and paste it at the end.

**[09:30:47]** And press Enter.

**[09:30:49]** It will give me a field.

**[09:30:51]** A field, because the way I access this...

**[09:30:55]** Must be through the `kubectl proxy`.

**[09:30:57]** We will talk about `kubectl proxy`.

**[09:30:59]** It is the network proxy.

**[09:31:02]** Everything related to networking...

**[09:31:06]** The proxy runs on port 8001.

**[09:31:08]** By default.

**[09:31:10]** [unclear]

**[09:31:11]** So I configure...

**[09:31:14]** The first thing is to run the proxy.

**[09:31:16]** How do I run the proxy? Come here.

**[09:31:19]** In another terminal.

**[09:31:20]** I say...

**[09:31:21]** `kubectl proxy`.

**[09:31:23]** And wait until the proxy runs.

**[09:31:27]** Wait until it runs, then execute the command again.

**[09:31:32]** When I execute the command, the server gets the resource request.

**[09:31:39]** If there is a mistake...

**[09:31:44]** The mistake...

**[09:31:47]** [unclear: he corrects the URL by hand]

**[09:31:50]** Write `localhost`.

**[09:31:53]** Port 8001.

**[09:31:54]** IP...

**[09:31:55]** Namespace.

**[09:31:56]** Namespace, I wrote it wrong.

**[09:31:59]** The correct namespace...

**[09:32:01]** `default`.

**[09:32:02]** Pods.

**[09:32:03]** Kubernetes...

**[09:32:05]** There is a mistake.

**[09:32:09]** Set the port...

**[09:32:12]** And after the API, say `/v1`.

**[09:32:18]** `/namespaces`.

**[09:32:22]** This is correct, and the mistake...

**[09:32:25]** Two slashes.

**[09:32:26]** Remove one slash.

**[09:32:29]** And this is...

**[09:32:31]** The configuration of the pod...

**[09:32:34]** Like inspect.

**[09:32:37]** You will find many things.

**[09:32:38]** Everything related to the pod.

**[09:32:41]** Among them...

**[09:32:43]** The pod name...

**[09:32:46]** The generated name, namespace, UID, labels.

**[09:32:52]** App version...

**[09:32:57]** And everything related to the pod, including what I created.

**[09:33:02]** And other things Kubernetes adds.

**[09:33:06]** The second step: see the application's configuration.

**[09:33:11]** [unclear: he moves through the tutorial page]

**[09:33:40]** From the pod, through Docker, if you remember the architecture...

**[09:33:50]** You cannot open the Deployment directly. You must create a resource called a Service, and the Service is what accesses the component inside the Deployment.

**[09:33:58]** Creating the Service can be by...

**[09:34:36]** This is the menu we will work on.

**[09:34:39]** So we can, like I did...

**[09:34:41]** `-it`.

**[09:34:43]** `docker -it`.

**[09:34:44]** If we want `docker exec -it`.

**[09:34:45]** Or `docker run -it`.

**[09:34:47]** And bash.

**[09:34:48]** We can do the same...

**[09:34:50]** In the Deployment.

**[09:34:52]** I can do this...

**[09:34:54]** We finished with the proxy. If we run it, we can...

**[09:34:56]** Reach the pod, as we saw...

**[09:34:58]** Reach the pod.

**[09:34:59]** So I do this.

**[09:35:01]** Now I tell you `kubectl get pods`.

**[09:35:03]** I tell you I have one pod.

**[09:35:08]** Right?

**[09:35:09]** The way I do this...

**[09:35:11]** Is I say `kubectl`...

**[09:35:13]** Like I used to say `docker exec`...

**[09:35:17]** Because I execute a command...

**[09:35:19]** Inside the container.

**[09:35:22]** The same way I will use...

**[09:35:23]** I say `kubectl exec`.

**[09:35:25]** And give it the pod name.

**[09:35:32]** And at the end give it the command.

**[09:36:41]** For example the Go server shows me the things inside.

**[09:36:46]** "Hello Kubernetes bootcamp"...

**[09:36:52]** Okay.

**[09:36:54]** Running on, and then the pod name.

**[09:37:01]** Okay, can we, from inside the pod, see the web service working?

**[09:37:09]** `curl` to localhost, or the pod name, on port 8080.

**[09:37:19]** I think that is right.

**[09:37:28]** It returns "Hello Kubernetes bootcamp", the pod name, and the image version.

**[09:38:06]** We want to access the Deployment.

**[09:38:10]** To do that, let us see what Services we have.

**[09:38:12]** `kubectl get services`.

**[09:38:17]** We should have one Service, the default `kubernetes` Service...

**[09:38:20]** For the Kubernetes cluster itself.

**[09:38:25]** To do the expose, I say...

**[09:38:29]** `kubectl expose`.

**[09:38:31]** `kubectl expose`, like a dashboard...

**[09:38:35]** And map the port.

**[09:38:37]** But the idea here...

**[09:38:38]** When I say `kubectl expose deployment` and give the Deployment name...

**[09:38:45]** And say `--type=NodePort`...

**[09:38:48]** It chooses the port...

**[09:38:55]** The Deployment's port...

**[09:38:57]** The port it runs on, which is 8080.

**[09:39:01]** So curl from inside...

**[09:39:07]** The pod itself listens on port 8080.

**[09:39:09]** But of course the port we listen on is different.

**[09:39:11]** So there must be another port.

**[09:39:13]** Look at this port.

**[09:39:15]** You did not specify it.

**[09:39:17]** We will see how, if we did not specify...

**[09:39:19]** It leaves it...

**[09:39:21]** One port...

**[09:39:23]** Another...

**[09:39:25]** For the Deployment.

**[09:39:27]** When I do that...

**[09:39:29]** A new Service is created.

**[09:39:31]** A new Service based on the expose.

**[09:39:34]** Its name is `kubernetes-bootcamp`.

**[09:39:37]** The same name as the Deployment.

**[09:39:39]** And it is NodePort.

**[09:39:40]** And the port it listens on from the Minikube cluster itself...

**[09:39:47]** Is 32169.

**[09:39:48]** Of course I cannot choose any port.

**[09:39:53]** There is a range from 30000...

**[09:39:56]** To 32767.

**[09:39:58]** Or it gives you a random port if you do not specify.

**[09:40:02]** If you specify the NodePort yourself...

**[09:40:06]** There is another command.

**[09:40:09]** We will see the Service now, and there is also `kubectl describe`.

**[09:40:13]** `describe` is like inspect.

**[09:40:15]** Like `docker inspect`.

**[09:40:17]** You give it a container name...

**[09:40:21]** Or container ID.

**[09:40:23]** `docker image inspect`.

**[09:40:25]** It shows all the metadata of the resource.

**[09:40:31]** The same idea here. The command is the same but named `describe`.

**[09:40:34]** So I say `kubectl describe`.

**[09:40:36]** And give it the Service name.

**[09:40:41]** The Service name is `service/kubernetes-bootcamp`.

**[09:40:47]** It tells me the selector, the IP, the port it listens on...

**[09:40:58]** According to the Service type.

**[09:41:00]** To access the Service I need...

**[09:41:03]** I need the cluster IP...

**[09:41:05]** Which is the Minikube IP...

**[09:41:08]** And I need the port...

**[09:41:12]** Which is 32169.

**[09:41:16]** The cluster IP...

**[09:41:20]** I can say `curl`.

**[09:41:22]** `$(minikube ip)`.

**[09:41:26]** It gives me the cluster IP.

**[09:41:29]** And then...

**[09:41:30]** Give it the exposed port.

**[09:41:34]** The port exposed from the Deployment is 8080 inside.

**[09:41:37]** Press Enter. It gives me a result as if I am inside the container or pod.

**[09:41:43]** And I say `curl localhost:8080`.

**[09:41:46]** Kubernetes bootcamp...

**[09:41:51]** The same results we saw.

**[09:41:54]** At least I say `kubectl get all`.

**[09:41:57]** I have...

**[09:42:00]** Let us go down a little.

**[09:42:03]** Do not scroll too much.

**[09:42:05]** A little.

**[09:42:06]** I have one pod.

**[09:42:08]** I have one Deployment.

**[09:42:11]** The ReplicaSet is one.

**[09:42:12]** One Deployment, one pod...

**[09:42:14]** Inside the pod...

**[09:42:15]** The ReplicaSet is one, and I have a Service created by expose.

**[09:42:22]** Okay.

**[09:42:24]** The next step is to scale the Deployment.

**[09:42:29]** Like `docker service scale web=5` to create five containers.

**[09:42:38]** The same idea, but here we are scaling pods, not containers.

**[09:42:45]** Instead of one Deployment with one pod...

**[09:42:48]** We have a group of pods...

**[09:42:53]** Because scaling happens at the Deployment level.

**[09:42:57]** To scale...

**[09:43:00]** `kubectl scale`.

**[09:43:05]** Give it the Deployment name.

**[09:43:07]** And the number of replicas.

**[09:43:12]** The replicas are 4.

**[09:43:17]** I want to scale this Deployment...

**[09:43:23]** The replicas were one. Now four.

**[09:43:25]** If I say `get all` or `get deployments`...

**[09:43:28]** It says four.

**[09:43:36]** The other three will take some time.

**[09:44:11]** The curl from before...

**[09:44:15]** Curl on the cluster IP...

**[09:44:18]** And the NodePort...

**[09:44:20]** The NodePort we created for the Service.

**[09:44:23]** I do not say which Deployment or which port.

**[09:44:27]** I say I want this Service...

**[09:44:29]** The port...

**[09:44:31]** The request goes to the Service.

**[09:44:34]** The Service sees the available pods...

**[09:44:37]** Or the available Deployment...

**[09:44:39]** And distributes the requests.

**[09:44:45]** So I can execute...

**[09:44:48]** It says "Hello Kubernetes bootcamp".

**[09:44:54]** If I execute again, it responds.

**[09:45:00]** Four pods. Try again.

**[09:45:05]** It may answer from the first, according to the intelligence of the proxy and the scheduler.

**[09:45:13]** It sees who is available.

**[09:45:19]** Let us see the pods: `kubectl get pods`.

**[09:45:26]** `-o wide` gives more information about the pods.

**[09:45:35]** I see which are running and their IPs.

**[09:45:44]** Let us see...

**[09:45:49]** `kubectl cluster-info`.

**[09:45:53]** `cluster-info`...

**[09:46:03]** There was a command that gives more information about the cluster.

**[09:46:07]** `kubectl get nodes`.

**[09:46:14]** `-o wide`.

**[09:46:20]** It shows the nodes and the runtime.

**[09:46:28]** The node uses Docker to create containers...

**[09:46:33]** And the pod IPs are in the same range as Docker's default addresses.

**[09:46:43]** We are talking about a running cluster.

**[09:46:53]** `minikube ip`.

**[09:47:02]** Go to the browser.

**[09:48:40]** [unclear: he returns to the pod view]

**[09:48:44]** We should see the pod.

**[09:48:50]** It should be in the crowd.

**[09:48:54]** We will see it somewhere here.

**[09:49:02]** We see the pods.

**[09:49:07]** There is a new pod.

**[09:49:12]** Or the pods.

**[09:49:16]** There is a new image.

**[09:49:24]** Image, image.

**[09:49:31]** `kubectl set image`.

**[09:49:36]** The image of the Deployment `kubernetes-bootcamp` is this image.

**[09:49:42]** The image has a tag, version 2.

**[09:49:49]** Then I say `get all` or `get pods`.

**[09:49:58]** It terminates the pods, as we said before.

**[09:50:05]** It terminates and creates a new one. Like an update from inside the container or pod.

**[09:50:08]** Until at the end I have four running with the new version.

**[09:50:19]** Until now you can enter the browser and find the same pod. Everything is stable.

**[09:50:24]** The idea is to make a solution for everything related to the Deployment.

**[09:50:28]** A layer on top of the Service, a layer on top of Ingress, a layer on top of anything.

**[09:50:35]** This does not affect anything. This is the advantage of high availability.

**[09:50:39]** I can do a rolling update and the Service stays running.

**[09:50:42]** I can do `rollout status` on the Deployments.

**[09:50:50]** So the rollout is successful.

**[09:50:52]** Then the pods...

**[09:50:55]** All four running.

**[09:50:58]** I can tell it again to make sure.

**[09:51:06]** I can do it from the beginning.

**[09:51:09]** Make sure the image changed.

**[09:51:14]** The image changed to version 2.

**[09:51:16]** I come here and refresh, and find the version is v2.

**[09:51:23]** Keep pressing Ctrl+F5. The pod changes too.

**[09:51:30]** Everything is running as it is.

**[09:51:34]** Nothing changed. The Service is running.

**[09:51:36]** Or the load balancing...

**[09:51:38]** And the expose is running.

**[09:51:44]** Even though we updated and deleted, another pod was opened from scratch.

**[09:51:44]** Let us go back to the dashboard.

**[09:51:46]** Open another terminal.

**[09:51:48]** Make it bigger.

**[09:51:52]** `minikube dashboard`.

**[09:51:57]** Let us see this in the dashboard.

**[09:51:59]** There is a point here. Press it.

**[09:52:04]** Go to workloads.

**[09:52:07]** There were no workloads before. Now there is one running Deployment.

**[09:52:11]** 4 pods and 2 ReplicaSets.

**[09:52:14]** The Deployment...

**[09:52:16]** The Deployment view...

**[09:52:18]** It has information about the Deployment.

**[09:52:21]** 4 pods for the Deployment.

**[09:52:25]** If we go to ReplicaSets, there are 2.

**[09:52:35]** One ReplicaSet has 4 pods.

**[09:52:39]** This is the Deployment.

**[09:52:42]** If we go to Services, the new Service we added with expose.

**[09:52:50]** And so on.

**[09:52:51]** An important point.

**[09:52:53]** If I go to the Deployment...

**[09:52:57]** Among the things I can do...

**[09:53:02]** Edit resource.

**[09:53:04]** Edit resource opens a YAML file.

**[09:53:06]** Or JSON. It does not matter.

**[09:53:10]** It opens the YAML file with all the configuration of the Deployment.

**[09:53:19]** All the configuration.

**[09:53:22]** This is very important.

**[09:53:27]** Necessary.

**[09:53:29]** You will find many things.

**[09:53:32]** Most of them...

**[09:53:34]** We did not write.

**[09:53:37]** Kubernetes itself adds them.

**[09:53:38]** Like status...

**[09:53:42]** [unclear: time-related fields]

**[09:53:44]** These things.

**[09:53:46]** If I want to change anything in the configuration, I can change it here.

**[09:53:50]** I can change the name.

**[09:53:53]** I can change the replicas.

**[09:53:58]** Anything.

**[09:54:00]** And another important thing.

**[09:54:02]** Remember when we talked about Docker...

**[09:54:05]** Docker Swarm...

**[09:54:07]** Docker Compose...

**[09:54:10]** I used to do 20, 30, 40, 50 commands...

**[09:54:12]** To create containers...

**[09:54:21]** All this film and all this series of commands...

**[09:54:26]** I can build the image separately and push it.

**[09:54:33]** Then when I want to create a Deployment from containers built on that image...

**[09:54:36]** Docker Compose...

**[09:54:39]** Docker Swarm with a Service...

**[09:54:46]** The Docker Stack file...

**[09:54:52]** The idea was to make deployment easier and faster.

**[09:54:57]** So we do not execute commands every time.

**[09:55:00]** The same in Kubernetes.

**[09:55:02]** We should not deploy the way we did.

**[09:55:06]** Everything in Kubernetes is through configuration files.

**[09:55:10]** Even when you want to scale up...

**[09:55:13]** Or scale down, or update...

**[09:55:18]** You do it through the file, the same file.

**[09:55:23]** How do these files start?

**[09:55:25]** First...

**[09:55:27]** The Kubernetes files...

**[09:55:31]** You find many templates for any application.

**[09:55:36]** You find many.

**[09:55:39]** You can find a configuration with some things.

**[09:55:42]** But there is another nice way.

**[09:55:46]** From what I did earlier...

**[09:55:48]** All the Deployments I created...

**[09:55:50]** I can take the Deployment from here.

**[09:55:52]** Copy it from this file.

**[09:55:55]** And do these things.

**[09:56:01]** Same for the Service.

**[09:56:03]** Go to the Service.

**[09:56:06]** Edit the Service.

**[09:56:08]** See the Service file.

**[09:56:10]** Take this file.

**[09:56:12]** And so on.

**[09:56:13]** This is how the resources or components work.

**[09:56:15]** For Docker...

**[09:56:18]** Even at the pod level.

**[09:56:20]** Even at the pod level.

**[09:56:22]** Come here.

**[09:56:23]** Edit.

**[09:57:25]** Same for Services and pods.

**[09:57:29]** Wait until all the deletion finishes, then say...

**[09:57:33]** `kubectl get all`.

**[09:57:35]** `kubectl get pod`...

**[09:57:38]** As we did before.

**[09:57:41]** So I can create the thing I did earlier again...

**[09:57:43]** Through the file.

**[09:57:47]** I deleted the things that were not needed.

**[09:58:52]** [unclear: he copies the object from the Kubernetes dashboard]

**[09:58:59]** `kubectl apply`.

**[09:59:03]** `apply -f`.

**[09:59:06]** And give it the file name, `ks.yaml`.

**[09:59:09]** Execute.

**[09:59:11]** It shows the execution quickly.

**[09:59:14]** But also...

**[09:59:15]** `kubectl get all`.

**[09:59:18]** To make sure everything is ready and up and running.

**[09:59:21]** Wait a little.

**[09:59:23]** It tells me the pods and Deployment.

**[09:59:30]** Zero ready. It takes some time.

**[09:59:36]** Until everything is up and running.

**[09:59:39]** And I can also see with the new port...

**[09:59:45]** The new port does this.

**[09:59:47]** We see a port.

**[09:59:50]** `kubectl`...

**[09:59:53]** And view it in the browser.

**[09:59:55]** Here.

**[09:59:58]** [unclear]

**[10:00:00]** If you change...

**[10:00:05]** You can change the responsiveness of the cubes.

**[10:00:09]** The new ports.

**[10:00:13]** Press F5.

**[10:00:16]** Do load balancing.

**[10:00:19]** Another.
