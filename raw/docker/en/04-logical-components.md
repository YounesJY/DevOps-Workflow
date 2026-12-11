# English Transcript - Logical Architecture

Session: 09:07:05 to 09:23:26
Source: machine transcription of Egyptian colloquial Arabic, translated to English.
Note: `[unclear]` marks places where the transcription itself was unintelligible. Commands, object names, and outputs spoken aloud were reconstructed from context and from Kubernetes' documentation where the audio was ambiguous. The course map marks session 04 at 09:07:56, but the topic starts at 09:07:05; session 03 ends at the previous transition.

---

**[09:07:05]** The three most important things Kubernetes does:

**[09:07:09]** high availability,

**[09:07:13]** scalability,

**[09:07:17]** and disaster recovery.

**[09:07:19]** We call it DR.

**[09:07:21]** These are the things Kubernetes does in container orchestration.

**[09:07:28]** How?

**[09:07:29]** The application must always be running.

**[09:07:32]** Container or not, it does not matter to us.

**[09:07:35]** The important thing is that the application always runs.

**[09:07:38]** One of the things we can do is replicas, called a ReplicaSet.

**[09:07:44]** And scalability: I can distribute the workload over many

**[09:07:53]** containers, for example, for the same application.

**[09:08:00]** The last thing is disaster recovery.

**[09:08:02]** It has more than one thing.

**[09:08:03]** The design differs from one person to another.

**[09:08:08]** That is the idea of disaster recovery.

**[09:08:10]** Disaster recovery is about expecting the disaster.

**[09:08:14]** That is the difference between people.

**[09:08:16]** Let us start from one beginning.

**[09:08:20]** In the beginning was the container.

**[09:08:22]** Kubernetes is container orchestration,

**[09:08:26]** so it must start with a container.

**[09:08:28]** So I have a container.

**[09:08:31]** But the problem is the container itself.

**[09:08:38]** First, if I have a container,

**[09:08:41]** you know the container is isolated by the network.

**[09:08:45]** The container is isolated.

**[09:08:47]** The container gets an IP.

**[09:08:51]** For example, I have one application using this container.

**[09:08:56]** The idea is that if this container goes down,

**[09:08:59]** containers die; a group can die and go away,

**[09:09:02]** and we open other containers.

**[09:09:04]** The new one gets a new IP.

**[09:09:06]** So high availability is broken here.

**[09:09:11]** I do not have high availability.

**[09:09:13]** I see container IPs like this.

**[09:09:15]** The container IPs changed, the world changed.

**[09:09:18]** In addition to what you have.

**[09:09:51]** In any other orchestration tool, or native orchestration in the container runtime like Docker Swarm,

**[09:09:58]** its basic scheduling component, its basic building block, is not the container.

**[09:10:06]** Its basic building block is something called the pod.

**[09:10:10]** The pod is a box with one or more containers inside.

**[09:10:17]** The pod is the basic building unit of Kubernetes.

**[09:10:21]** When we talk about an IP address, we talk about the pod's IP address, not the container's.

**[09:10:25]** Does that mean the container has no IP address?

**[09:10:27]** Of course it has one. It does not change anything, and it does not play with the container runtime.

**[09:10:32]** Either way, the container's thing is one thing; naturally a container has an IP.

**[09:10:36]** But that IP does not matter to us and is not our concern.

**[09:10:39]** The pod is an abstraction layer.

**[09:10:41]** You do not see a pod as a thing.

**[09:11:13]** [unclear: he continues the definition]

**[09:11:15]** The basic technical idea is that it is

**[09:11:21]** an abstraction over one or more containers.

**[09:11:23]** So when you talk about a deployment...

**[09:11:28]** a Deployment is made for pods,

**[09:11:30]** not for the container alone.

**[09:11:33]** You can define the container inside it.

**[09:11:38]** In addition, when we do replication, as we will see,

**[09:11:42]** [unclear: the replication level is garbled]

**[09:11:46]** Another thing: the container and its IP and all of that

**[09:11:52]** is not what the user deals with.

**[09:11:55]** The user deals with something else called a Deployment.

**[09:11:58]** What is a Deployment?

**[09:12:00]** A Deployment is a group of pods.

**[09:12:07]** A Deployment is also an abstraction layer.

**[09:12:11]** Its job is to keep the application at the Deployment level, not the pod level.

**[09:12:19]** Remember when we talked about the Service? The Service was a group of containers.

**[09:12:23]** The Deployment is a group of pods.

**[09:12:28]** At the Deployment level, I specify the number of replicas.

**[09:12:40]** And I specify the update.

**[09:12:42]** Remember the update when we did the rolling update of the service in Docker Swarm?

**[09:12:48]** We said you specify the update parallelism,

**[09:12:51]** for example two containers at a time, and so on.

**[09:12:54]** It is the same here at the Deployment level.

**[09:12:57]** The first shift in thinking and in the architecture from Docker Swarm to Kubernetes

**[09:13:05]** is that the unit is not the container.

**[09:13:07]** The unit is the pod.

**[09:13:09]** That is the first shift.

**[09:13:11]** The second shift is that the group

**[09:13:15]** that used to be called a Service,

**[09:13:18]** which was a group of containers,

**[09:13:20]** is now a group of pods,

**[09:13:21]** and we do not call it a Service;

**[09:13:23]** we call it a Deployment.

**[09:13:24]** So when I go and say

**[09:13:27]** `kubectl create`

**[09:13:30]** `deployment`,

