# Speky — Profile Status Details

## Purpose

When someone taps a subscription/status emoji or badge on a user's profile, Speky opens a compact, read-only details sheet explaining what the badge means and how the user obtained the status.

## Entry point

- Show the relevant badge beside the user's name or in the profile.
- Tapping the badge opens the details sheet.
- The sheet identifies the account by its Speky username (for example, `@username`).
- Only statuses verified by Speky's backend may be displayed as official.

## Information shown

### Subscription

For an active Speky Premium or Speky Premium+ subscription, show:
- Subscription name and current status.
- Acquisition method:
  - **Purchased** — purchased by the user; show the actual price paid and currency from the verified transaction record.
  - **Giveaway** — received through a named official giveaway; show the giveaway name and award date.
  - **Gifted** — received as a gift; do not reveal the giver unless both users have chosen to make that visible.
  - **Partner reward** — granted for verified participation in a Speky partner program; show the program name.
- Expiration date, if applicable.

Do not invent or estimate a purchase price. If the verified transaction does not provide a displayable price, omit the price.

### Partner statuses

Show separately from the subscription:
- **Server Partner** — verified participation in Speky's server network.
- **AI Partner** — verified participation in Speky's AI infrastructure/program.

A partner badge does not automatically mean the user owns Premium or Premium+. If a partner reward includes a subscription, show that subscription and its partner-reward source separately.

## Example

**Speky Premium+**

Account: `@username`

**How it was obtained:** Purchased  
**Price paid:** [verified amount and currency]  
**Status:** Active  
**Valid until:** [date]

**Additional status**
- Server Partner — verified participant

## Privacy and safety

- Users can choose whether detailed acquisition information is public; provide a privacy setting to hide details while retaining the badge if desired.
- Never expose payment identifiers, billing addresses, card details, private gift-giver identity, device identifiers, or internal partner metrics.
- Do not display a partner status until participation is verified by the service.
- Partner participation must be voluntary, with clear disclosure of resource use, limits, and a simple opt-out. Never imply that merely installing Speky makes someone a partner.
- Expired, revoked, or unverified statuses must not appear as active.
- The badge and its details are informational, not proof of identity. Account verification remains a separate process.

## Suggested UI copy

- **Purchased:** "You received this subscription by purchasing it."
- **Giveaway:** "You received this subscription in: [giveaway name]."
- **Gifted:** "This subscription was gifted to you."
- **Server Partner:** "This user participates in the Speky server partner program."
- **AI Partner:** "This user participates in the Speky AI partner program."

## Implementation notes

The client should request a public profile-status response from the backend. The backend, not the client, determines entitlement and acquisition source. Return only privacy-approved display fields. Do not trust client-submitted badge names, prices, dates, or partner claims.
