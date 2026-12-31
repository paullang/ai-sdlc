---
name: review-security
description: Reviews a product spec for security concerns such as permissions, exposure to outside input, secrets and audit records. Use for every spec, or when review-considerations selects the security review. This reviews requirements in a spec, not code.
---

# Security review

## When this applies

Use this review for every spec. A small internal change may need only a one-line finding.

## Questions to ask the PM

Ask only what the intake, the intent and the draft spec do not already answer.

- Who may perform each action, and who must not?
- What is the worst thing someone could do with a stolen or misused account?
- Does this add a new way in, such as an API, a webhook, a file upload or a public page?
- Which secrets or sensitive data does it handle?

## Starter rules

These rules are a starting point. The owner named below maintains them and should replace them with the team's own policy.

1. State the permission that each action needs. The server enforces it, not only the screen.
2. Start every new role or integration with the least access that works.
3. Keep secrets in the approved secret store, and never in code, logs or specs.
4. Record who did what, and when, for every sensitive action.
5. Treat all input from outside the company as untrusted.

## What to flag in the spec, and who to consult

| Flag this | Consult |
| --- | --- |
| A new entry point, or a change to sign-in or permissions | Security lead |
| An action with no stated permission | Security lead |
| Bulk export or administrator access to sensitive data | Security lead and privacy lead |

## Ownership

- **Owner:** Security lead (placeholder role)
- **Source of truth:** `<link to the security policy>`. Reference the policy, and do not copy it here.
- **Last reviewed:** Not yet reviewed by an owner
