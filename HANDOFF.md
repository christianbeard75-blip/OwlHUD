# Handoff notes

Newest first. One or two lines each. Both assistants add to this.

## Open

- The whole interface sometimes vanishes for about ten seconds. One capture (Dec 16, 23:47) shows the game's own
  panel manager hiding it because a whole-screen window was shown (`ShowUIPanel`). Who asked is not yet known; build
  168 records the full trail in `OwlHUDDB.uiHid` and `OwlHUDDB.uiGone`. Not OwlHUD's own code.
- The game's settings file was not saved between Dec 15 and Dec 17 across play sessions: unclean exits, cause unknown.
- Notices and the pin list are not yet in the night-sky look.
- `Owl.lua` is one file and should be split into parts (needs a two-step rollout: new files are found only at start).
- Not confirmed in the game: tooltips only when the pointer really moves (166), `/owl put` (165), her speech queue.

## Done

- 169 (Claude, from ChatGPT's review kit): voice "stop listening" really pauses the open mic; no whisper context in
  open-mic questions; mic-off not held up by a remark; screenshot cleanup on failure; planner context fixed.
- Bridge (Claude): she finishes what she is saying; new lines wait their turn.
- 167, 168 (Claude): a watch for the vanishing interface.
- 166 (Claude): tooltips for buffs and bar buttons only when the pointer has really been moved.
- 165 (Claude): `/owl put <spell, macro or item> on <buttons>`.
- 159 to 164 (Claude): ring machinery removed; her own remarks work; wheel; answer box with history; settings page;
  seal counter folded in; night-sky look; Wheel and Settings buttons.
