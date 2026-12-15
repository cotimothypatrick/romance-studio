# Chapter Log — In Good Standing

One entry per LOCKED chapter, appended by the drafting thread. The pre-draft gate reads only the last entry plus the lists below.

## used_intimacy_beats
<!-- one line per physical beat, with chapter, e.g. "Ch.7 hand steadies shoulder (USED)". Intimate scenes: list the whole choreography so the next one can avoid it. -->

## prop_mentions  (full description once, then max 2 more)
| prop | intro ch | later mentions |
|---|---|---|

## credential_mentions  (max 2 after intro)
| phrase | chapters |
|---|---|
| Lead A tell (max 3) | |
| Lead B tell (max 3) | Ch.2 (1) |

## locked_chapters
<!-- commit = the chapter's own commit SHA: the save point. No tags. Revisions branch from it. -->
| ch | words | commit (save point) | lint | continuity | notes |
|---|---|---|---|---|---|

## part_1_audit (after Ch.12)
<!-- structural audit, POV blind test, scene-variety result, carry-forwards -->

## usage (per Part, measured)
<!-- `python tools/usage_log.py add books/<slug> ...` after every helper call (tokens from the Agent result) and at every thread handoff / Part end (the session's own readout). `python tools/usage_log.py summary books/<slug> --part N` prints per-role totals and flags unmeasured thread rows. Paste the summary here at Part end. Book 1's lesson: ~95% of tokens were the thread itself, so a helper-only total hides the real cost. -->
| 1 | 2,920 | e09883e | PASS | PASS (bible: Poppy's hair fixed) | Pilot. Alice. No tells used. Building leased (invented). |
| 2 | 2,835 | e09883e | PASS | PASS | Benedict. Cuff tell used 1 of 3. Charter at cap (3). Voice test 5/5 both. Image gate PASS. |
| 1 rev | 2,999 | fc7d567 | PASS | PASS after 2 line fixes | Revised after reader notes: store, Poppy as sister, and every scene's reason now on the page. Comprehension check: all 11 scene reasons clear. Replaces e09883e. |
| 2 rev | 3,004 | fc7d567 | PASS | PASS after 4 line fixes | Revised: Chelsea scene is now a call with Penelope. Blind test 5/4 correct. Replaces e09883e. |
| 1-2 rev2 | 2,999 / 3,004 | (below) | PASS | PASS | Reader note 2: scene breaks (---) added between every scene; Ch.2 final self-talk line now says he speaks aloud to the empty study. |
