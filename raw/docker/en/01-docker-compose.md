# English Transcript - Docker Compose

Session: 06:16:10 to 07:04:52
Source: machine transcription of Egyptian colloquial Arabic, translated to English.
Note: `[unclear]` marks places where the transcription itself was unintelligible. Commands, image names, and file contents spoken aloud were reconstructed from context and from the instructor's companion notebook, not read back verbatim.

---

**[06:16:26]** An application is many components. It has this, this, and this, and it can use any other application.

**[06:16:34]** Any application is built from components, and there are other things to consider.

**[06:16:44]** If you have an application that scales a little, it grows to many people.

**[06:16:52]** For example, the web front end can be more than one component.

**[06:17:01]** You can have more than one web front end behind load balancing.

**[06:17:12]** The authentication part can be two components. The database part can be more than that. And so on.

**[06:17:57]** Each component is called a **service**. Every application is made of a set of services.

**[06:18:10]** The application has a web front-end service, an authorization service, an authentication service, a logging service, a database service, and so on.

**[06:18:21]** Each service is made of smaller pieces. A service is not one web server; it can be several web servers behind a load balancer.

**[06:18:34]** The end result is that your application is made of many small components, and the small components together make the application.

**[06:18:50]** Each small component is called a **microservice**.

**[06:19:00]** The front-end service is made of microservices, and each microservice is a container in our world.

**[06:19:14]** The service itself is one or more identical microservices.

**[06:19:27]** In container language, a service is two or more identical containers, or nearly identical.

**[06:19:37]** The differences can be tiny; one container might be the leader and the others wait for it.

**[06:19:52]** So I have a group of identical microservices, and together they form a service such as the front end.

**[06:20:00]** A group of services such as web front end, back end, logging, authorization, and authentication — together they are the application.

**[06:20:09]** That is the general concept. The most famous application of containers is this.

**[06:20:18]** We will focus on this in two sessions.

**[06:20:24]** When I say service, it is one or more identical containers. Each container is a microservice.

**[06:20:37]** This is called microservice architecture.

**[06:20:42]** The opposite is one big server that does everything.

**[06:20:52]** It has some web front-end code, some database code, some middleware code, some login code.

**[06:21:03]** You write it in C# or Python, ten thousand lines, and it does everything.

**[06:21:15]** That is the monolithic application.

**[06:21:26]** The monolith is one application with all the components or services inside it.

**[06:21:39]** The microservices idea is to split it into services. I am not saying split everything; it can be a good problem to start with at home.

**[06:21:50]** The monolith becomes a set of services, and each service becomes a microservice.

**[06:22:01]** One container runs the web front end; if it fails, another takes its place.

**[06:22:08]** If anything happens to a container, we delete it and bring another.

**[06:22:13]** Another thing related to the service concept: in Docker, the service is the container plus the code, plus the network, plus the storage.

**[06:22:40]** Any container with its configuration on the image, its storage, its networking, its ports and port mapping — all of that together is the service in Docker.

**[06:23:01]** Every container with this configuration is a service. This is an important concept, and we will see how to apply it in Docker.

**[06:23:13]** If the idea is to bring up an application, the unit is the container.

**[06:23:23]** The idea is to bring up the application and do what is needed between the services: share the network, pass environment variables, and so on.

**[06:23:41]** If I want a web service with a front end and a database, I can already do it in Docker.

**[06:23:55]** I can create a Dockerfile for the front end, configure it, build the image, and use commands to set up the runtime.

**[06:24:13]** The same for the database: a Dockerfile, metadata, runtime configuration, then create the containers with Docker commands, create the storage and network, and make sure they talk to each other.

**[06:24:35]** Up to here there is no problem. You can follow this approach.

**[06:24:41]** But when the project grows, it is not logical to work this way.

**[06:24:49]** You have 20 containers here, 30 there, 40 there, each with its own Dockerfile and its own ten commands. It is not logical.

**[06:25:04]** There is a better way to create these services and the application.

**[06:25:11]** Exactly like the Dockerfile idea.

**[06:25:16]** The Dockerfile removed the manual work of building an image; you build declaratively with a simple text file.

**[06:25:34]** The same idea applies to deploying services and applications: provide a file that describes them.

**[06:25:45]** I want to implement the services; I can do it without all that manual work.

**[06:25:57]** There was a company called Orchard [unclear] with a Python application called Fig.

