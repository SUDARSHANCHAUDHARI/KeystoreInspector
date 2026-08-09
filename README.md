<h1 align="center">KeystoreInspector</h1>

<p align="center">Reads SHA-1 / SHA-256 / MD5 fingerprints (and validity) from a Java keystore via keytool — the values you paste…</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/platform-macOS-000000?logo=apple" alt="macOS">
  <img src="https://img.shields.io/badge/version-1.0-6f42c1" alt="Version 1.0">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license">
</p>

Reads SHA-1 / SHA-256 / MD5 fingerprints (and validity) from a Java keystore via keytool — the values you paste into Firebase / Google Sign-In / Play App Signing. Stdlib only. The keystore password is never passed on the command line (that would be visible to `ps`). It is read from the KEYSTORE_PASSWORD environment variable, or prompted securely, and piped to keytool over stdin. The debug keystore uses its well-known public password automatically.

## Screenshot

<!-- Add a screenshot at docs/screenshot.png, then uncomment:
<p align="center"><img src="docs/screenshot.png" alt="KeystoreInspector screenshot" width="640"></p>
-->
_Screenshot coming soon._

## Installation

Clone the private repository, then run the documented commands from its root. Install any dependencies listed under Requirements.

```bash
git clone https://github.com/SUDARSHANCHAUDHARI/KeystoreInspector.git
cd KeystoreInspector
```

## Usage

```bash
python3 keystore_inspector.py --debug                    # ~/.android/debug.keystore
KEYSTORE_PASSWORD=… python3 keystore_inspector.py app.jks --alias upload
python3 keystore_inspector.py app.jks --alias upload     # prompts for the password
python3 keystore_inspector.py --about
```

## Requirements

- Java (`keytool`, ships with the JDK)

## Tools catalog

Part of the private [SudarshanTechLabs Tools Catalog](https://github.com/SUDARSHANCHAUDHARI/ToolsCatalog), which tracks related utilities and portfolio readiness.

## About

**KeystoreInspector** v1.0 — part of the SudarshanTechLabs Tools collection.

Author: Sudarshan Chaudhari · Company: SudarshanTechLabs  
© 2026 SudarshanTechLabs. All rights reserved.  
[sunny.sudarshan@gmail.com](mailto:sunny.sudarshan@gmail.com)

Licensed under the [MIT License](LICENSE).
