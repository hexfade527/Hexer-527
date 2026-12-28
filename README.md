# HEX-M v1.0.0

Menu-driven tool manager for Termux and Debian PRoot. 818 catalog entries in 30 categories:
684 Termux packages, 102 PyPI projects and 32 Git repositories.

## Install (Termux)

Run `termux-setup-storage` once, download HEX-M.zip, then:

    pkg install -y unzip && unzip ~/storage/downloads/HEX-M.zip -d ~
    bash ~/HEX-M/install.sh

Debian PRoot: unzip, then `bash install.sh` as the PRoot root user.
Later, start it with `hexm`. Add `~/.hex-m/bin` to PATH for pip and Git tools.

If you host this yourself, publish the zip with its SHA-256 over HTTPS and have users check it
before running anything. `SHA256SUMS` detects damaged or edited files; it does not prove who made them.
Delete or regenerate it after changing the code or registry.

## What the metadata means

- Termux entries are read from the official `termux/termux-packages` build recipes
  (description, license, dependencies, excluded architectures). Not every one was installed.
- PyPI entries come from the PyPI API. Termux support is **unverified**; native code may fail to build.
- Git entries were checked with `git ls-remote`. Those without an entry script are cloned only.
- On Debian, a Termux entry is installed with apt only if the package exists, and you are asked to
  confirm when its homepage differs.

## Testing status

    python -m unittest discover -s tests
    python main.py --validate

Unit tests simulate the ARM and package-manager cases. A real pip and Git install, update and removal
were run on x86_64 Ubuntu. **Nothing has been run on ARMv7, AArch64, Termux or a PRoot yet.**

## Deliberately left out

Password crackers, login brute-forcers, content/subdomain brute-forcers, exploitation frameworks
and tunnelling meant to evade detection. Use scanners only on systems you are authorized to test.
Lab entries are intentionally vulnerable: run them on an isolated, local network only.

## Regenerate the catalog

Edit `tools/catalog.py`, get the termux-packages source, then:

    git clone --depth 1 https://github.com/termux/termux-packages
    python tools/build_registry.py termux-packages

## Known limits

- Rollback removes packages added during the failed attempt; it cannot undo a package's own scripts
  or upgrades to packages you already had.
- Git updates follow the default branch; pip installs take the latest release.
- Data lives in `~/.hex-m` (state, history, venvs, repositories).