**[06:26:10]** Fig was a Python application, a Python module you write to define containers.

**[06:26:22]** The idea: I want a container for this, a container for that, a network, configuration, a volume, and so on.

**[06:26:50]** All of that was done in Fig.

**[06:26:53]** Then Docker Inc. acquired Orchard and took the Python application called Fig.

**[06:27:07]** After that it became Docker Compose.

**[06:27:12]** Docker Compose is a Python application [unclear] whose job is to automate bringing up the application with all its services.

**[06:27:24]** The important thing is that it is not part of the Docker runtime you download and execute.

**[06:27:35]** To use Docker Compose you have to install it.

**[06:27:38]** Two lines: download and install, then make sure it works.

**[06:28:43]** You run `docker-compose` and it should work.

**[06:28:49]** `docker-compose --version` should show the current version.

**[06:29:04]** Compose is like Docker: it automates something, so it needs a declarative file.

**[06:29:11]** It needs to understand what you want to do. The file that defines the services is `docker-compose.yml`.

**[06:29:31]** The syntax is YAML.

**[06:29:38]** YAML is [unclear] a subset of JSON, without the curly braces.

**[06:29:48]** The idea is the same: key-value pairs, nesting.

**[06:30:12]** Let's look at the basic components one by one.

**[06:30:21]** There are four top-level keys.

**[06:30:27]** The first is `version`, then `services`, then `networks`, then `volumes`.

**[06:30:49]** These are the four top-level keys in the YAML file `docker-compose.yml`.

**[06:31:27]** `version` is [unclear] the only required one [unclear: but it can be optional].

**[06:31:39]** Here it is 3.8; you can check the official Compose documentation for the current release.

**[06:31:49]** I will run 3.7.

**[06:31:50]** The file and the code are in the GitHub repository; I will put them in the notebook.

**[06:32:05]** The second thing is services. Let's start with the easier ones: networks.

**[06:32:10]** The `networks` key tells the Docker engine to create a network with the name `counter-net`.

**[06:32:27]** For this application: a web front end and a Redis cache for the database.

**[06:32:35]** A simple key-value database to count the number of people who visited the web page.

**[06:32:39]** Every refresh counts as a new hit, so the number of hits on the page increases.

**[06:32:45]** The Redis cache keeps the count so it is not lost.

**[06:32:52]** This part is exactly what a `docker network create counter-net` does.

**[06:33:13]** The volume part you already know: `docker volume create counter-vol`.

**[06:33:23]** This is the easiest thing: define a network called `counter-net`, and there is nothing else after it because there is no configuration.

**[06:33:33]** You could set a driver or options, and we will see that later.

**[06:33:49]** An important point: Docker Compose does nothing strange. It only automates the creation of the service. It does not invent a concept that did not exist in Docker.

**[06:34:09]** The first two are easy. Let's look at the last one, services, after version.

**[06:34:17]** We understand the service concept: a container or more, identical, plus network and storage.

**[06:34:34]** Here I have a service called `web-fe`, which means one or more containers called `web-fe`. The name means nothing by itself.

**[06:34:59]** I have another service called `redis`.

**[06:35:01]** The service is a container, but we stopped saying container because it can be more than one.

**[06:35:11]** A container with its network, volume, and configuration — that is a service.

**[06:35:18]** So I have a container called web-fe and a service called web-fe, and a service called redis.

**[06:35:26]** For the redis service, let's keep it simple.

**[06:35:29]** Inside the service I define the things related to the container.

**[06:36:06]** It listens as redis and attaches to the network `counter-net`.

**[06:36:15]** Everything written here translates to a Docker command. We have seen this before.

**[06:36:24]** Every key-value line in the Compose file is a Docker command; I just put them in one file so they are easy to run, edit, distribute, and use in CI/CD.

**[06:36:49]** Let's look at the web front end, which has more.

**[06:36:54]** In the redis part I gave nothing: the image is redis, and it connects to the network `counter-net`.

**[06:37:02]** For web-fe, there is no ready image, so I have to build one.

**[06:37:08]** The first thing is `build`. The path is the build context, `.`.

**[06:37:24]** `.` is the build context; it looks for the Dockerfile and builds the web-fe image.

**[06:37:38]** Here is the Dockerfile. Let's open it.

**[06:37:51]** It adds a base image, Python 3.6, copies everything to `/code`, sets the working directory to `/code`, and runs `pip install -r requirements.txt` (Flask and Redis).

