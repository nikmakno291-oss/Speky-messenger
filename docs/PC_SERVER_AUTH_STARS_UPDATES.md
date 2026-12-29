# Speky — PC Server, Sign-in, Stars and Updates

This document records the agreed product behavior and the security boundary between the client prototype and a future production backend.

## 1. Optional PC server

- Speky works as a messenger without a user running a PC server.
- A user may opt in to provide a PC server node; it is never required to sign in or use ordinary messaging.
- The first low-resource host target is Linux/Ubuntu, running as a restricted systemd service independently of the Speky client.
- The owner explicitly starts the service. Auto-start on boot is opt-in. The owner can pause or fully stop the node at any time.
- The UI must show current activity and configurable CPU, memory, and network limits. No hidden workloads.
- The low-resource Linux API profile uses one process, SQLite for small personal tests, and operating-system CPU/memory limits. This is not a high-availability production deployment.
- If the laptop is off, asleep, or offline, that node is unavailable; ordinary Speky use should continue where the central service is available.

## 2. Sign-in on the PC node

The PC node sign-in screen offers two alternative methods:

1. Speky account login and password.
2. QR sign-in, approved by the already signed-in Speky mobile app.

These are alternatives, not consecutive steps. QR approval must be explicit and time-limited. The QR payload must contain only a short-lived, single-use pairing token, never a password or long-lived session token. The backend exchanges the approved token for a node-specific credential, stores it securely, supports revocation, and shows the linked PC in account security settings. Rate-limit attempts and invalidate expired/replayed tokens. Passwords must be hashed with a modern password-hashing algorithm on the backend; never store them in the PC client.

## 3. Stars for voluntary compute contribution

- The maximum planned reward at 100% contribution is 2,000 stars per month.
- The previously discussed illustrative scale is 25% = 200, 50% = 500, 75% = 1,000, 100% = 2,000 stars/month. The final policy should be configurable server-side.
- Accrual is based on verified completed compute work and eligible uptime, not merely leaving the PC switched on.
- Prorate by eligible time/work and the selected contribution limit. Stop accrual while paused, offline, over configured safety limits, or when work is not accepted.
- Show a transparent activity and reward history. Provide an immediate stop control.
- The backend is authoritative for balances and ledger entries. Use unique work/session IDs and idempotent transactions so retries cannot award the same work twice. Never trust a client-submitted balance or amount.

## 4. Version and quiet Easter egg

- Show the installed app version in the app's About/settings area (for example, version 1.0.0).
- A hidden version-tap Easter egg may request a one-time 1,000-star bonus.
- Keep the Easter egg undisclosed in normal UI/help text, as requested. The backend must enforce one award per account, record a unique reward reason, and reject repeat claims across devices/reinstalls.
- A front-end-only prototype must never present a local counter as real account credit. Real stars appear only after the backend confirms the ledger transaction.

## 5. In-app updates and notifications

- The client periodically checks a signed release manifest over HTTPS and also checks when the user opens the app or visits About.
- If a newer compatible version exists, show an in-app notification with version, brief release notes, download size, and an Update action.
- Verify manifest signatures and package hashes before installation. Never execute an update from an unsigned or mismatched package.
- Let the user postpone an update unless it is a critical security update; explain any mandatory update clearly.
- The update service must support staged rollout and rollback. Do not silently install an unverified executable.

## 6. Backend/API work still required

The current repository contains an early backend for accounts and direct messages. The following services are still required before real production functionality can be claimed:
- Account authentication and session management.
- QR pairing: create challenge, approve challenge from signed-in mobile session, exchange challenge for node credential, revoke node.
- Node registration, heartbeat, limits, pause/stop, and contribution reporting.
- Verified work acceptance and an append-only stars ledger.
- One-time Easter egg claim endpoint protected by account-level idempotency.
- Signed release manifest, package hosting, compatibility checks, and update delivery.
- Abuse controls, audit logs, privacy controls, and tests.

## 7. Prototype boundary

The current native client is an early shell. It cannot yet authenticate against the production service or provide all planned PC-node controls. A UI prototype cannot authenticate accounts, scan/approve a real QR pairing, enforce systemd resource limits, verify compute work, award real stars, or securely install application updates. Those require the backend and native clients described above.
