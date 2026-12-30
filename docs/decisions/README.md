# Decisions

One file per decision that would otherwise have to be re-argued from scratch,
in the usual shape: what the situation was, what was chosen, and what that
costs. They are dated and numbered and **they are not edited to stay true** -
if a decision is reversed, the old record keeps its text and gains a line at
the top pointing at the one that replaced it. A record that quietly changed
its mind is worth nothing.

What belongs here: a choice someone could reasonably make the other way, where
the reasoning is not obvious from the code. What does not: anything the code
already says plainly, and anything that was never really a choice.

`CLAUDE.md` is the working guide - what to do, and what not to break. These are
the reasons underneath it. Where the two overlap, `CLAUDE.md` is the shorter
version and points here.

| | | |
| --- | --- | --- |
| [0001](0001-fork-rather-than-a-mode.md) | Fork Starting Blocks rather than add a notation mode to it | Accepted |
| [0002](0002-notation-replaces-the-roll.md) | Notation replaces the roll; there is no grid view | Accepted |
| [0003](0003-split-the-engraving-at-a-pen.md) | Split the engraving at a pen: one module decides, one inks | Accepted |
| [0004](0004-draw-the-glyphs.md) | Draw the glyphs rather than depend on a music font | Superseded in part by 0013 |
| [0005](0005-notate-the-share-of-the-bar.md) | Notate a note as its share of the bar, not its gated length | Accepted |
| [0006](0006-write-a-shuffle-straight.md) | Write a shuffle straight and let the block's name carry it | Accepted |
| [0007](0007-score-the-key-signature.md) | Choose the key signature by scoring, not by lookup | Accepted |
| [0008](0008-spend-the-accent-on-one-note.md) | Spend the accent on the sounding note, not on every note | Accepted |
| [0009](0009-leave-a-part-bar-incomplete.md) | Leave an incomplete final bar incomplete | Accepted |
| [0010](0010-choose-the-staff-once.md) | Choose the staff once per block, not per note | Accepted |
| [0011](0011-verify-by-rendering.md) | Verify the engraving by rendering it, not by reading it | Accepted |
| [0012](0012-offer-a-light-page.md) | Offer a light page, and turn over only the page | Accepted |
| [0013](0013-bake-bravura-into-the-script.md) | Bake Bravura's outlines into the script | Accepted |
| [0014](0014-remove-the-bass-and-drums-blocks.md) | Remove the Bass and Drums blocks; leave the engraver's kit alone | Accepted |
| [0015](0015-a-chord-has-as-many-inversions-as-notes.md) | A chord has as many inversions as it has notes, less one | Accepted |
| [0016](0016-the-window-follows-apples-writing-guidelines.md) | The window's text follows Apple's writing guidelines | Accepted |
| [0017](0017-apples-hig-foundations.md) | Apple's HIG Foundations are the standard for the window | Accepted |
| [0018](0018-the-plugin-runs-the-window-script.md) | The plugin runs the window script on a stand-in for ReaImGui |
| [0019](0019-a-part-as-played-keeps-its-rests.md) | A part handed over as played keeps its rests (`opts.rests`) | Accepted |
| [0020](0020-the-window-in-eleven-themes.md) | The window in eleven themes, what changes fades, and no bar under a chosen button | Accepted |
| [0021](0021-random-keeps-its-order.md) | Random keeps its order until Shuffle | Accepted |
| [0022](0022-shared-files-are-checked-copies.md) | The shared files are copies of Starting Blocks', and the tests check them | Accepted |
| [0023](0023-one-window-for-both-apps.md) | One window for both apps, each with its own preview | Accepted |