**[06:38:27]** Then it runs the front-end container on this port, and the Redis host is `redis`.

**[06:39:08]** The code connects to the Redis database at host `redis`, port 6379.

**[06:39:15]** The Redis database's host is the container or server named `redis`, and its port. It saves the hit count in Redis and increments it.

**[06:39:37]** It returns a message: you visited me this many times.

**[06:39:49]** Simple code: Python, Flask, a web browser, and Redis.

**[06:40:03]** First it builds the Dockerfile, then the command.

**[06:40:16]** There is a target port 5000, the port mapping.

**[06:40:22]** Port mapping works differently here; there is more than one way.

**[06:40:29]** The recommended way is `target` and `published`; the other is `5000:5000`.

**[06:40:36]** The documentation for Compose uses `target: 5000` and `published: 5000`.

**[06:40:46]** The same for volumes: you can use the mapping or a bind mount.

**[06:41:06]** The volume's source is `counter-vol`, its target is `/code`, mounted inside the container.

**[06:41:24]** In networks, I said connect to `counter-net`.

**[06:41:32]** Notice that everything we talked about separately is now together.

**[06:41:39]** Instead of building the image in a Dockerfile and then running `docker run`, I did everything in one file: it builds the image, runs the containers, and maintains all the services and microservices as one unit.

**[06:42:02]** So to deploy this, I go to the `counter-app` folder and run `docker-compose up`.

**[06:42:19]** Simple: `docker-compose up`. Nothing more.

**[06:42:54]** The syntax is clear.

**[06:43:01]** It will create the network and the volume, then build and run the application, and give me the logs.

**[06:44:26]** It creates the network and volume, and at the end runs the application.

**[06:44:34]** If you remember the Flask application, when it runs and serves, it runs on this port.

**[06:44:45]** I open the browser and go to `http://localhost:5000`.

**[06:45:00]** I refresh; it says you visited me two times, three times, and so on. It saves this in Redis.

**[06:45:11]** That is how I know I visited once, twice, or three times: from the Redis cache.

**[06:45:16]** Let's see how this is reflected in Docker itself.

**[06:45:30]** If I go to Docker and clear the screen, I see two containers running and three images: Python 3.6 and Redis pulled, and the web-fe image built. There is a network and a volume.

**[06:46:05]** There is a volume; [unclear] three volumes.

**[06:46:19]** [unclear]

**[06:46:36]** We will remove everything and see.

**[06:46:49]** We will run `docker compose down` and see the volume.

**[06:47:03]** Notice something here: the containers created should be named after the service `web-fe`, but in reality the container is named `counter-app_web-fe_1`.

**[06:47:31]** [unclear: and the Redis container]

**[06:48:05]** There is a container built on the Redis image, and its name is [unclear].

**[06:48:14]** An important point: when you run Docker Compose, every component it creates — container, volume, or network — starts with the application name. The application name is the folder name, `counter-app`.

**[06:49:02]** You can override this. There is an option in Compose: `container_name`. If you give a name, it does not add the prefix.

**[06:49:34]** But it is better to check this because there are cases [unclear].

**[06:49:44]** If I go into the containers and want to enter one, I can use `docker exec`.

**[06:50:03]** One of the things I can do is right-click and open a shell; it is like `docker exec` and opens the container's shell while it is running, adding a process.

**[06:50:20]** It opened `/code`, the directory created during the build.

**[06:50:26]** I can run `ip address show` and see the IP, for example 172.25.0.3.

**[06:50:39]** I can ping `redis`.

**[06:50:45]** When I ping `redis`, it answers. `redis` is the service name, not the OS name inside the container; it is the service name itself.

**[06:51:04]** The hostname is the container ID, but containers can talk to each other by the service name.

**[06:51:16]** This is important for name resolution. Containers on the same network can resolve each other because Docker has a resolver that lets a container reach another by container name.

**[06:51:39]** The container name is the name I give when I create it with `--name`; it is not the hostname. The hostname is something else, defined by the Docker engine.

**[06:51:54]** If I go to the second container [unclear] and ping the first by its IP, it works.

**[06:52:32]** [unclear: the ping from the other container]

**[06:52:57]** [unclear]

**[06:53:02]** It replies. The same for the web-fe container at 172.25.0.3.

**[06:53:06]** I can ping the two containers by IP, and I can also ping by name.

