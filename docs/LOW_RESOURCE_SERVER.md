# SPEKY low-resource server profile for Linux laptops

This profile targets an older Ubuntu/Linux laptop with about 2 GiB of RAM. It is for local development and small personal tests, not a public production deployment.

## Recommended mode: native Linux service + SQLite

For an older laptop, use the native systemd service rather than running Docker Desktop, PostgreSQL, and the API together. The native profile runs one API process and stores data in a local SQLite database. It does not start automatically at boot unless you explicitly enable it.

Configured service limits:

| Resource | Limit |
|---|---:|
| CPU | 20% of one CPU core |
| Memory warning/throttle threshold | 192 MiB |
| Hard memory ceiling | 256 MiB |
| Uvicorn workers | 1 |
| Concurrent connections | 8 |
| Database connections | 2 |
| Password hashing | 1 operation at a time |
| Database | SQLite with WAL |

Password hashing keeps its normal security parameters. The laptop profile serializes hashing operations so two password requests do not cause simultaneous Argon2 memory peaks. This may make bursts of registrations/logins wait, which is preferable to exhausting the laptop's RAM.

These are operating-system limits, not a promise that every request will remain fast. Under heavy load, Linux may throttle the process or stop it if it exceeds the hard memory ceiling. SQLite is suitable here for a small personal test deployment; it is not the recommended database for a busy public messenger.

### Install on Ubuntu

From a checkout of this repository:

```bash
sudo apt update
sudo apt install -y python3 python3-venv
sudo bash scripts/install-linux-laptop.sh
```

The installer creates a restricted `speky` system user, a Python virtual environment with only runtime dependencies, a private database directory, a random JWT secret, and a systemd unit. It does not start or enable the service automatically.

```bash
sudo systemctl start speky
sudo systemctl status speky --no-pager
```

Open the API locally at `http://127.0.0.1:8000/health`. To inspect logs or stop it:

```bash
sudo journalctl -u speky -f
sudo systemctl stop speky
```

To make it start automatically on boot, you must explicitly run `sudo systemctl enable speky`. Do not enable this on a laptop unless you actually want the service running after every reboot.

The installer keeps the database at `/var/lib/speky/speky.db`. Back up that file, and the SQLite `-wal` / `-shm` files only after stopping the service.

## Network access

The service listens on `127.0.0.1` by default, so it is reachable only from the laptop itself. This is intentional for safety. To use it from another device on your home Wi-Fi, change the systemd `ExecStart` host to the laptop's LAN interface (usually `0.0.0.0`), restrict access with the Linux firewall to your trusted LAN, then run `sudo systemctl daemon-reload && sudo systemctl restart speky`. Do not expose port 8000 directly to the public Internet. Public access requires HTTPS, a reverse proxy, firewall rules, secure deployment configuration, and reliable uptime.

If the laptop sleeps, loses power, or disconnects from the network, the service becomes unavailable. A laptop-hosted instance is therefore not a replacement for an always-on central messenger backend.

## Docker alternative

The repository's PostgreSQL Compose profile has lower container limits for machines that already use Docker Engine:

| Component | CPU quota | Memory ceiling |
|---|---:|---:|
| API | 20% | 192 MiB |
| PostgreSQL | 20% | 256 MiB |

This totals 40% of one CPU and 448 MiB of container memory, before Docker daemon and host overhead. On a 2 GiB laptop, the native SQLite/systemd profile is preferred.

## Architecture and optional node

The central SPEKY service should ultimately run on hosted infrastructure for dependable availability. A user's laptop may run a self-hosted test instance or an optional contribution node, but it must not be required for ordinary account sign-in or message delivery.

The separate contribution node is not implemented yet. Future Eco mode requirements:
- Disabled by default; no hidden background work.
- Immediate Pause and Stop controls.
- No more than 10% CPU target, no GPU use, and no sustained AI inference, video transcoding, bulk compression, or disk scans.
- Pause contribution tasks when the owner is actively using the laptop, when on battery, or when resource limits are reached.
- Show actual CPU, memory, network use, task state, and reward history.

The existing API service and the future contribution worker must have separate processes and separate resource limits. A low-resource API setting does not itself implement the contribution node.
