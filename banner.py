"""Banner and shell-style prompt."""
import getpass, os
from config import VERSION
from utils.colors import paint

ART = r"""
██╗  ██╗███████╗██╗  ██╗      ███╗   ███╗
██║  ██║██╔════╝╚██╗██╔╝      ████╗ ████║
███████║█████╗   ╚███╔╝       ██╔████╔██║
██╔══██║██╔══╝   ██╔██╗       ██║╚██╔╝██║
██║  ██║███████╗██╔╝ ██╗      ██║ ╚═╝ ██║
╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝      ╚═╝     ╚═╝
"""


def real_root():
    """uid 0 and not traced: PRoot fakes root by tracing the process."""
    if not hasattr(os, "geteuid") or os.geteuid() != 0:
        return False
    try:
        with open("/proc/self/status") as fh:
            return any(l.split() == ["TracerPid:", "0"] for l in fh)
    except OSError:
        return False


def prompt():
    root = real_root()
    try:
        user = "root" if root else getpass.getuser().replace("root", "proot")
    except (KeyError, OSError):
        user = "user"
    return paint(f"{user}@hex-m:~{'#' if root else '$'} ", "red", "bold")


def show(arch, env, count):
    print(paint(ART, "red", "bold"))
    print(paint(f"HEX-M v{VERSION}\nMODULAR TERMUX TOOL MANAGER", "bold"))
    print(paint(f"{env} | {arch.userspace} ({arch.bits}-bit) | {count} tools\n", "dim"))
