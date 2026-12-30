# 0022 - The shared files are checked copies

- **Date:** 2026-12-30
- **Status:** Accepted

## Context

0001 forked Starting Blocks and said its engine, MIDI writer and `sb_place.lua`
would stay byte-identical here, copied by hand. Nothing checked it, and it
slipped: `sb_place.lua` here had a function the original did not. That was
harmless, and found only because somebody compared the two.

## Decision

`shared.json` lists the shared files, the Starting Blocks commit they came from
and a checksum for each. `tools/sync_shared.py` copies them in and writes the
commit and checksums. `tools/test.sh` runs its `--check`, so an edit made here
fails the tests with a message saying where to make it instead.

- Ten files: the engine, the MIDI writer, the themes, `sb_place.lua`, their
  four suites, `hig_mock.lua` and `run_lua.py`.
- `--check` needs no network, so it cannot say that Starting Blocks has moved
  on. `--news` does. Tests that fail because another repository changed would
  be failing about nothing in this one.
- A sync refuses to write over an edit made here, unless Starting Blocks now
  has the same edit.
- What is copied is what is committed there, never a working folder.

## Why

It is what the rest of the family does: Kalibre has `engines.json` and
`update_engines.py`, Noterator and Miderator `sync_engines.sh`.

- **One repository** would move the ReaPack links, the plugin releases and the
  paths three other apps copy from.
- **A git submodule** is not in GitHub's raw files, which ReaPack installs
  from, nor in its ZIP downloads. Installing would break.

## Consequences

- `tools/test.sh` needs Python 3 now, where it needed it only without a Lua.
- The window script is still shared by hand, and is most of what is left. So
  is `plugin/`, on its own branch. (The window is a checked copy too since 1.7:
  0023.)
