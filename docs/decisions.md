# Open Questions and Decisions

## Open questions

- What is the definitive BB Relay API contract (endpoints, auth, payloads)?
- What is the log/event source (file, socket, API stream)?
- Is touchscreen support required for the first release?
- What packaging/distribution method is preferred?
- Is offline mode required beyond cached status?

## Decisions (resolved)

- Python + Kivy is the UI stack
- Use a separate adapter layer between UI and backend
