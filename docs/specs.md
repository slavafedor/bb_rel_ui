# HW/SW Specs

## Hardware targets

- Minimum dev hardware: 2-core CPU, 0.5 GB RAM (Raspberry Pi 3 class, or RPi Zero 2 W)
- Recommended: 4-core CPU, 1 GB RAM (Raspberry Pi 4 class or better)
- Display: 480x320 minimum, 1920x1080 recommended
- Input: keyboard/mouse or touchscreen
- Network: USB, Ethernet or Wi-Fi for backend connectivity

## Software targets

- OS: Linux (primary), Windows, macOS
- Python: 3.10+ (recommended 3.11)
- UI framework: Kivy 2.3.0

## Deployment expectations

- Local desktop app first
- Optional packaging later (PyInstaller or similar; TBD)
- Auto-start on boot via systemd service (Linux)
- Cross-platform installers (Linux, Windows first, Android/iOS secondary)

## Integration surface (TBD)

- Relay status endpoint(s)
- Settings apply endpoint(s)
- Event/log stream source