**[06:53:28]** The web-fe container is 172.25.0.3.

**[06:54:03]** To use `docker exec`, I need the container ID or name.

**[06:54:13]** The easier way is `docker-compose exec`: I give it the service name, and it finds the container.

**[06:54:30]** I do not need the container ID. I give the service name, and Compose resolves it.

**[06:54:38]** It takes the application name, the service name, and the container index.

**[06:54:51]** The container name can be anything; what matters is the service name.

**[06:55:02]** `docker compose exec web-fe sh`, then `ping redis`.

**[06:55:15]** This is one of the nice things when you move from containers to services; the next step is bigger [Swarm].

**[06:55:29]** It is important to understand the service concept.

**[06:55:37]** [unclear]

**[06:55:59]** [unclear]

**[06:56:08]** The second container is the service `web-fe`, and this is the running command, and the two are up and running.

**[06:56:16]** One listens on port 6379 and the other on port 5000, with mapping.

**[06:56:24]** This is one of the things you can think about.

**[06:56:30]** You told me there are services, but I want to talk about some things.

**[06:56:42]** We have seen this, but I have not gone into every detail of Compose because it is very large.

**[06:56:50]** Maybe another time we will look at more, but I have not covered everything.

**[06:56:58]** For example, I want to remove all of this.

**[06:57:05]** Instead of going container by container and removing each one, I implement it as services with Docker Compose.

**[06:57:10]** `docker compose down` is the opposite of `up`.

**[06:57:22]** It deletes the containers and networks, but not the images and not [unclear: the volumes].

**[06:57:26]** [unclear]

**[06:58:04]** [unclear: it does not download every time; it keeps them in the image cache]

**[06:58:12]** If you want to remove the images too, you add `--rmi all`.

**[06:58:20]** `--rmi all` deletes all the images.

**[06:58:25]** We deleted all the volumes and came here.

**[06:58:30]** I want the web front-end service and all its containers to see everything and see the internet, but I do not want the Redis cache to see the internet. That is a backend thing.

**[06:58:47]** You can create two networks: a shared network where both see each other and the internet, and another network that does not see the internet.

**[06:58:59]** Create a second network called `internal-net`, and in its configuration set `internal: true`.

**[06:59:41]** [unclear: it is internal]

**[06:59:45]** The web front end connects to `counter-net` and to the second network, which we renamed `backend-net`.

**[07:00:00]** It was called `frontend-net`.

**[07:00:15]** The web front end will be on two networks, and Redis will be on the backend network.

**[07:00:29]** On this basis, if anything goes wrong in the Compose file, the whole deployment stops.

**[07:00:43]** Any syntax error stops everything; anything it cannot do stops everything.

**[07:00:50]** Then run `docker compose up -d`.

**[07:01:03]** It created the network, the volume, and the two containers.

**[07:01:11]** The output is cleaner. The network is `counter-app_backend-net`, then `counter-app_frontend-net`, then the volume `counter-app_counter-vol`. Everything gets the `counter-app` prefix.

**[07:01:37]** [unclear]

**[07:01:39]** Let's test. `docker compose exec web-fe ping google.com`.

**[07:01:59]** It pings Google.

**[07:02:03]** Then `docker compose exec redis ping google.com`.

**[07:02:08]** I want to stay on Redis and ping Google.

**[07:02:21]** It does not reply. It fails.

**[07:02:28]** I check that the app still works: refresh and the count still increments.

**[07:02:40]** One, two, three times.

**[07:02:45]** This is something to consider when you deploy: it is not necessarily production, but you prepare it for production. The volumes, the networks, who talks to whom, the configuration and settings of each service.

**[07:03:05]** Docker Compose is a big topic; there are more details than we can cover.

**[07:03:18]** The best place is the Docker documentation itself, Docker Compose, and the Compose specification.

**[07:03:29]** There are also good courses and resources; the topic is large.

**[07:03:41]** We covered the general idea and the general flow.

**[07:03:51]** That is the Docker Compose idea. As the project grows, from a few containers here and there to services, applications, microservices, and an application with several services, each with several containers, it grows to tens, hundreds, maybe thousands of containers.

**[07:04:21]** I do not think one Docker host can handle all of that.

**[07:04:31]** That is the end of Docker Compose, and you need to start distributing the services and containers across more than one Docker host. That is the next idea.

---

End of Compose session: 07:04:52.
