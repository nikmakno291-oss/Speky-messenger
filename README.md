# SPEKY Messenger

SPEKY is an open-source messenger project. The repository is public and the source code is available to read, fork, and build.

## Source code

- **Personal web client:** served by the backend at `/`; account registration, login, user search, direct chats, message history, and live message updates.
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

This repository is under active development. The backend contains initial real API endpoints for accounts and direct messages. The personal web client uses those endpoints. The native Rust client is still an early shell and is not yet connected to them. Group chats, calls, QR sign-in, end-to-end encryption, production deployment, and release-ready installers/APKs are not complete.

Do not treat the old HTML demo or the current native shell as a finished messenger. Build artifacts are published only after the corresponding CI jobs pass.

## Personal web client

After installing and starting the Linux server, open `http://127.0.0.1:8000/` on the same laptop. Create an account and sign in. The website and API use the same origin; no separate frontend server or external JavaScript CDN is required.

The default Linux service listens only on localhost. It is not a public website and is not reachable from the Internet.

## Build the native Windows client

Install the stable Rust toolchain, then run:

```powershell
cd clients/speky
cargo build --release
```

The executable is produced at `clients/speky/target/release/speky-pc.exe` when the build succeeds.

## Backend and storage

See [backend/requirements.txt](backend/requirements.txt), [docker-compose.yml](docker-compose.yml), and [.env.example](.env.example). Copy `.env.example` to `.env`, replace the example secrets, and never commit `.env`.

For an older Ubuntu/Linux laptop, use the native SQLite + systemd profile in [the low-resource Linux guide](docs/LOW_RESOURCE_SERVER.md). Message bodies are transparently stored using the versioned SPEKY Compact Zstandard format; the API and website still read and send ordinary text. See [the compression design](docs/COMPRESSION.md).

## Project specifications

- [Optional PC server, sign-in, stars and updates](docs/PC_SERVER_AUTH_STARS_UPDATES.md)
- [Low-resource Linux server profile](docs/LOW_RESOURCE_SERVER.md)
- [SPEKY Compact storage design](docs/COMPRESSION.md)
- [Profile subscription and partner badge details](docs/PROFILE_STATUS_DETAILS.md)
- [Original SPEKY call tones](docs/CALL_SOUNDS.md)
