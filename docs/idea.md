# BB Relay UI

## Overview

BB Relay UI is a python, Kivy-based interface designed to manage and monitor BB Relay operations. It provides users with an intuitive way to interact with the relay system, configure settings, and view real-time relay's states. Hardware Relay module connected to the system via USB/Serial interface or via BB Hub services.

We already have similar project based on Kivy called BB UI. You can find the documentation for that [here](../../bb_ui/README.md) and its `doc/` folder. The documentation there will help you get started with Kivy and give you an idea of how to structure this project.

## Main directions for development

- Base the UI on the existing BB UI project.
- Create screens for:
  - Viewing relay status
  - Configuring relay settings
  - Monitoring relay operations in real-time
- Implement backend logic to interact with BB Relay services.
- Ensure cross-platform compatibility (Windows, Linux, macOS).
- logging and error handling:
  - Implement logging for user actions and system events.
  - Provide error handling and user feedback for common issues.
  - show logs in the UI for user reference.
