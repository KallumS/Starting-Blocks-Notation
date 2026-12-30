# Starting Blocks Notation

> **This is the `plugin` branch: the VST3 and CLAP plugins.** The REAPER version lives on
> `main` and does not include any of this. Changes to the REAPER version are
> made on `main` and merged into `plugin`; `plugin` is never merged into `main`.

A catalogue of the smallest useful pieces of music - chords, arpeggios, runs,
melodic steps, leaps and held notes - that you
pick by key, scale and scale degree, **read as notation**, and then drop into a
REAPER project.

The idea is that a song starts from parts, not from a blank arrange. Pick a
key. Pick a degree of it. Then pull in the block you want and keep going.

This is [Starting Blocks](https://github.com/KallumS/Starting-Blocks) with the
piano roll taken out and an engraver put in. Everything about what a block *is*
is the same - the same keys, the same scales, the same 78 chords, the same
generators, the same note-for-note output. What changed is that you read the
block on a staff instead of looking at it as bars in a grid.

**What leaves for REAPER is still MIDI.** Insert, Export and Audition are
unchanged: a block goes into the project as a MIDI item, writes out as a `.mid`
and plays through the virtual keyboard exactly as before. The notation is how
you read a block, not what you get.

| | |
| --- | --- |
| `reascripts/Starting Blocks Notation.lua` | The script you run. Its name and its page of music. |
| `reascripts/sb_window.lua` | The window: every control, the settings, and getting blocks into the project. |
| `reascripts/sb_engine.lua` | The music: keys, scales, chords, generators. No REAPER in it. |
| `reascripts/sb_notate.lua` | The engraver. A block in, a page out. No drawing in it. |
| `reascripts/sb_draw.lua` | The ink: clefs, noteheads, stems, beams, rests. |
| `reascripts/sb_glyphs.lua` | The music symbols - Bravura's, built in, so there is no font to install. |
| `reascripts/sb_glyphs-OFL.txt` | Bravura's licence, which travels with them. |
| `reascripts/sb_midi.lua` | Writing a block out as a standard MIDI file. |
| `reascripts/sb_look.lua` | The themes, and the fades on the buttons. |
| `reascripts/sb_place.lua` | Everything that touches REAPER: inserting, exporting, auditioning. |
| `docs/BLOCKS.md` | Every block it can make. Generated from the engine. |

The keys, scales and note spelling are
[ScaleView for REAPER](https://github.com/KallumS/ScaleView-for-Reaper)'s,
unchanged, so the apps agree on what a scale is and on what to call its notes.
F# major spells its seventh E#, here as there - and now you can see it do so.

## Installing

**With ReaPack** (easiest, and it keeps it up to date): Extensions ->
ReaPack -> Import repositories, paste
`https://raw.githubusercontent.com/KallumS/Starting-Blocks-Notation/main/index.xml`,
then Browse packages, find Starting Blocks Notation and Install. You still need ReaImGui (step 1 below).

**By hand:**

It installs beside the original rather than over it: different file names, and
its own saved settings. Having both is fine.

**1. Install ReaImGui.** The script will not start without it.

In REAPER: Extensions -> ReaPack -> Browse packages, search for `ReaImGui`,
right-click it and Install. Then Extensions -> ReaPack -> Apply changes, and
restart REAPER.

If you have no ReaPack, get it from [reapack.com](https://reapack.com), put the
file it gives you in `UserPlugins` inside the resource path below, restart, and
then do the above.

**2. Put all ten files in one folder under Scripts.**

Options -> Show REAPER resource path in explorer/finder, then into `Scripts/`.
Make a folder and put these ten in it together:

```
Scripts/Starting Blocks Notation/
  Starting Blocks Notation.lua
  sb_window.lua
  sb_engine.lua
  sb_notate.lua
  sb_draw.lua
  sb_glyphs.lua
  sb_glyphs-OFL.txt
  sb_midi.lua
  sb_place.lua
  sb_look.lua
```

They have to be in the same folder. `Starting Blocks Notation.lua` needs the
others beside it, so splitting them up stops it working.

The resource path is `%APPDATA%\REAPER` on Windows,
`~/Library/Application Support/REAPER` on macOS and `~/.config/REAPER` on Linux.

**3. Load it as an action.** Actions -> Show action list -> New action ->
Load ReaScript, and pick `Starting Blocks Notation.lua`. It turns up in the
action list, where you can run it, give it a shortcut, or right-click a toolbar
button to put it there.

It is a toggle, so running the action again closes the window. Escape closes it
too - unless the keyboard's ring is on a control or a menu is open, when the
first Escape only lets go of that.

### If something goes wrong

**It says it needs ReaImGui.** The extension is not installed, or REAPER has
not been restarted since it was.

**It errors on the line that loads ReaImGui.** Your ReaImGui is older than the
version the script asks for. Update it through ReaPack. (Asking for an older
version instead no longer works: the page is filled with a call that arrived
in ReaImGui 0.9.)

**It cannot find `sb_window.lua`, `sb_engine.lua` or another file.** The ten files are
not in the same folder. `sb_window.lua` is new in 1.7, so if you update by hand,
copy all ten again.

**Audition makes no sound.** It plays through REAPER's virtual MIDI keyboard,
so it needs a track that is record-armed with input monitoring on, holding an
instrument. Insert, Place and Export do not need any of that.

## Using it

**Key** across the top, then **Scale**, then the **Scale Degree** as a Roman
numeral. The numerals are cased and marked for the chord the scale actually
builds on that degree, so the vii of major reads `vii°` and the III of natural
minor reads `III`.

Then pick what kind of block you want - **Chord**, **Arpeggio**, **Run**,
**Melody** - and only that block's options are on screen. The staff
underneath is whatever you have currently built.

Arpeggios read the chord you set in the Chord tab, so there is one chord picker
rather than two.

Chords are measured in **bars**, from a quarter of one up to eight - a single
chord stab is a quarter-bar chord. Arpeggios and runs are measured either the
same way or in **repeats**, and you pick which: one repeat is one pass of
whatever the direction produced, so the block comes out as long as the
arpeggio and no longer, while a bar length cycles the pass and cuts it at the
bar line. A melody is however long its own notes make it.

A melody can also **sustain**: one note, held for the rate, which is the
smallest melodic thing there is. It has nothing to point in a direction and no
shape to take, so the panel puts the scale degree where the shape was - the
same degree you chose in step 2, offered again where it is the only thing left
to decide.

A chord can be **chopped** into segments and struck again in each one, from
1/64 up to 1/1.

Every block can be **straight, triplet or dotted**, and starts straight. It is
one setting shown on every panel, and it applies to whatever that panel reads
as a rate: the chord's chop, the step an arpeggio walks in. A block that is not
straight says so in its name.

**Random** deals the notes of an arpeggio or a run in an order of its own. The
order stays as it is while you change anything else, and when you open the
window again; **Shuffle**, beside it, deals another.

MIDI has 128 pitches, 0 to 127. A block that climbs past the top, such as four
octaves with Octave at +3, keeps the notes that fit, and the line under the
preview says how many are left out.

A bar is as long as the project's time signature says at the edit cursor. When
that changes, the block on screen changes with it.

Everything leaves at velocity 100. Shaping a block's dynamics is a job for the
MIDI editor once it is in the project, not for a slider on every panel here.

## Reading the page

The staff is the app now, so it is worth saying what it is doing.

**The key signature is chosen, not looked up.** A table of signatures answers
for the major and minor keys and has nothing to say about the other fourteen
scales here. Harmonic minor cannot be written as a signature at all - its
raised seventh is an accidental in every edition ever printed - and the
diminished scales spell two of their notes on the same letter, which no
signature can hold. So every candidate from seven flats to seven sharps is
scored against what the scale actually spells and the best one wins, with ties
going to the smaller signature. That gives the textbook answer everywhere a
table would have, and the sanest available answer everywhere it would not: the
signature that leaves the fewest accidentals on the page.

**Which staff you get depends on the block.** A block that stays above middle C
is written on a treble staff, one that stays below it on a bass staff, and one
that straddles it on both, braced together. The choice is made once for the
whole block, so a run never hops staves in the middle of itself.

**What you read is not literally what you hear, on purpose.** Every block
leaves the engine gated - a chord set to fill a bar sounds about nine tenths of
it and stops, so the player hears the change - and writing that down literally
would put a tied 63/64ths and a rest where a whole note belongs, so a note is
written as its share of the bar. The MIDI that leaves for REAPER is gated
exactly as it always was.

**The page can be read black on white.** *Light Page*, under the staff, turns
the paper over and is remembered between sessions. The light paper is a soft
off-white rather than a white that glares in a dark window. Only the page turns over -
the window keeps its own colours, because this is a sheet of paper laid on the
desk rather than a second theme for the app.

**An incomplete last bar is left incomplete.** A block can be two and a half
bars long, and it is more honest to show the bar stopping where the block does
than to fill it with rests that are not part of it.

## Getting a block out

Unchanged from Starting Blocks. The notation is a way of reading a block, not a
different kind of output.

- **Insert at Cursor** puts it on the selected track at the edit cursor, as one
  MIDI item named after the block.
- **Export MIDI File** writes it into `<REAPER resource path>/Starting Blocks/`.
  Point the Media Explorer at that folder and every block you export is one
  drag away from the arrange.
- **Audition** plays it through the virtual keyboard, so a record-armed and
  monitored track sounds it. The note it is inside lights up on the staff as it
  goes. A deferred script wakes about thirty times a second, so this is a
  preview rather than a performance - a note lands on the nearest wake-up, not
  on the sample. Anything that needs to be exact wants the block in the project,
  where REAPER plays it properly.

## As a VST3 or CLAP plugin (Mac)

Starting Blocks Notation also comes as a VST3 and a CLAP plugin for any DAW on a Mac (Apple
Silicon and Intel). The window is the same one, run from the same script, so
it picks blocks the same way; what changes is how a block gets out, because a
plugin cannot put an item on a track:

- **Play with the Song** plays the block over and over while the song plays,
  lined up with its bars, out of the plugin's MIDI output. Put the plugin in
  front of an instrument (in REAPER, above it in the FX chain; in Bitwig, as a
  note effect).
- **Drag into Song**: drag the button onto a track and the block lands there
  as a MIDI clip.
- **Audition** plays it once, or looped, at the song's tempo, timed to the
  sample.
- **Export MIDI File** saves it in `Music/Starting Blocks Notation` and shows it in Finder.

Each copy of the plugin remembers its own block with the project.

To install: download `Starting-Blocks-Notation-macOS.zip` from the repository's **Releases**
(or, for the latest build, **Actions → Plugins → the newest run →
Artifacts**), unzip it and follow `INSTALL.txt` (two folders to copy into,
and one Terminal line, because the plugins are not signed with an Apple
developer certificate).

## Bigger text, and the keyboard

The window follows Apple's design guidelines for Mac apps
([what that covers](docs/apple-hig-review.md)).

- **View → Text Size** makes everything bigger, up to twice the size: 100%,
  125%, 150% or 200%. **Cmd+=** and **Cmd+-** (Ctrl on Windows) do the same,
  and **Cmd+0** goes back to 100%. It remembers your choice.
- **View → Theme**: the window in any of Kalibre's twenty colour themes:
  Midnight Yellow (as it always was), Violet Lime, Crimson Night, Obsidian,
  Silver Lagoon, Cobalt Flare, Emerald Glow, Ember Gold, Frostbite, Copper
  Tide, Plum Gold, Pebble Lemon, Graphite Tangerine, Gunmetal Blue, Slate
  Mint, Ink Azure, Chalk Apricot, Concrete Green, Steel Turquoise and Linen
  Meadow. Silver Lagoon, Pebble Lemon, Chalk Apricot, Concrete Green and Linen
  Meadow are the light ones.
- A button's colours pass from one to the other when it's chosen or pointed
  at, instead of jumping. **Fades** in the same menu turns them off.
- **The keyboard alone works.** Press **Tab** or an arrow key and a white
  ring appears round a control; Tab and the arrows move it, and **Space** or
  **Return** clicks. **Esc** lets go of the ring (or closes the menu) first;
  with nothing in hand, it closes the window.
- **Rows wrap** at the window's edge at any text size, so nothing is cut off,
  and the window can't be made so small that a control is out of reach.
- **While a block auditions**, the note sounding is yellow **and** has a small
  wedge above it, so you can follow it without telling the colours apart.
- **Tooltips** say what each slider and the Loop box do, and appear for the
  control the keyboard is on as well as the one under the pointer.
- **The window's title names the block** you are looking at.
- **Messages appear at the top** and stay until you click **Dismiss**.
- A chosen button is yellow, or its theme's own bright colour.

## Checking it

```
tools/test.sh
```

| | |
| --- | --- |
| `tests/test_engine.lua` | The generators, by running them. Every direction, repeats, the spelling, the whole catalogue. |
| `tests/test_notate.lua` | The engraver, by running it: signatures, note values, beams, stems, ties, accidentals. |
| `tests/test_draw.lua` | The engraving, by drawing it through a pen that records instead of drawing. |
| `tests/test_midi.lua` | The MIDI writer, read back by a parser that is not itself. |
| `tests/test_place.lua` | Inserting, exporting and auditioning, against a mocked REAPER. |
| `tests/test_ui.lua` | Runs the real script headlessly against a mocked ReaImGui, clicking every control in every panel. |
| `tests/test_look.lua` | The themes and the fades: every theme's colours, and how far they are apart. |

It also checks that the files shared with Starting Blocks are still as they are
there. They are changed there and brought here with
`python3 tools/sync_shared.py`; `shared.json` says which they are.

The engraver is pure and so is the drawing - `sb_draw.lua` draws through a pen
of four calls rather than through ImGui - so almost every question about the
page is a value a test can read rather than something somebody has to look at.
Which way a stem turns, where a beam breaks, whether an accidental is written
or held over from earlier in the bar, whether a dot landed on a space: all
assertions, none of them screenshots.

Every suite here has been checked by deliberately breaking the thing it covers
and watching it fail. Several real gaps were found that way and would not have
been found otherwise: an accidental check that passed happily on a version
marking *every* note, because a run rarely repeats a degree inside one bar; a
notehead check that covered the whole note's hole and not the half note's,
which are drawn by different branches; and a light-page check that reloaded a
written setting rather than clicking the control, so it never went near the
code that saves one.

The suite was also blind to an entire shape of fault, which is worth knowing
about: every drawing test asserted something about *one* glyph, and none
asserted a relationship *between two glyphs of the same chord*. A sharp was
drawn underneath its own notehead with every test passing. Almost every hard
problem in engraving is of that shape - what has to clear what - and the
accidental checks are written that way now.

## Seeing the page without REAPER

```
lua5.4 tools/preview_page.lua > page.svg
lua5.4 tools/preview_page.lua --light > page.svg
```

`sb_draw.lua` draws through a pen, so standing a different pen in its place is
the whole trick: this one writes SVG, the window's writes into a ReaImGui draw
list, and both are drawing the same page from the same layout. What comes out
is the engraving itself rather than a picture of what someone remembers it
looking like. Pass block names on the command line to draw only those.

```
lua5.4 tools/preview.lua > preview.json
```

is the original's widget recorder, still here and still recording every control
the window asks for, panel by panel, plus the colours it drew the page in.

`docs/decisions/` has one record per choice that could reasonably have gone the
other way, and `docs/sessions/` has one log per working session - what went
wrong on the way, which is the part `git log` cannot hold.

## Notes on the catalogue

`docs/BLOCKS.md` has the whole thing, and is generated from the engine's own
tables by `tools/blocks_md.lua`. Two things worth saying here:

The 78 chords follow
[Wikipedia's list of chords](https://en.wikipedia.org/wiki/List_of_chords),
checked against that page's pitch-class column. Two of its entries are not
here: the **Magic chord**'s cell runs two voicings together with no separator,
and the **Northern lights chord** is eleven notes over three octaves. Two named
chords are voiced rather than reduced - the list gives the **Tristan chord** as
the pitch-class set `0 3 6 10`, which makes it a half-diminished seventh and
indistinguishable from one; here it is `0 6 10 15`, F-B-D#-G# as it stands in
the prelude.

Most of what looks missing from that page is not a chord shape at all. Tonic,
Supertonic, Mediant, Subdominant, Dominant, Submediant, Subtonic, the parallels
and counter-parallels, Secondary dominant, Leading-tone triad - all of those
are one of three or four triads under a name that says **which degree of the
key it is built on**. That is the other axis of this script, not a row in its
chord table.

## Where the conventions come from

Where there was a choice to make about how to write something down, the answer
is Karl W. Gehrkens, *Music Notation and Terminology* (1914), which is in the
public domain and cited by section in the source: stems (Sec. 2), beamed groups
(Sec. 4), rests (Sec. 5), the G and F clefs (Sec. 6-7), the shapes of the sharp,
flat and natural (Sec. 8-9), dots (Sec. 11), accidentals lasting to the bar
(Sec. 24) and across a tie (Sec. 25), altered degrees (Sec. 26), and the whole
rest as a measure rest (Sec. 33).

The symbols - clefs, noteheads, flags, rests, accidentals, figures - are
[Bravura](https://github.com/steinbergmedia/bravura)'s, the reference music
font for SMuFL, and the same ones Noterator uses. They are built into the
script as shapes rather than loaded as a font, so there is nothing to install:
a REAPER user has no reason to have a music font, and an app that looks wrong
on someone else's machine is worse than one that carries its own ink.
Bravura is copyright Steinberg Media Technologies GmbH and is used under the
SIL Open Font License, whose text is in `reascripts/sb_glyphs-OFL.txt`.
