---
title: Lazydocker
aliases:
  - Lazy Docker
  - Docker TUI
  - Lazydocker daily use
tags:
  - docker
  - tooling
  - lazydocker
---

# Lazydocker

A terminal UI for Docker and Docker Compose. It shows projects, services, containers, images, volumes, and networks in one window, and binds the common commands to single keys.

Lazydocker is a front end, not a second Docker daemon. It talks to the same Docker daemon through the same socket, and its Compose actions call the Compose CLI. Every action maps to a normal Docker operation you could run yourself.

| Task | Plain Docker | Lazydocker |
| --- | --- | --- |
| See what is running | `docker ps` | Containers panel |
| Read logs | `docker logs -f` | Select, then `m` |
| Open a shell | `docker exec -it ...` | Select, then `E` |
| Restart | `docker restart` | Select, then `r` |
| Compose up/down | `docker compose up -d` | Services panel, then `U` / `D` |
| Clean up | `docker system prune` | Bulk commands menu, `b` |
| Automation | Scriptable | Not the right tool |

---

## 1. What Does It Add?

It removes the context switching. Instead of remembering a container ID, opening another terminal, and typing a command, you select the object and press a key. The bottom bar shows the keys that apply to the current panel, so you do not have to memorise the whole map.

It is most useful for:

- Checking which containers are running and why one exited.
- Following logs while editing code.
- Opening a shell inside a container.
- Restarting a service after a configuration change.
- Starting and stopping a Compose project.
- Seeing which images, volumes, and networks are taking space.

It is not useful for repeatable operations. If a step must happen the same way every time, put it in a script, a Compose file, or a CI job.

---

## 2. How Do You Install It?

The official releases are on GitHub. On Linux x86_64, download the archive, verify its checksum, and put the binary in `~/.local/bin`:

```bash
VERSION=v0.25.2
cd /tmp
curl -fLO "https://github.com/jesseduffield/lazydocker/releases/download/${VERSION}/lazydocker_0.25.2_Linux_x86_64.tar.gz"
curl -fLO "https://github.com/jesseduffield/lazydocker/releases/download/${VERSION}/checksums.txt"

grep 'Linux_x86_64' checksums.txt
sha256sum -c <(grep 'Linux_x86_64' checksums.txt)

tar -xzf lazydocker_0.25.2_Linux_x86_64.tar.gz lazydocker
install -Dm755 lazydocker "$HOME/.local/bin/lazydocker"
lazydocker --version
```

The version above was the latest release when this note was written. Replace `v0.25.2` and the archive name with the current release. For another architecture, use the matching asset from the releases page: `Linux_arm64`, `Linux_armv7`, `Darwin_x86_64`, and so on.

The install block is POSIX shell. In fish, use `set VERSION v0.25.2` instead of `VERSION=...`, and replace the process substitution with `psub`:

```fish
sha256sum -c (grep 'Linux_x86_64' checksums.txt | psub)
```

Or run the block in `bash`.

The project also ships a convenience script:

```bash
curl -fsSL https://raw.githubusercontent.com/jesseduffield/lazydocker/master/scripts/install_update_linux.sh | bash
```

That script installs into `~/.local/bin` and does not verify the checksum. Use it for a quick update; use the manual steps when you want the verification.

Make sure `~/.local/bin` is on `PATH`. On this machine it already is, and the binary is installed at `/home/unisjy/.local/bin/lazydocker`.

Docker access matters more than the install path. Confirm that the client works without `sudo`:

```bash
docker ps
```

If that fails with a permission error, fix the `docker` group membership first; the Docker track covers the trade-off in [Installing Docker](../docker/04-installing-docker.md). Membership in that group is effectively root access to the host.

Other platforms have packages on the releases page and through common package managers. The rest of this note is Linux-focused because that is where it is being used.

---

## 3. How Do You Launch It?

```bash
lazydocker
```

Inside a Compose project directory, it detects the project automatically. To point it at a specific project or file:

```bash
lazydocker -p myproject
lazydocker -f docker-compose.yml
```

A fish abbreviation makes the daily command shorter:

```fish
abbr -a -- lz lazydocker
```

For bash or zsh:

```bash
alias lz='lazydocker'
```

The interface has six panels:

| Key | Panel |
| --- | --- |
| `1` | Projects |
| `2` | Services |
| `3` | Containers |
| `4` | Images |
| `5` | Volumes |
| `6` | Networks |

Use `[` and `]` to move between tabs, `/` to filter the current list, `esc` to go back, and `q` or `Ctrl-C` to quit. Mouse support is available, but the keyboard is faster once the panel keys are familiar.

---

## 4. Which Keys Matter Day to Day?

Keys are context-sensitive. The same letter can do different things in different panels, so read the bottom bar before pressing something destructive.

### Containers

| Key | Action |
| --- | --- |
| `m` | View logs |
| `E` | Exec into a shell |
| `a` | Attach to the container |
| `r` | Restart |
| `s` | Stop |
| `p` | Pause |
| `d` | Remove |
| `e` | Show or hide stopped containers |
| `w` | Open the first HTTP port in a browser |
| `b` | Bulk commands |
| `c` | Run a predefined custom command |

### Services (Compose)

| Key | Action |
| --- | --- |
| `U` | Bring the project up with `docker compose up -d` |
| `D` | Bring the project down |
| `u` | Bring the selected service up |
| `S` | Start the selected service |
| `s` | Stop the selected service |
| `r` | Restart the selected service |
| `m` | View service logs |
| `E` | Exec into the service container |
| `R` | View restart options |
| `b` | Bulk commands |

