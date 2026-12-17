# I04 When the microphone stream ends, voice_input exits without a word

**Priority**: High

**Date Created:** 2026-12-17

## Symptom

If `arecord` stops (card busy or unplugged), the next read is empty. The turn is taken as
"listening ended", `main` leaves its loop and the node exits as if asked to. Nothing is
logged as an error, and `arecord`'s own message goes to `DEVNULL`.

## What was checked

Reproduced with an empty stream. Not tried with the real microphone.

## Theory

An ended stream is a failure, not a quiet end: say so, with `arecord`'s message.

## Built 2026-12-17, needs a try

`voice_input` logs `arecord`'s own message as an error and exits with 1. `arecord` runs in its
own session, so a Ctrl-C does not look like a lost microphone. The node does not reopen the
microphone by itself.

**To check:** unplug the microphone while `voice_input` runs; the log names the cause.
