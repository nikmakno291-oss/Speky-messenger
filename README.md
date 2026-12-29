# SPEKY Messenger

SPEKY is an open-source messenger project. The repository is public and the source code is available to read, fork, and build.

## Source code

- **Native client (Rust + Slint):** [clients/speky](clients/speky)
  - Windows 10/11 desktop target
  - Android native target
- **Backend API (FastAPI + SQLAlchemy):** [backend](backend)
  - Account registration and login
  - User search
  - Direct conversations and message history
  - WebSocket message notifications
- **Android legacy prototype:** [android](android) — WebView-based prototype; not the production client.
- **Old visual demo:** [prototype/index.html](prototype/index.html) — archived concept only. It is not the messenger and must not be used as proof of working accounts or network messaging.

## Current development status

This repository is under active development. The backend contains initial real API endpoints for accounts and direct messages, but the native Rust client is still an early shell and is not yet connected to those endpoints. Group chats, calls, QR sign-in, end-to-end encryption, production deployment, and release-ready installers/APKs are not complete.

Do not treat the HTML demo or the current native shell as a finished messenger. Build artifacts are published only after the corresponding CI jobs pass.

## Build the native Windows client

Install the stable Rust toolchain, then run:

```powershell
cd clients/speky
cargo build --release
```

The executable is produced at `clients/speky/target/release/speky-pc.exe` when the build succeeds.

## Backend development

See [backend/requirements.txt](backend/requirements.txt), [docker-compose.yml](docker-compose.yml), and [.env.example](.env.example). Copy `.env.example` to `.env`, replace the example secrets, and never commit `.env`.

The local Compose stack has conservative CPU and memory caps for development. See [the low-resource server profile](docs/LOW_RESOURCE_SERVER.md). The central production backend is intended to run on hosted infrastructure, not on a user's everyday PC.

## Project specifications

- [Optional PC server, sign-in, stars and in-app updates](docs/PC_SERVER_AUTH_STARS_UPDATES.md)
- [Low-resource server profile](docs/LOW_RESOURCE_SERVER.md)
- [Profile subscription and partner badge details](docs/PROFILE_STATUS_DETAILS.md)
- [Original SPEKY call tones](docs/CALL_SOUNDS.md)
