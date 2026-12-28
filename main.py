#!/usr/bin/env python3
"""HEX-M entry point."""
import argparse
from types import SimpleNamespace
import banner, config
from core import architecture
from core.bootstrap import bootstrap
from core.installer import Installer
from core.registry import Registry
from modules import browser, categories, history, search, system_info
from utils import colors, menu


def act(app, action):
    tool = search.pick(app, action)
    if tool:
        browser.perform(app, action, tool)


def configure(app):
    s = app.settings
    while True:
        index = menu.choose([f"{k}: {v}" for k, v in s.items()], "Configuration")
        if index is None:
            return
        key = list(s)[index]
        if isinstance(s[key], bool):
            s[key] = not s[key]
        else:
            value = menu.ask("Items per page (5-50)")
            s[key] = int(value) if value.isdigit() and 5 <= int(value) <= 50 else s[key]
        colors.ENABLED = colors.ENABLED and s["color"]
        config.save_settings(s)


ITEMS = [
    ("Browse All Tools", lambda a: browser.browse(a, a.registry.tools, "All tools")),
    ("Search Tools", search.search),
    ("Categories", categories.categories),
    ("Install Tool", lambda a: act(a, "install")),
    ("Installed Tools", history.installed),
    ("Update Tool", lambda a: act(a, "update")),
    ("Remove Tool", lambda a: act(a, "remove")),
    ("Architecture Information", system_info.architecture),
    ("Dependency Checker", system_info.dependencies),
    ("Installation History", history.show_history),
    ("System Information", system_info.system),
    ("Configuration", configure),
]


def main():
    parser = argparse.ArgumentParser(description="HEX-M tool manager")
    parser.add_argument("--bootstrap", action="store_true")
    parser.add_argument("--validate", action="store_true")
    args = parser.parse_args()
    if args.bootstrap:
        return bootstrap()
    registry = Registry()
    if args.validate:
        errors = registry.validate()
        print("\n".join(errors) or f"OK: {len(registry.tools)} tools")
        raise SystemExit(bool(errors))
    settings = config.load_settings()
    colors.ENABLED = colors.ENABLED and settings["color"]
    arch, env = architecture.detect(), architecture.environment()
    confirm = lambda text: not settings["confirm"] and text.startswith("Install ") or menu.confirm(text)
    app = SimpleNamespace(registry=registry, settings=settings, arch=arch, env=env,
                          installer=Installer(arch, env, config.HOME, confirm=confirm))
    banner.show(arch, env, len(registry.tools))
    try:
        while True:
            for number, (label, _) in enumerate(ITEMS, 1):
                print(f"{colors.paint(f'[{number:02}]', 'red')} {label}")
            print(colors.paint("[00]", "red") + " Exit")
            key = menu.ask()
            if key in ("0", "00"):
                break
            if key.isdigit() and 0 < int(key) <= len(ITEMS):
                try:
                    ITEMS[int(key) - 1][1](app)
                except KeyboardInterrupt:
                    print()
    except (EOFError, KeyboardInterrupt):
        print()


if __name__ == "__main__":
    main()
