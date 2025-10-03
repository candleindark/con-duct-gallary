# Troubleshooting Guide

Common issues and solutions for the duct + DataLad run gallery.

## Installation Issues

### duct not found

**Symptom**: `command not found: duct`

**Solutions**:

1. **Verify installation**:
   ```bash
   pip show con-duct
   ```
   If not installed: `pip install con-duct`

2. **Check PATH**:
   ```bash
   pip show con-duct | grep Location
   # Note the path, ensure it's in your PATH
   ```

3. **Use full path**:
   ```bash
   python -m duct --help
   ```

4. **Reinstall**:
   ```bash
   pip uninstall con-duct
   pip install con-duct
   ```

### DataLad not found

**Symptom**: `command not found: datalad`

**Solutions**:

1. **Verify installation**:
   ```bash
   pip show datalad
   ```

2. **Install DataLad**:
   ```bash
   pip install datalad
   ```

3. **Check dependencies**:
   ```bash
   datalad wtf
   # Shows system info and missing dependencies
   ```

### git-annex not found

**Symptom**: `git-annex is not available`

**Platform-specific solutions**:

**Linux (Debian/Ubuntu)**:
```bash
sudo apt-get update
sudo apt-get install git-annex
```

**Linux (Fedora/RedHat)**:
```bash
sudo dnf install git-annex
```

**macOS**:
```bash
brew install git-annex
```

**Windows**:
- Use WSL2 and follow Linux instructions
- Or download standalone: https://git-annex.branchable.com/install/Windows/

**Verify**:
```bash
git annex version
```

## Execution Issues

### Permission denied

**Symptom**: `Permission denied: 'script.py'`

**Solutions**:

1. **Make script executable**:
   ```bash
   chmod +x script.py
   ```

2. **Run with interpreter**:
   ```bash
   duct datalad run -m "..." python script.py  # Not ./script.py
   ```

### Command not found in datalad run

**Symptom**: `/bin/sh: command: not found` when using `datalad run`

**Solutions**:

1. **Use full path to command**:
   ```bash
   datalad run -m "..." /usr/bin/python3 script.py
   ```

2. **Or use bash**:
   ```bash
   datalad run -m "..." bash -c "python script.py"
   ```

3. **Check environment**:
   ```bash
   which python
   echo $PATH
   ```

### No space left on device

**Symptom**: `OSError: [Errno 28] No space left on device`

**Solutions**:

1. **Check disk space**:
   ```bash
   df -h .
   ```

2. **Clean duct logs**:
   ```bash
   rm -rf .duct/logs/
   ```

3. **Clean DataLad cache**:
   ```bash
   git annex unused
   git annex dropunused all
   ```

4. **Move to larger filesystem**:
   ```bash
   mv dataset /path/to/larger/disk/
   ```

## DataLad Issues

### Dataset not found

**Symptom**: `No DataLad dataset found at ...`

**Solution**:
```bash
# Initialize dataset first
datalad create -c text2git .

# Or if already created
datalad install /path/to/dataset
```

### Nothing to save

**Symptom**: `nothing to save`

**Reasons**:
1. Command produced no outputs
2. Outputs identical to existing files
3. Outputs not in declared `-o` paths

**Solutions**:

1. **Check command succeeded**:
   ```bash
   echo $?  # Should be 0
   ```

2. **Verify outputs created**:
   ```bash
   ls -la output.txt
   ```

3. **Use correct output paths**:
   ```bash
   datalad run -m "..." -o actual/output/path.txt python script.py
   ```

4. **Check if files changed**:
   ```bash
   git status  # See what's uncommitted
   ```

### Unlock failed

**Symptom**: `cannot unlock annexed file`

**Solution**:
```bash
# Use text2git configuration for text files
datalad create -c text2git my-dataset

# Or unlock manually
git annex unlock file.txt
```

## Duct Issues

### No logs created

**Symptom**: `.duct/logs/` directory empty

**Solutions**:

1. **Check command succeeded**:
   ```bash
   duct python -c "import sys; sys.exit(1)"
   # If it fails too quickly, logs may be deleted (see --fail-time)
   ```

2. **Use --fail-time 0**:
   ```bash
   duct --fail-time 0 python script.py
   # Keeps logs even for quick failures
   ```

3. **Check output prefix**:
   ```bash
   duct --output-prefix test- python script.py
   ls test-*
   ```

### Logs in unexpected location

**Symptom**: Can't find `.duct/logs/`

**Solution**:

1. **Check current directory**:
   ```bash
   pwd  # Logs are in current working directory
   ```

2. **Use absolute path**:
   ```bash
   duct --output-prefix /full/path/to/logs/run- python script.py
   ```

3. **Check --output-prefix**:
   ```bash
   # Default is .duct/logs/{datetime_filesafe}-{pid}_
   ls .duct/logs/
   ```

### Memory stats show None

**Symptom**: `Memory Peak Usage (RSS): None`

**Reasons**:
1. Command ran too quickly (no samples collected)
2. Sampling interval too large
3. Process tracking issue

**Solutions**:

