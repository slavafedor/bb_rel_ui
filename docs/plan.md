# Project Plan

## Phase 0: Scaffold (done)

- Create initial Kivy app skeleton
- Establish documentation set

## Phase 1: Core UI structure

- Define screen map and navigation shell
- Implement Status screen (read-only)
- Implement Config screen (read-only)
- Implement Logs screen (read-only)

## Phase 2: Backend integration

- Define API contract for relay status and settings
- Implement backend adapter(s)
- Wire read-only data to Status and Logs screens

## Phase 3: Controlled actions

- Validate and apply config changes
- Add confirmation and rollback flows
- Add connection state and retry handling

## Phase 4: Quality and packaging

- Add error reporting and diagnostics UI
- Improve responsiveness and performance
- Package for target OS (method TBD)

## Planning notes

- Align with BB Relay backend team on API contract early
- Reuse patterns from `bb_ui` where possible
