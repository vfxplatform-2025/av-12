# av 12.0.0 (Major v12)

VFX Platform 2025 compatible build package for av.

## Package Information

- **Package Name**: av
- **Version**: 12.0.0
- **Major Version**: 12
- **Repository**: vfxplatform-2025/av-12
- **Description**: Pythonic bindings for FFmpeg

## Build Instructions

```bash
rez-build -i
```

## Package Structure

```
av/
├── 12.0.0/
│   ├── package.py      # Rez package configuration
│   ├── rezbuild.py     # Build script
│   ├── get_source.sh   # Source download script (if applicable)
│   └── README.md       # This file
```

## Installation

When built with `install` target, installs to: `/core/Linux/APPZ/packages/av/12.0.0`

## Version Strategy

This repository contains **Major Version 12** of av. Different major versions are maintained in separate repositories:

- Major v12: `vfxplatform-2025/av-12`

## VFX Platform 2025

This package is part of the VFX Platform 2025 initiative, ensuring compatibility across the VFX industry standard software stack.
