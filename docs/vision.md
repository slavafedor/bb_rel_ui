# Vision

## Purpose

Deliver a clear, responsive UI for monitoring and controlling BB Relay operations. The UI should make it easy to see real-time state, change settings safely, and diagnose issues without needing CLI tools.

## Target users

- Operators monitoring relay status
- Engineers configuring relay behavior
- Field techs troubleshooting on-site

## UX principles

- Status first: make state visible within 5 seconds of launch
- Safety by design: confirm high-impact actions and show active safeguards
- Minimal cognitive load: simple navigation and readable labels
- Reliability: recover cleanly from disconnects

## Success criteria

- Operator can identify relay state and last change in under 10 seconds
- Configuration edits are validated before applying
- Logs/errors are visible in-app without external tools
- Runs on Linux, Windows, and macOS with consistent UX

## Out of scope (initial release)

- Multi-user role management
- Complex analytics or reporting
- Cloud-only deployments
