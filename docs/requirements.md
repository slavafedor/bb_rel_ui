# Requirements

## Functional

- Display relay status in real time (online/offline, active channel, last change)
- Configure relay settings with validation and safe apply/revert
- Show relay events and system logs inside the UI
- Provide clear error states and recovery actions when services are unavailable
- Support multiple screens: status, configuration, live monitor, logs

## Non-functional

- Startup time under 5 seconds on target hardware
- UI updates should feel real time (< 500 ms for state refresh)
- Offline-safe: cached last known state and clear reconnect messaging
- Cross-platform support (Linux, Windows, macOS)
- Maintainable: clear module boundaries for UI vs. backend adapters

## Dependencies

- BB Relay backend service/API (contract and endpoints TBD)
- Logging/event stream source (file, socket, or API; TBD)
- Local `bb_api` Python package for hardware communication (`../bb_api/python`)
