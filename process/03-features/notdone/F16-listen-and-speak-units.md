# Feature description for feature F16

# F16 — `listen` and `speak` units

**Priority**: Medium

**Date Created:** 2026-12-29

**Done:** no

**Tasks File Created:** yes

**Tests Written:** yes

**Test Passing:** yes

**Description**: `launch/robot.launch.py` takes `--unit`: `speak` starts only
`speech_output`, `listen` starts only `voice_input`. With no unit it starts
both, as before. dome2 can then give base the speaker and leave the
microphone to another launch.

**The user's words** (2026-12-29): "i want the base always to be able to
speak but listening and acting on commands can be enabled through a
different launch."

The names follow dome2's F19, which plans `listen.launch.py` and
`speak.launch.py` in place of `--unit`; that split stays with F19.

## How to Demo

**Setup**: the robot, `dome_voice` built, nothing else holding the microphone.

**Steps**:
1. `bl dome_voice robot.launch.py --unit speak`, then `ros2 node list` in a
   second terminal: `speech_output` and no `voice_input`.
2. Stop it. `bl dome_voice robot.launch.py --unit listen`: `voice_input` and
   no `speech_output`.
3. Stop it. `bl dome_voice robot.launch.py`: both.

**Expected output**: each unit starts only its own node.

## Process Gate

The user approved the plan on 2026-12-29, so the code followed these files
without a second stop.
