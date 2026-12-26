# SPEKY call sounds

The prototype now includes original SPEKY-generated call tones (not copied from Skype).

## Event API

The shared web UI exposes `window.SpekyCallSounds`:

- `incoming()` — repeat the incoming-call melody.
- `outgoing()` — repeat the outgoing-call melody.
- `answered()` — stop ringing when the call is answered.
- `ended()` — stop ringing when the call ends.
- `stop()` — stop any active call tone.

The voice/video call buttons currently demonstrate the outgoing tone and stop it after 20 seconds. They do not place a real call: account, signaling, and call-server integration are still required.

## Platform notes

- Android WebView and desktop browsers require audio playback to be unlocked by a user gesture in some situations. The app should request/enable audio after the user interacts with SPEKY.
- The production call service must invoke `incoming()` when an incoming call event arrives, `outgoing()` while waiting for the recipient, and stop the tone on answer, reject, cancel, timeout, or hang-up.
- Add a user-facing sound toggle and respect system mute / notification settings before production release.


## Original retro-style sound set

The prototype now exposes five original WebAudio tones through `window.SpekyCallSounds`:

- `incoming()` — repeating electronic incoming-call motif.
- `outgoing()` — repeating ascending outgoing-call motif.
- `answered()` — short connection confirmation.
- `ended()` — descending call-ended cue.
- `message()` — short two-note message notification.
- `stop()` — stops active playback.

These are newly synthesized SPEKY sounds, not copied Skype recordings. They are currently client-side demo sounds; the real call backend and notification system must invoke the matching methods on authenticated call/message events. Browser audio may require a prior user gesture.
