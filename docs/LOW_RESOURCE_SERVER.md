# SPEKY low-resource server profile

This document separates the central messenger service from the optional PC contribution node.

## 1. The user's PC must not be required

The central SPEKY API and database belong on hosted infrastructure (a VPS or managed hosting), not on an ordinary user's desktop. The Windows and Android apps connect as clients. Closing the client or shutting down a user's PC must not take the main messenger offline.

The optional PC node is a separate, voluntary feature. It must not be required for registration, sign-in, message delivery, or message history.

## 2. Local development resource caps

The repository's Docker Compose profile is deliberately small:

| Component | CPU quota | Memory limit | Other limits |
|---|---:|---:|---|
| API | 0.40 CPU | 384 MiB | One Uvicorn worker |
| PostgreSQL | 0.40 CPU | 512 MiB | 30 DB connections; 64 MiB shared buffers |

The two containers therefore have a combined configured ceiling of 0.80 CPU and 896 MiB of container memory. Docker Desktop, its Linux VM, Windows, and other running applications use additional resources outside these container limits.

These are ceilings, not reservations or performance guarantees. Under load, the containers are throttled or may run out of memory rather than taking unlimited host resources. Increase limits only after measuring actual demand. For production, choose limits based on the host's available resources and expected concurrent users; do not blindly copy development limits.

The API uses one worker and a small SQLAlchemy connection pool (normally four connections, with at most two overflow connections). PostgreSQL uses conservative memory settings for a small development instance.

## 3. Optional PC node: required Eco-mode behavior

The PC node is not implemented yet. The following are acceptance criteria for its future Windows service; they must not be represented in the UI as already working until the service and tests exist.

- Disabled by default. No automatic start unless the owner explicitly enables it.
- A visible Pause button and a separate Stop control. Pause must stop accepting new contribution work immediately.
- Eco mode is the default when the owner enables the node: target no more than 10% CPU usage, a 256 MiB process-memory ceiling, and no GPU work.
- No AI-model inference, video transcoding, bulk compression, disk scans, or other sustained heavy jobs in Eco mode.
- Do not use tight polling loops. Wait on work notifications and use bounded backoff when disconnected.
- Heavy contribution work pauses while the owner is actively using the PC, while the device is on battery, or when resource limits are reached. Normal messenger client traffic is separate and must keep working.
- The owner can set lower limits. The service must never silently raise or bypass the configured limits.
- Show measured CPU, memory, network use, current task, and pause state. Do not claim a contribution task is running when the node is idle.
- No hidden storage of personal files and no background use of the PC outside the enabled contribution mode.

## 4. Verification

Before shipping the PC node, add Windows tests for: default-disabled startup, immediate pause/stop, CPU and memory enforcement, battery/active-use pause behavior, bounded reconnect backoff, and accurate resource reporting.

The current changes only constrain the local Docker development stack and reduce the backend's database connection-pool size. They do not implement the optional PC node or prove a production resource profile. Runtime measurements still need to be collected on the target Windows PC.
