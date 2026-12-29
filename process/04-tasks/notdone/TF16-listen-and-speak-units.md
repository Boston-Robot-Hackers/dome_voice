# TF16 `listen` and `speak` units, for Feature F16

**Date Created:** 2026-12-29

## Status

| Step | Title | Status |
|---|---|---|
| TF16.0 | `unit` argument on `robot.launch.py` | done |
| TF16.1 | Docs | done |
| TF16.2 | Write the F16 test suite | done |
| TF16.3 | Demo on the robot | not done |

## TF16.0 — `unit` argument on `robot.launch.py`

**Description**: Add `unit: str = ""` to `robot_launch`: `listen`, `speak`, or
empty for both. Any other value raises, as in dome_semantic's
`robot.launch.py`.

**Test**: each unit starts its one node with the installed config; no unit
starts both; an unknown unit raises and starts nothing.

## TF16.1 — Docs

**Description**: The launch file's header and docstring, `notes.md` and
`spec.md`. Literate chapter 05 is left for `/literate`.

**Test**: none, docs.

## TF16.2 — Write the F16 test suite

**Description**: Cover TF16.0 in `test/test_launch.py`.

**Test**: this task is the test suite.

## TF16.3 — Demo on the robot

**Description**: Run F16's demo on the Pi, after `colcon build`.

**Test**: manual only; it needs the microphone and the speaker.