**[09:13:31]** inside this create deployment

**[09:13:33]** I specify the pod

**[09:13:35]** and I specify the replicas.

**[09:14:38]** [unclear: several sentences about the pod's properties]

**[09:15:00]** People, when they start, start with the Deployment.

**[09:15:06]** Above this, there is another abstraction layer

**[09:15:11]** called a Service.

**[09:15:12]** This is what the user actually deals with.

**[09:15:16]** Why does the user deal with the Service?

**[09:15:19]** Because after you make your Deployments

**[09:15:22]** and specify replication,

**[09:15:23]** all these pods and Deployments and the configuration for this application

**[09:15:29]** are replicated across node two, node three, node four, node five, and so on.

**[09:15:36]** So dealing directly with the Deployment does not work,

**[09:15:38]** because the whole Deployment can go away, all its pods can go away and move somewhere else.

**[09:15:43]** To do load balancing,

**[09:15:47]** we make a Service.

**[09:15:50]** So the user does not deal with the Deployment directly and run into the problem.

**[09:15:53]** We make another component, another resource in Kubernetes, called a Service.

**[09:15:58]** The user deals with the Service.

**[09:16:00]** The Service is nothing but a load balancer.

**[09:16:05]** No more, no less.

**[09:16:07]** The Service itself is nothing.

**[09:16:09]** There is nothing inside it.

**[09:16:10]** It is just an abstraction layer.

**[09:16:11]** It just lets the user talk to it.

**[09:16:13]** When the user talks to it, it distributes

**[09:16:16]** the load

**[09:16:19]** across the nodes and pods, or distributes it by round robin.

**[09:16:26]** A request goes here, a request here, a request here, a request here,

**[09:16:31]** so it is distributed normally.

**[09:16:35]** The user deals with it. Above the Service, I can add another layer.

**[09:16:41]** That is...

**[09:16:43]** The Service is normally a NodePort.

**[09:16:47]** For example, node one, node two...

**[09:16:53]** and my Service...

**[09:16:57]** on port 30000...

**[09:17:01]** so the URL is not ugly.

**[09:17:07]** It is not a node IP and a port.

**[09:17:09]** Above the Service I make something called Ingress.

**[09:17:11]** Ingress network.

**[09:17:14]** Ingress is like...

**[09:17:18]** Ingress lets me...

**[09:17:22]** for example, several paths:

**[09:17:24]** `/mydash` goes to an IP,

**[09:17:30]** `/mydash` goes to an IP,

**[09:17:36]** and so on,

**[09:17:40]** and there is a domain...

**[09:17:44]** In the end, you deal with the Ingress.

**[09:17:49]** Here the problem begins.

**[09:17:52]** Here the complexity begins, the complexity that makes people lose their minds.

**[09:17:58]** This thing really makes the mind leave the head.

**[09:18:01]** The reason for the complexity...

**[09:18:04]** The reason for the complexity: I want a component...

**[09:18:37]** [unclear: the explanation breaks up]

**[09:18:42]** That is why the complexity.

**[09:18:47]** The idea is many abstraction layers on top of each other.

**[09:18:50]** To achieve high availability,

**[09:18:52]** scalability,

**[09:18:53]** and disaster recovery,

**[09:18:55]** without needing every time...

**[09:18:56]** the user's connection, changing the IP, changing the name,

**[09:18:59]** and so on.

**[09:19:02]** Beyond all that...

**[09:19:04]** In programming there is something...

**[09:19:11]** [unclear]

**[09:19:17]** But we know there is...

**[09:19:23]** [unclear]

**[09:19:59]** The pods changed their names, for example, as written in the script.

**[09:20:04]** Another object that exists in Kubernetes is called a ConfigMap.

**[09:20:10]** A ConfigMap is a map of configuration.

**[09:20:16]** For example, I tell you `DB_HOST`, the database service,

**[09:20:20]** the database that the pods look at to know which database service.

**[09:20:28]** For example, the database components here.

**[09:20:31]** `DB_HOST` was, for example, `postgres`.

**[09:20:35]** Go and change `postgres` to `mysql`.

**[09:20:37]** Remove the word `postgres` from the file

**[09:20:39]** and call it, for example, `mysql`.

**[09:20:44]** You do not need to edit all the pods or the Deployment.

**[09:20:48]** As you can see, everything we do...

**[09:21:22]** [unclear: a long passage is lost in the transcription]

**[09:21:57]** These are the things you need to know.

**[09:22:06]** We talked about...

**[09:22:11]** I think these are the most important things. If you know these,

**[09:22:15]** you do not need to know more.

**[09:22:17]** The rest is repetition or revolves around the same thing.

**[09:22:23]** Now let us do a simple deployment on our cluster.

**[09:22:29]** A very simple sample deployment.

**[09:22:32]** To do a sample deployment, let us look at an easy example.

**[09:22:37]** Let us go step by step.

**[09:22:40]** I honestly find the official Kubernetes documentation the best.

**[09:22:44]** In the official documentation, if you go to Learn Kubernetes Basics,

**[09:22:50]** it takes you to a deployment.

**[09:22:55]** This is the cluster.

**[09:22:59]** These are the steps.

**[09:23:05]** After that, scale it.

**[09:23:07]** And the cluster.

**[09:23:09]** It is the same thing we did in Docker and Docker Swarm.

**[09:23:14]** It is not one thing.

**[09:23:16]** We said in the cluster...

**[09:23:19]** [unclear: the sentence continues into session 05]