### Images, Volumes, and Networks

| Key | Action |
| --- | --- |
| `d` | Remove the selected object |
| `b` | Bulk commands, including prune options |
| `c` | Run a predefined custom command |

### Global

| Key | Action |
| --- | --- |
| `1`-`6` | Focus a panel |
| `+` / `_` | Next or previous screen mode |
| `[` / `]` | Previous or next tab |
| `/` | Filter |
| `esc` | Return |
| `q` | Quit |

---

## 5. What Does a Daily Workflow Look Like?

### A container is misbehaving

1. Press `3` for containers.
2. Filter with `/` if the list is long.
3. Press `m` to follow the logs.
4. Press `E` to open a shell and inspect the filesystem.
5. Press `r` to restart after a fix, or `s` to stop it.

### A Compose stack needs starting

1. Press `1` and select the project.
2. Press `2` for services.
3. Press `U` to bring the whole project up in the background.
4. Press `m` on a service to follow its logs.
5. Press `D` when the stack should stop.

### A container serves a web app

Select it and press `w`. Lazydocker opens the first exposed port over HTTP. If the application uses HTTPS or a non-standard path, use the port mapping directly.

### Disk space is filling up

Press `4`, `5`, or `6` for images, volumes, and networks. Press `d` to remove one object, or `b` to open the bulk menu. The bulk menu includes the Compose `down` variants, including `down --volumes` and `down --rmi all`.

### Logs need a longer window

The default log window is 60 minutes. Change `logs.since` in the configuration file; see the next section.

---

## 6. How Do You Configure It?

The configuration lives at:

```text
~/.config/lazydocker/config.yml
```

Create it from the built-in defaults:

```bash
mkdir -p ~/.config/lazydocker
lazydocker --config > ~/.config/lazydocker/config.yml
```

From the project panel, `e` opens the config in your editor and `o` opens it with the system opener. Restart Lazydocker after editing.

The settings worth knowing:

| Setting | Effect |
| --- | --- |
| `gui.theme` | Border and selection colours |
| `gui.sidePanelWidth` | Width of the left panel |
| `logs.since` | How far back the log view starts |
| `commandTemplates` | The commands behind menu actions |
| `bulkCommands` | The entries in the `b` menu |

A longer log window:

```yaml
logs:
  since: 24h
```

The default `commandTemplates` already uses the Compose v2 command:

```yaml
commandTemplates:
  dockerCompose: docker compose
```

If a machine still has only the old `docker-compose` binary, change that value to `docker-compose`. On a current Docker install, leave it alone.

Custom commands are useful when a project has a repeated operation that Lazydocker does not expose. Add it under `commandTemplates` or `bulkCommands`, using the template variables shown in the default file. Keep the YAML indentation intact; a malformed file makes the UI fall back or fail to start.

---

## 7. What Should You Be Careful About?

| Action | Risk |
| --- | --- |
| `d` on a container | The container and its writable layer are removed |
| `d` on a volume | The data is removed; there is no undo |
| `D` on a project | The Compose project is brought down |
| `b` → `down --volumes` | Project containers and named volumes are removed |
| `b` → prune | Unused objects are deleted globally |

Lazydocker does not ask for confirmation on every action. Read the selection and the bottom bar before pressing a key. The interface makes destructive commands fast, which is the point and also the risk.

It also hides the command it runs. While learning, that is a disadvantage: you see the result but not the syntax. When a task matters, run the equivalent `docker` command once so the operation is visible and reproducible.

Finally, Lazydocker is a local tool. It is not a replacement for `docker compose` in CI, and it is not a cluster dashboard. For Kubernetes, use `kubectl`, the Kubernetes extension, or a purpose-built UI.

---

## 8. How Do You Upgrade or Remove It?

Check the latest release:

```bash
curl -fsSL https://api.github.com/repos/jesseduffield/lazydocker/releases/latest \
  | grep '"tag_name"'
```

Upgrade by repeating the download and `install` steps with the new version, or rerun the convenience script. The binary is self-contained; there is no package database entry to update.

Remove the binary:

```bash
rm "$HOME/.local/bin/lazydocker"
```

Remove the configuration too, if you do not want to keep it:

```bash
rm -rf "$HOME/.config/lazydocker"
```

---

## Related

- **[Docker track](../docker/README.md)** - the commands Lazydocker wraps
- **[Installing Docker](../docker/04-installing-docker.md)** - the `docker` group and why it is root-equivalent
- **[Containers Deep Dive](../docker/09-containers-deep-dive.md)** - lifecycle, logs, and exec
- **[Storage](../docker/11-storage.md)** - volumes and the data that `d` can delete
- **[Docker Compose](../docker-compose/01-docker-compose.md)** - the project and service model behind the Compose panels

## 📌 Summary

- Lazydocker is a terminal front end over the Docker daemon and Compose CLI, not a separate daemon.
- Install the release binary into `~/.local/bin`; verify the checksum when you care about supply-chain integrity.
- `docker ps` must work without `sudo` before the UI is useful.
- Run `lazydocker` in a Compose project directory, or pass `-p` / `-f`.
- `1`-`6` select panels; `m` logs, `E` shell, `r` restart, `s` stop, `d` remove, `b` bulk commands.
- `U` brings a Compose project up, `D` takes it down, and `R` shows restart options.
- `d` on a volume is permanent; read the selection and the bottom bar first.
- The config is `~/.config/lazydocker/config.yml`; `logs.since` and `commandTemplates` are the useful first edits.
- Lazydocker is for interactive work; scripts and CI should call the Docker CLI directly.
