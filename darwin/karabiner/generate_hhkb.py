#!/usr/bin/env python3
"""Generate the HHKB-compatible Karabiner rule for the built-in MacBook keyboard."""

import json
from pathlib import Path

path = Path.home() / ".config/karabiner/assets/complex_modifications/hhkb.json"
path.parent.mkdir(parents=True, exist_ok=True)

device = {
    "type": "device_if",
    "identifiers": [{"is_built_in_keyboard": True}]
}

rules = []


def rule(src, dst, conditions=None, extra=None):
    rules.append({
        "type": "basic",
        "from": {
            "key_code": src,
            "modifiers": {"optional": ["any"]}
        },
        "to": dst,
        "conditions": [device] + (conditions or []),
        **(extra or {})
    })


# HHKB Control
rule("caps_lock", [{"key_code": "left_control"}])

# Command: tap for Esc, hold for Command
rule("left_command", [{"key_code": "left_command"}],
     extra={"to_if_alone": [{"key_code": "escape"}]})

# HHKB function layer
mapping = {
    "open_bracket": "up_arrow",
    "slash": "down_arrow",
    "semicolon": "left_arrow",
    "quote": "right_arrow",
    "k": "home",
    "l": "page_up",
    "comma": "end",
    "period": "page_down",
    "backslash": "insert",
    "i": "print_screen",
    "o": "scroll_lock",
    "p": "pause",
    "tab": "caps_lock",
    "grave_accent_and_tilde": "delete_forward"
}

media = {
    "a": "volume_decrement",
    "s": "volume_increment",
    "d": "mute",
    "f": "eject"
}

for ctrl in ("left_control", "right_control"):
    layer = "hhkb_" + ctrl

    rule(ctrl, [{"set_variable": {
        "name": layer, "value": 1
    }}], extra={
        "to_after_key_up": [{"set_variable": {
            "name": layer, "value": 0
        }}]
    })

    condition = [{
        "type": "variable_if",
        "name": layer,
        "value": 1
    }]

    for src, dst in mapping.items():
        rule(src, [{"key_code": dst}], condition)

    for src, dst in media.items():
        rule(src, [{"consumer_key_code": dst}], condition)

    for n, key in enumerate("1234567890", 1):
        rule(key, [{"key_code": f"f{n}",
                    "modifiers": ["fn"]}], condition)

    for key, n in (("hyphen", 11), ("equal_sign", 12)):
        rule(key, [{"key_code": f"f{n}",
                    "modifiers": ["fn"]}], condition)

config = {
    "title": "HHKB compatibility",
    "rules": [{
        "description": "PDE - HHKB layout for MacBook keyboard",
        "manipulators": rules
    }]
}

path.write_text(json.dumps(config, indent=2) + "\n")
print(path)
