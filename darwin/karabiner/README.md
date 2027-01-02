# HHKB compatibility on macOS (Darwin)

A standalone Karabiner-Elements configuration reproducing the PDE keyd layout on
the built-in MacBook keyboard. External keyboards, including a real HHKB, are
excluded by device conditions.

Validated on a MacBook Air using Karabiner-Elements 17.0.0 after completing
macOS permission approval. This is a manual procedure, not part of the PDE
provisioning playbook.

## Setup

1. Install Karabiner-Elements and open its settings:

   ```sh
   brew install --cask karabiner-elements
   open -a Karabiner-Elements
   ```

2. Complete the requested GUI approvals in System Settings: background services,
   Accessibility, Input Monitoring and the virtual HID driver extension. For
   version 17.0.0, check **General > Login Items & Extensions** and enable
   **Karabiner-Elements Privileged Daemons v3**. Restart if requested.

   These approvals are intentionally manual on a personal, unmanaged Mac. Do
   not attempt to bypass macOS security controls.

3. From the PDE repository root, generate the rule as the desktop user:

   ```sh
   python3 darwin/karabiner/generate_hhkb.py
   ```

   Requires Python 3. The script creates (or replaces)
   `~/.config/karabiner/assets/complex_modifications/hhkb.json`. It does not
   overwrite the main `karabiner.json` or activate the rule automatically.
   Back up any custom changes to the generated file before rerunning.

4. In Karabiner-Elements Settings, select **Complex Modifications > Add
   predefined rule**, then enable **PDE - HHKB layout for MacBook keyboard**.
   If updating a previously imported rule, disable/remove the existing one
   and re-add the generated rule.

5. Under **Devices**, ensure **Modify events** is enabled for the built-in
   keyboard. Optionally disable **Modify events** for the real external HHKB.

## Key map

Fn below means holding the physical left or right Control key, not Apple's
native Fn/Globe key. Caps Lock provides normal Control, and left Command retains
its normal modifier behavior when held.

| Key | Output |
| --- | --- |
| Caps Lock | Control |
| Left/right Control | HHKB Fn layer |
| Left Command alone | Esc |
| Left Command with another key | Command |
| Fn + 1–0, -, = | F1–F12 |
| Fn + [, /, ;, ' | Up, Down, Left, Right |
| Fn + k, l, comma, period | Home, Page Up, End, Page Down |
| Fn + a, s, d, f | Volume down, volume up, mute, eject |
| Fn + backslash, i, o, p, Tab | Insert, Print Screen, Scroll Lock, Pause, Caps Lock |
| Fn + grave | Forward Delete |

The mapping assumes ANSI input key codes and the default macOS media-key
behavior. If standard F1–F12 keys are enabled in macOS settings, remove the
`"modifiers": ["fn"]` from the function-key outputs in the generator and
regenerate/re-import the rule. Insert, Print Screen, Scroll Lock, Pause and
Eject may have limited or no native effect on macOS.

## Verification and troubleshooting

Karabiner-Elements 17.0.0 moved its CLI into the application bundle:

```sh
CLI="/Applications/Karabiner-Elements.app/Contents/Helpers/karabiner_cli"
"$CLI" --version
"$CLI" --lint-complex-modifications ~/.config/karabiner/assets/complex_modifications/hhkb.json
"$CLI" --list-connected-devices
```

If installed through Homebrew, `karabiner_cli` may also be available on PATH.

If the JSON lint passes but device enumeration reports
`list-connected-devices error:xpc:2`, check the background services and all
outstanding permission approvals before modifying the configuration. Reboot
if needed, then retry.

Open `Karabiner-EventViewer` and check **Variables**: holding physical left
Control should set `hhkb_left_control` to 1 and releasing it should reset it
to 0. Verify the key map, including Command shortcuts and external HHKB
exclusion. Caps Lock already mapped by macOS alone does not prove Karabiner is
operating.

## References

- [Installation and required approvals](https://karabiner-elements.pqrs.org/docs/getting-started/installation/)
- [Release notes](https://karabiner-elements.pqrs.org/docs/releasenotes/)
- [Function key behavior](https://karabiner-elements.pqrs.org/docs/help/how-to/function-keys/)
