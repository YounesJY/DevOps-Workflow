# English Transcript - Introduction to Kubernetes

Session: 08:36:37 to 08:41:25
Source: machine transcription of Egyptian colloquial Arabic, translated to English.
Note: `[unclear]` marks places where the transcription itself was unintelligible. Commands, host names, ports, and outputs spoken aloud were reconstructed from context and from Kubernetes' documentation where the audio was ambiguous.

---

**[08:36:43]** And you have to have, say, five replicas of the containers, and the five replicas together are called a service.

**[08:36:48]** And the whole point of them working together is the desired state.

**[08:36:53]** The service is exactly the same idea in Kubernetes.

**[08:36:57]** But the difference, and the move from Docker Swarm as something we work with...

**[08:37:04]** Container orchestration in Kubernetes is something like the difference between...

**[08:37:09]** [unclear: he draws an analogy between two tools]

**[08:37:15]** Kubernetes is a project of about twenty years. It was Google's work, or Google's beginning.

**[08:37:24]** Its name was Google Borg, and then Google made a donation to the Cloud Native Computing Foundation.

**[08:37:33]** Which is, like, an organization that manages everything related to the cloud.

**[08:37:38]** To be precise and truthful, Kubernetes is the beating heart of any cloud platform you know.

**[08:37:46]** Google Cloud, AWS, Azure...

**[08:37:51]** There is no cloud without Kubernetes.

**[08:37:54]** I am not saying Kubernetes is implemented inside a cloud.

**[08:37:59]** No, the cloud's internal components are Kubernetes.

**[08:38:06]** Kubernetes is the steering, or the helm, of the ship. It is said to be a Greek word.

**[08:38:16]** Its origin is the captain, the one who steers the ship.

**[08:38:24]** The idea of containers is originally the idea of containers that are shipped on a ship.

**[08:38:28]** So the one who steers the containers is the captain.

**[08:38:35]** This is the idea behind these transitions.

**[08:38:39]** The difficulty of Kubernetes... put your mind at ease.

**[08:38:43]** There is nothing difficult for you, but the difficulty of Kubernetes...

**[08:38:45]** truly comes from the architecture.

**[08:38:48]** Kubernetes has many components.

**[08:38:52]** that relate to each other in Kubernetes.

**[08:38:55]** But truly we do not need to know all the details.

**[08:38:59]** Especially for the people who...

**[08:39:01]** because it will benefit us as people learning DevOps engineering and architecture.

**[08:39:09]** But it is important that we understand...

**[08:39:11]** we understand its basic concepts.

**[08:39:15]** so we can deal with it at the end.

**[08:39:18]** According to Google statistics,

**[08:39:20]** there are billions of containers created every day.

**[08:39:26]** Billions.

**[08:39:27]** This number is incredible.

**[08:39:29]** So at least you should have a basic idea...

**[08:39:32]** even if you will not be a DevOps engineer.

**[08:39:35]** You will find yourself in a microservices architecture, so you must understand

**[08:39:39]** what Docker is, what a container is,

**[08:39:41]** the runtime, and what Kubernetes is.

**[08:39:44]** What we will do in detail:

**[08:39:46]** We will give an introduction to the high-level architecture of Kubernetes.

**[08:39:52]** And then we do a small installation, as much as we can.

**[08:39:55]** And then we talk a little about the detail of this architecture.

**[08:40:00]** We talk about the basic components, not every component.

**[08:40:04]** And after that we do a sample deployment.

**[08:40:08]** We want something small, as much as we can.

**[08:40:12]** No more, no less; understand these bits, we do not need more.

**[08:40:16]** In the official Kubernetes documentation you will find them.

**[08:40:20]** We put the basic architecture of Kubernetes,

**[08:40:25]** they explain it one by one.

**[08:40:28]** Now, we talked about similar things,

**[08:40:30]** and very close, we talked about Docker Swarm,

**[08:40:33]** because it is just an introduction to what we will talk about.

**[08:40:36]** Like Docker Swarm,

**[08:40:38]** Kubernetes starts with...

**[08:40:40]** your Kubernetes cluster starts with

**[08:40:42]** a manager node,

**[08:40:44]** and there are worker nodes.

**[08:40:47]** Any number of worker nodes.

**[08:40:50]** The number is really any number.

**[08:40:52]** There is no specific number as far as I know.

**[08:40:55]** If anyone knows anything else, they can tell us.

**[08:40:57]** What is the manager node?

**[08:40:59]** The manager node is exactly like

**[08:41:00]** the Swarm manager.

**[08:41:02]** Its job is that it is the control plane.

**[08:41:05]** The control plane is everything related to the management

**[08:41:09]** of the containers that exist.

**[08:41:11]** As we will see how... the base is not containers,

**[08:41:13]** but let us take it one by one,

**[08:41:14]** very slowly.

**[08:41:17]** We will talk about the basic components

**[08:41:18]** and the components of the control...

**[08:41:23]** [unclear: the sentence continues into the next session]
