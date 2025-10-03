# Installation Guide

This guide covers installation of both **duct** and **DataLad** for the gallery examples.

## Prerequisites

- Python 3.10 or higher
- Git 2.0 or higher
- Internet connection for downloads

## Quick Install (Linux/macOS)

```bash
# Install duct
pip install con-duct

# Install DataLad
pip install datalad

# Verify installations
duct --version
datalad --version
git annex version
```

## Detailed Installation

### 1. Install duct

Duct is a Python package available via PyPI:

```bash
pip install con-duct
```

**With extras** (for log analysis tools):
```bash
pip install con-duct[all]
```

**Verify installation**:
```bash
duct --version
# Should output: duct X.X.X
```

**Test basic functionality**:
```bash
duct python3 -c "print('Hello from duct!')"
```

### 2. Install git-annex

DataLad requires git-annex as a core dependency.

#### Linux (Debian/Ubuntu)

```bash
sudo apt-get update
sudo apt-get install git-annex
```

#### Linux (Fedora/RedHat)

```bash
sudo dnf install git-annex
```

#### macOS

Using Homebrew:
```bash
brew install git-annex
```

#### Windows

**Recommended**: Use WSL2 (Windows Subsystem for Linux) and follow Linux instructions.

Alternatively, use the [standalone build](https://git-annex.branchable.com/install/Windows/).

**Verify installation**:
```bash
git annex version
# Should output version information
```

### 3. Install DataLad

Install DataLad via pip:

```bash
pip install datalad
```

**Verify installation**:
```bash
datalad --version
# Should output: datalad X.X.X
```

**Test basic functionality**:
```bash
datalad wtf
# Outputs: WTF (What's The Fuss) - system information
```

### 4. Configure git (if needed)

DataLad uses git for version control. Configure your identity:

```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

## Platform-Specific Notes

### macOS

- Xcode Command Line Tools required: `xcode-select --install`
- Python 3.10+ available via Homebrew: `brew install python@3.10`
- Git-annex available via Homebrew (see above)

### Linux

- Most distributions include recent Python and git
- git-annex available via package managers
- On older distributions, may need to install from [NeuroDebian](http://neuro.debian.net/)

### Windows (WSL2)

**Recommended setup**:

1. Install WSL2: [Microsoft's WSL2 Guide](https://learn.microsoft.com/en-us/windows/wsl/install)
2. Choose Ubuntu 22.04 LTS or newer
3. Follow Linux installation instructions above

**Why WSL2?**
- Full git-annex compatibility
- Native Unix tools
- Better DataLad performance

## Version Requirements

| Tool | Minimum Version | Recommended | Notes |
|------|----------------|-------------|-------|
| Python | 3.10 | 3.11+ | Pattern matching, type hints |
| duct | 0.8.0 | Latest | Resource monitoring features |
| DataLad | 0.18.0 | Latest | Modern datalad run features |
| git-annex | 8.0 | Latest | Required by DataLad |
| git | 2.0 | 2.30+ | Version control |

## Checking Versions

```bash
# Python version
python3 --version

# Duct version
duct --version

# DataLad version
datalad --version

# git-annex version
git annex version

# git version
git --version
```

## Virtual Environments (Recommended)

Use a virtual environment to isolate gallery dependencies:

```bash
# Create virtual environment
python3 -m venv gallery-env

# Activate it
source gallery-env/bin/activate  # Linux/macOS
# or
gallery-env\Scripts\activate  # Windows

# Install packages
pip install con-duct datalad

# When done
deactivate
```

## Troubleshooting Installation

### duct not found

```bash
# Check pip installation location
pip show con-duct

# Ensure pip bin directory is in PATH
echo $PATH | grep -o '[^:]*bin[^:]*' | head -5
```

### DataLad ImportError

```bash
# Reinstall with dependencies
pip install --upgrade --force-reinstall datalad
```

### git-annex not found

```bash
# Check installation
which git-annex

# On macOS, ensure /usr/local/bin in PATH
echo $PATH | grep /usr/local/bin
```

### Permission errors

```bash
# Install to user directory
pip install --user con-duct datalad

# Or use virtual environment (recommended)
```

## Post-Installation Verification

Run this complete verification:

```bash
# 1. Create test directory
mkdir -p ~/duct-test && cd ~/duct-test

# 2. Create DataLad dataset
datalad create -c text2git test-dataset
cd test-dataset

# 3. Create simple script
echo 'print("Hello!")' > script.py

# 4. Run with duct monitoring
duct --sample-interval 0.5 --report-interval 1 \
  datalad run -m "Test run" \
  python script.py

# 5. Check results
git log --oneline  # Should show run record
ls .duct/logs/     # Should show duct logs

# 6. Cleanup
cd ~ && rm -rf ~/duct-test
```

If all steps succeed, you're ready to use the gallery examples!

## Next Steps

- Read [DataLad Run Primer](datalad-run-primer.md) to understand `datalad run`
- Read [Duct Options Reference](duct-options.md) to understand monitoring options
- Try [Example 01: basic-script](../examples/01-basic-script/) to get started

## Additional Resources

- [Duct Documentation](https://github.com/con/duct)
- [DataLad Handbook](http://handbook.datalad.org/)
- [git-annex Walkthrough](https://git-annex.branchable.com/walkthrough/)
- [Troubleshooting Guide](troubleshooting.md)
