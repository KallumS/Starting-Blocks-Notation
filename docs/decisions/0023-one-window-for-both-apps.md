# 0023 - One window for both apps, each with its own preview

- **Date:** 2026-12-30
- **Status:** Accepted

## Context

This app's window script and Starting Blocks' had 923 lines the same. 0022 made
the other shared files checked copies and left the window shared by hand, so a
bug in it was still fixed twice. Both of the window bugs fixed that day were.

## Decision

The window is `reascripts/sb_window.lua`, a shared file like the others: edited
in Starting Blocks, copied in, checked by the tests. `Starting Blocks
Notation.lua` is still the script people run. It hands the window its name, its
settings section, and the page: the two papers, the pen, the Light Page button
and what to work out when the block changes.

Starting Blocks' 0013 has the reasons and what was turned down.

## Consequences

- **0002 stands.** The roll is in Starting Blocks' own script, not in the
  window, so there is still none here.
- ReaImGui is in two files now, the window and the page's pen. The engraver and
  the ink are as free of it as before (0003).
- Settings are where they were, with Light Page and the text size in the same
  string as the music.
- A change to the window is made there and has to suit both.
