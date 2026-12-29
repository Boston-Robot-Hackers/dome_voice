#!/usr/bin/env python3
# robot.launch.py — voice nodes for the physical robot (Seeed board assumed present)
# Author: Pito Salas and Claude Code
# Version: 3
# Created: 2026-11-19
# Updated: 2026-12-29
# Open Source Under MIT license
#
# Usage:
#   bl dome_voice robot.launch.py                        # both nodes
#   bl dome_voice robot.launch.py --unit speak           # speech output only
#   bl dome_voice robot.launch.py --unit listen          # voice input only
#   bl dome2 base.launch.py                              # via dome2: speak, always on
#   bl dome2 pad.launch.py                               # via dome2: listen, and the mission node
"""Start the voice nodes, or one of their units.

- `speak`: `speech_output`.
- `listen`: `voice_input`.
- no unit (the default): both.

Each gets the installed `config/voice.yaml` as their `config` parameter.
`voice_input` reads its sections; `speech_output` reads `speech:` (volume,
tempo, playback device; F13). To change one, edit the YAML and rebuild.

The Piper install paths, `DOME_PIPER_BIN` and `DOME_PIPER_MODEL_PATH`, are
not tuning, so they stay in the shell environment that `provision_dome`
sets up, and `speech_output` inherits them.

Per stack/launch_conventions.md this file starts only dome_voice's own nodes.
"""

from better_launch import BetterLaunch, launch_this

UNIT_NODES = {"listen": "voice_input", "speak": "speech_output"}


@launch_this(ui=True)
def robot_launch(unit: str = ""):
    """Start one unit, or both, each reading the installed voice.yaml.

    unit is "listen" (`voice_input`), "speak" (`speech_output`), or "" for
    both.
    """
    if unit and unit not in UNIT_NODES:
        raise ValueError(f"unit is {unit!r}; expected one of {', '.join(UNIT_NODES)}")
    bl = BetterLaunch()
    params = {"config": bl.find("dome_voice", "voice.yaml")}
    for node in [UNIT_NODES[unit]] if unit else UNIT_NODES.values():
        bl.node("dome_voice", node, name=node, params=params)