1. **Reduce sample interval**:
   ```bash
   duct --sample-interval 0.1 python quick_script.py
   ```

2. **Make command run longer** (for testing):
   ```bash
   python -c "import time; time.sleep(1); print('done')"
   ```

3. **Check process hierarchy**:
   ```bash
   duct --log-level DEBUG python script.py
   # Shows process tracking details
   ```

## Integration Issues

### duct and datalad conflict

**Symptom**: Strange errors when running `duct datalad run`

**Solutions**:

1. **Verify both installed**:
   ```bash
   duct --version
   datalad --version
   ```

2. **Use explicit paths**:
   ```bash
   $(which duct) $(which datalad) run -m "..." python script.py
   ```

3. **Check for wrapper conflicts**:
   ```bash
   type duct
   type datalad
   # Should show: ... is /path/to/bin/duct
   ```

### datalad run doesn't record resources

**Expected behavior**: `datalad run` doesn't record resources - that's duct's job.

**Correct usage**:
```bash
# duct wraps datalad run
duct datalad run -m "..." python script.py

# Not:
datalad run -m "..." duct python script.py  # Wrong order!
```

## Platform-Specific Issues

### macOS: git-annex crashes

**Symptom**: `git-annex: ... Illegal instruction`

**Solution**: Install via Homebrew (includes correct binaries):
```bash
brew install git-annex
```

### Windows/WSL: Path issues

**Symptom**: Windows paths don't work (`C:\...`)

**Solution**: Use WSL paths:
```bash
# Not: C:\Users\name\dataset
# Use: /mnt/c/Users/name/dataset

# Or work entirely in WSL home
cd ~
```

### Linux: Old git-annex

**Symptom**: `git-annex version` shows < 8.0

**Solution**: Install from NeuroDebian:
```bash
# Add NeuroDebian repository
wget -O- http://neuro.debian.net/lists/$(lsb_release -cs).us-ca.full | sudo tee /etc/apt/sources.list.d/neurodebian.sources.list
sudo apt-key adv --recv-keys --keyserver hkps://keyserver.ubuntu.com 0xA5D32F012649A5A9

# Update and install
sudo apt-get update
sudo apt-get install git-annex
```

## Performance Issues

### Duct adds too much overhead

**Symptom**: Command runs much slower with duct

**Solutions**:

1. **Increase sample interval**:
   ```bash
   duct --sample-interval 2.0 python script.py
   ```

2. **Reduce recorded data**:
   ```bash
   duct --record-types processes-samples python script.py
   ```

3. **Disable reporting during execution**:
   ```bash
   duct --report-interval 999999 python script.py
   ```

### Dataset too large

**Symptom**: Operations very slow, dataset huge

**Solutions**:

1. **Check dataset size**:
   ```bash
   du -sh .
   du -sh .git
   ```

2. **Use git-annex for large files**:
   ```bash
   # Don't use text2git for datasets with large files
   datalad create my-dataset  # Default handles large files
   ```

3. **Drop unused content**:
   ```bash
   git annex unused
   git annex dropunused all
   ```

## Debugging Strategies

### Enable verbose logging

```bash
# Duct debugging
duct --log-level DEBUG python script.py 2> duct-debug.log

# DataLad debugging
datalad -l DEBUG run -m "..." python script.py 2> datalad-debug.log
```

### Run components separately

```bash
# Test command alone
python script.py

# Test with duct only
duct python script.py

# Test with datalad run only
datalad run -m "test" python script.py

# Test combined
duct datalad run -m "test" python script.py
```

### Check versions

```bash
duct --version
datalad --version
git annex version
python --version
git --version
```

### Minimal reproduction

Create minimal test case:

```bash
# Minimal dataset
mkdir test && cd test
datalad create -c text2git .

# Minimal command
echo "print('test')" > script.py

# Minimal run
duct --sample-interval 0.5 \
  datalad run -m "test" \
  python script.py

# Check results
git log --oneline
ls .duct/logs/
```

## Getting Help

### Check documentation

- [Duct README](https://github.com/con/duct)
- [DataLad Handbook](http://handbook.datalad.org/)
- This gallery's [Installation Guide](installation.md)

### System information

Collect info for bug reports:

```bash
# System info
datalad wtf

# Duct info
duct --version
pip show con-duct

# Environment
python --version
git --version
git annex version
```

### File issues

- Duct issues: https://github.com/con/duct/issues
- DataLad issues: https://github.com/datalad/datalad/issues
- Gallery issues: [this repository's issue tracker]

### Community

- DataLad Gitter: https://gitter.im/datalad/datalad
- DataLad Matrix: https://matrix.to/#/#datalad:matrix.org

## Still Stuck?

1. Check if your issue matches any above
2. Try the minimal reproduction
3. Collect system information (`datalad wtf`)
4. Search existing issues
5. File a new issue with:
   - What you tried to do
   - What you expected
   - What happened instead
   - System information
   - Minimal reproduction steps

Most issues are due to:
- Missing dependencies (git-annex)
- Incorrect command order (duct before datalad)
- Path issues (WSL, relative vs absolute)
- Version incompatibilities

Start with installation verification, then move to debugging specific issues.
