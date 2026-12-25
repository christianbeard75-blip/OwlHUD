# Handoff notes

Newest first. One or two lines each. Both assistants add to this.

## Open

- Flock (from ChatGPT's kit notes): the Market ledger counts net purse change on a Thursday UTC week while the Flock
  counts gross gains from Monday UTC; older clients still crown alphabetically on a tie; check mixed-version sync in
  game. The new Flock page has not been looked at in the game yet, in either Roost skin.
- The whole interface sometimes vanishes for about ten seconds. One capture (Dec 16, 23:47) shows the game's own
  panel manager hiding it because a whole-screen window was shown (`ShowUIPanel`). Who asked is not yet known; build
  168 records the full trail in `OwlHUDDB.uiHid` and `OwlHUDDB.uiGone`. Not OwlHUD's own code.
  Dec 19, 02:35: four absences in a minute of about 8 s each, whole-screen window `BarberShopFrame` (who shows it is
  not known). Dec 23, about 23:20: "cleard off my ui when i went open mic", and nothing in either list for it (the
  only `uiHid` lines are MelloUI's login curtain, `login.Raise`, a third of a second at each login): the interface
  itself was not hidden, see-through or shrunk that time. Build 274's trap (`OwlHUDDB.uiTrap`) watches pieces.
- The game's settings file was not saved between Dec 15 and Dec 17 across play sessions: unclean exits, cause unknown.
- Notices and the pin list are not yet in the night-sky look.
- `Owl.lua` is one file and should be split into parts (needs a two-step rollout: new files are found only at start).
- Not confirmed in the game: tooltips only when the pointer really moves (166), `/owl put` (165), her speech queue.

## Done

- 285 (Claude): the game's own quest list no longer lies over her Deeds. Seen in his game (build 284, screenshot):
  with Questie's list switched off the game shows its own `ObjectiveTrackerFrame` again ("All Objectives" /
  "Quests"), right on top of hers. Owl.lua, her deeds: `D.Game(off)`: alpha 0 at once, hidden when allowed (not
  in a fight while the frame is protected), again on its OnShow, once a second from the driver; given back (alpha
  1, shown) when hers is switched off, before Questie's list is given back. The same way Questie's own
  `QuestieCompat.HideWatchFrame` does it on this game; nothing moved or reparented. Rig: harness-deeds.py
  (problems: 0). Code only: /reload. Not yet seen in his game. The map line (284) is still to be seen too.
- 284 (Claude): the way to a quest on the map is back. He: "i lost the ability to get the line to follow on map
  for quest". The line is MelloUI's Route, drawn to the game's followed quest (`C_SuperTrack`); he chose that quest
  by a click on MelloUI's mark on Questie's list (`QuestActs.Follow`), and build 283 switched Questie's list off.
  Owl.lua, her deeds: `D.Follow(id)` / `D.Followed()` (the game's `C_SuperTrack.SetSuperTrackedQuestID` through
  `securecallfunction`; nothing of MelloUI's is called). A click on a row takes the quest in hand and follows it;
  a right click on the card lets it go or follows it again (`deeds.wayOff`); the card shows its compass and
  "followed" where the game gives no yards; once after a login the quest he took in hand is followed again if
  nothing else is. Rig: harness-deeds.py (problems: 0). Code only: /reload. Not yet seen in his game.
- Bridge, 12-25 (Claude): her voice can be changed by asking her, and her own is kept. He wants to try other
  ElevenLabs voices and personalities without losing Nel. `Bridge/owl-bridge.js` only (no game change, no build
  number; the bridge was restarted on his PC):
  - `DO: voice NAME` is a new command word that the bridge acts on itself, before she speaks, and never hands to
    the game (`setVoice`, `findVoice`: a name as it was said aloud, "female elf haughty" finds
    skyrimnet_femaleelfhaughty). `voice back` returns to her own voice, `voice keep` makes the present one her own.
    Works with the open microphone too. Not from a remark of her own or a whisper answered for him.
  - Her own voice is written to config.json as `elevenVoiceHome` at the first change (his: Nelina,
    eleven_v4_turbo). Only the two voice lines are changed in config.json; a file that cannot be read is not
    written over.
  - Her prompt lists his voices' names only when the question speaks of voices (`voiceNames`, filled at start).
  - `node owl-bridge.js voice NAME|back|keep` from a command line; a running bridge takes it up with the next
    answer (`freshVoice`, by config.json's time).
  - Kept on his PC before anything changed: `Bridge\keep\nel-2026-12-25\` (config.json, lore.txt, memory.json).
    Her character is lore.txt with the game's personality on "herself"; a personality tried by voice sits on top
    of it and "be yourself" takes it off. Her memory (memory.json) is not touched by either.
  - `tests/check-bridge.cjs`: 19 pass (7 new). Tried on his PC from the command line: oracle, female elf
    haughty, back. Not yet heard by him.
- 283 (Claude): Royal Amethyst Deeds: a quest list of her own. He sent ChatGPT's `OwlHUD-Deeds.zip` (art/deeds: 17
  PNGs: pin 1024x256 winged card, row and active 1024x128, body 1024x256, fold 512x64, medal 128, seven kind
  pictures 256 (defeat, collect, talk, deliver, escort, multi, general), compass 256, check, diamond, pointer 64;
  Tracker.png and Icons.png are drawings; its For-Claude.txt read as notes on the art and its layout numbers).
  `tools/convert-deeds.py` -> `am_deed_*.tga`; found by `marks/art9.ogg` (`artSeen9`); MEDIA_BUILD 283.
  Owl.lua, new block "her deeds" (`Owl.deeds`, frame `OwlHUDDeeds`, scale 0.66 of the art's 416):
  - Data: `Owl.ScanQuests()` and `C_QuestLog.GetQuestObjectives` (`D.Scan`); an objective whose count rose since
    the last look marks its quest as the one in hand (`D.prog`, `D.lastProg`). Kind (`D.Kind`): by each open
    objective's type (monster: defeat; item, object: collect), else its words (speak, escort, deliver ...), else
    general; several kinds: multi; complete: deliver.
  - The card: the pinned quest (`deeds.pin`, set by a click on a row), else the last one moved on, else the first;
    name in the game's difficulty colour, first open objective with its count and "+n". Compass, pointer
    (`SetRotation`) and yards only from `C_QuestLog.GetQuestsOnMap` + `C_Map.GetWorldPosFromMapPos` +
    `GetPlayerFacing` (`D.Where`): nothing is shown where the game says nothing.
  - Rows: this zone's quests first, then by last progress, then log order; 5 rows (`D.MAX`), a fold "N more
    deeds" that opens up to 12 (`deeds.all`). A name on two lines makes the row 76 high. A click on a medal or a
    right click on a row opens its objectives (the body, `K.SKIN.deed_body`); the card likewise.
  - In a fight: the card and the fold only (`deeds.fight`, `/owl deedsfight`).
  - Questie's tracker is switched off through `QuestieLoader:ImportModule("QuestieTracker"):Toggle()` once
    `Questie.API.isReady`, out of a fight (`deeds.took`), and given back when hers goes (`/owl deedstoggle`,
    Settings "Her deeds"). Its map icons are not touched. Dragging the card moves the list (`deeds.pos`,
    `/owl deeds reset`).
  - Rig: `tests/harness-deeds.py` (problems: 0). Drawing: `tools/mock-deeds.py` (sent to him). NEW FILES: a full
    restart; until then Questie's tracker stands as before. Not yet seen in his game. To look for: whether the
    game gives any quest places here (the compass may never show), row heights with real names, the body's
    level under its row, where the list stands against the map and the shortcut buttons.
- 282 (Claude): the pill's click works in his game (281: "perfect!!"). Then "can we gfet that star=ry background
  again": under the winged frame the ground was a plain colour; the first panel's ground had a few faint stars.
  Owl.lua, her chat box: the plate's ground (`p.bg`) is a piece of the old panel's own picture again: `am_chat`
  (A), `am_chat_b` (B), `am_chat_c` (C; B and C only where `art6` is found, else the plain colour as before), the
  part inside the border and under the header line (y 90..490 of 512), as wide a piece from the middle as has
  the plate's own shape so the stars stay round (`SetTexCoord`); recomputed when the chat's size or the plate's
  foot changes (the ground's key carries them). `p.starry`. No new files: /reload. Rig: more of
  `tests/harness-chatbox.py` (problems: 0). Not yet seen in his game. The stars in that picture are few and
  faint (about fifty bright pixels in the piece): if he wants more, a starfield of its own would be a new file.
- 281 (Claude): seen 25 Dec (build 280): the chat's lines in Lexend at 13, one emote button, no stars on the boxed
  experience bar. He: "ente rworks to talk the say drop down thing does not react to clicks". MelloUI's Chat
  module keeps the game's chat buttons out of sight as children of a hidden frame (`SetButtonsHidden`, its
  Chat.lua), so the game's `ChatFrameMenuButton` laid over the pill took no clicks. `C.MenuButton(true)` now
  makes it the pill's child (parent, points, size, layer and level kept in `C.menuWas`, given back by
  `C.MenuButton(false)`), layer MEDIUM, mouse on, shown, alpha 0; it runs at every look out of a fight and
  fetches the button again if its parent has changed. Still the game's own button under his own click (no chat
  type is set from her code: MelloUI's ChatView.lua notes that a value her code set on the typing box would be
  read by the game with every line sent). Code only: /reload. Not yet seen working. The time before each line
  is on in the game's saved config (`showTimestamps "%I:%M "`), not yet seen on a real chat line (only addon
  notices were on screen, which the game does not stamp).
- 280 (Claude): seen in his game on 25 Dec after a full restart (build 279): the one-box chat as built: the winged
  frame, Midnight Blue ground, star line, tabs, the typing row (pill "Say" in chat_picker, "Enter to type", the
  small emote button), the experience bar in the foot; tabs, pill and hint in Lexend. Three things wrong or asked:
  - The chat's LINES were still MelloUI's Alegreya. MelloUI's Fonts module puts a font family of its own on each
    chat window (`SetFontObject`, `M:ChatFace`), puts it back at chat events, and `SetFont` beside it does not
    show. Now, where that module is on (`C.TheirFonts`): its `Fonts.fontChatText` and `Fonts.fontChatParchment`
    are set to the Lexend file through `NotifySettingChanged` (kept in `chat.theirFont`, `chat.theirPaper`, given
    back by `C.FontBack`), the windows and typing boxes are left to it, and the game's chat size is held at 13
    (`FCF_SetChatWindowFontSize`; back to 14 after). `C.TheirSet`/`C.TheirBack` take a module name. Without that
    module: as 279. Tabs, pill and hint are still set directly.
  - Two emote buttons side by side (he had dragged the Emotes shortcut beside the chat, and 277 left a dragged one
    alone): the shortcut now hides whenever the row is up.
  - "i guess u could remive the star on xp bar cus i think beginning and end are defined now": Journey.lua, the
    two `star_mark` stars hide while the bar is in the chat box's foot (`xpBar.stars`), and show when it lies loose.
  Code only: /reload. Not yet seen: the lines in Lexend, times before lines (none of the lines on screen were
  new enough to tell), the pill's click.
- 279 (Claude): "is ther eany ways to change fonts": six shown on his chat box (`tools/mock-chat-fonts.py`:
  Alegreya as now, Atkinson Hyperlegible, Lexend, Spectral, Marcellus, Fredoka), he took "c just for chat for rn".
  `OwlHUD/Media/Fonts/Lexend-Regular.ttf` (a fixed 400 weight cut from Google Fonts' variable Lexend with
  fontTools; SIL OFL 1.1, `OFL-Lexend.txt` beside it); found by `marks/art8.ogg` (`artSeen8`); MEDIA_BUILD 279.
  Owl.lua, her chat box: `C.FontOn`, `C.FontTick` (once a second), `C.FontBack`: the chat windows' lines and
  typing boxes (and the box's header strings) at 0.9 of the size they had, the tabs' names at 0.86, her row's
  pill at 9.5 and hint at 9; what each had is kept (`C.fontWas`) and given back. A font set again by another
  hand is followed at that hand's size. `OwlHUDDB.chat.font`, `/owl chatfont`, Settings. Only the chat: nothing
  else of hers changed face. Rig: more of `tests/harness-chatbox.py` (problems: 0). NEW FILE: a full restart.
  To look for in his game: tabs' names fitting their pills (the game sizes a tab to its name before the face
  changes), a tab's name flickering back to its old face when pointed at, lines wrapping.
- 278 (Claude): the winged chat frame. ChatGPT's `OwlHUD-ChatFrame.zip` came (art/chat-frame: chat_frame.png
  1024x512, clear inside, outer border x 24..1000, y 56..488, 12 thick, the straight runs checked to be uniform;
  chat_stars.png 512x32; chat_picker.png 256x64; its For-Claude.txt read as notes on the art).
  `tools/convert-chat-frame.py` -> `am_chat_frame.tga`, `am_chat_stars.tga`, `am_chat_picker.tga`; found by
  `marks/art7.ogg` (`artSeen7`); MEDIA_BUILD 278. Owl.lua: `K.SKIN.chat_frame` (corners 300x120 top, foot 48,
  scale 0.4; laid 9.6 outside the plate at the sides and foot and 22.4 over its top, `C.WING`), `K.SKIN.picker`
  (caps 20 and 72); `C.Wings()`; with it the plate's ground is a colour by code under the rim (`FILL` a/b/c, so
  the three grounds need no pictures; `p.bg` inset 2.5), the star line 9 under the top rim, the plate 7 taller
  over the chat (`C.rise`), a violet line under the tabs, and the pill wears chat_picker (her own arrow hidden).
  `OwlHUDDB.chat.wings`, `/owl chatwings`, Settings. Without art7 everything is as in 277.
  `tools/mock-chat-winged.py` draws it from the real pieces (sent to him as a preview). Rig:
  `tests/harness-chatbox.py` (problems: 0). NEW FILES: a full restart. 277 and 278 not yet seen in his game.
- 277 (Claude): the chat box as one piece. On 24 Dec he sent a ChatGPT mock-up (grounds A Original Navy, B
  Midnight Blue, C Twilight Glass; tabs, the time before each line, a typing row with a "Party" picker and an
  emote button, the experience bar in the foot; feather wings on both top corners) and asked "is this possible";
  on 25 Dec "ok back to chat box". Built from the pieces in hand, B by default (he was told so):
  - Owl.lua, her chat box: the plate's foot goes down round a typing row (46 under the chat) and, with her own
    experience bar on and the chat in her place, round that too (78 under). `C.Boxed`, `C.boxedXP`,
    `OwlHUDDB.chat.box`, `/owl chatbox`. Journey.lua: the bar stands at x 120 (was 99) while `chat.boxedXP`.
  - The typing row `OwlHUDChatRow` (`C.Row`, `C.RowTick`): a pill naming the kind of chat the typing box is set to
    (read with `GetChatType`, in that kind's colour), a line where the typing box opens, a small round emote button
    (`C.EmoteFlip`; the Emotes shortcut hides while the row is up unless `shortPos.Emotes` says he placed it). The
    game's typing boxes are anchored on the line (`C.Boxes`; old points kept and given back). MelloUI's
    "Input Box On Top" (`Chat.editBoxTop`, default true, it put the box over the tabs) is switched off through
    `NotifySettingChanged` and given back (`C.TheirSet`, `C.TheirBack`, `chat.theirTop`).
  - The game's `ChatFrameMenuButton` is laid clear over the pill (`C.MenuButton`), so the click is on the game's
    own button. Her line's click calls `ChatFrameUtil.OpenChat` only when the pad UI is not up
    (`MelloUI.Safe.GamepadUI`, else `C_GamePad.IsEnabled`): MelloUI's Chat.lua notes that the chat line opened from
    an addon's code is the pad UI's in that addon's run. No chat global is written (a tainted global read by the
    game's chat code could meet secret text in a fight).
  - The time before each line: CVar `showTimestamps`, switched to the game's `%I:%M ` (or the 24-hour one) only
    when it is `none`, through MelloUI's `timestamps` switch where there is one; back to `none` when switched off
    if it is still hers (`chat.stamped`). `/owl chatstamps`.
  - Grounds: `am_chat_b.tga`, `am_chat_c.tga` made from Royal Amethyst's chat.png by
    `tools/convert-chat-colours.py` (the dark ground inside recoloured; frame, feathers and stars kept);
    `K.SKIN.chat_b/chat_c`; found by `marks/art6.ogg` (`artSeen6`). `C.Ground`, `/owl chatground [a|b|c]`.
    NEW FILES: B and C need the game started afresh (MEDIA_BUILD 277); until then A.
  - Settings, "Her chat": three more lines. Rig: `tests/harness-chatbox.py` (problems: 0).
  - Asked of ChatGPT (prompt given to him): `OwlHUD-ChatFrame.zip` with chat_frame.png (1024x512, the winged
    frame, see-through inside, outer box x 24..1000, y 56..488, detail kept in 300x120 top corners and 64x48
    bottom corners), chat_stars.png (512x32), chat_picker.png (256x64), preview.png, For-Claude.txt.
  - Not seen in his game yet. Unknowns to look for: whether the typing box really lies on the line (MelloUI may
    move it again), whether the game's menu button is there to be clicked (MelloUI may hide it), whether the
    times show in MelloUI's "minimal" chat view.
- 276 (Claude): "i dont see no seal give me a no seal" (after 275 and a /reload; the screenshot: Maraudon, no
  fight, nothing targeted, no seal among his buffs, and no box, so no plate: both come up only in a fight or with
  something to attack targeted). Owl.lua: the plate is the row's child now (not the box's), hidden with the box's
  switch; `CL.IdleSeal(SE)`: no seal on him, the last look at the buffs a real one (`S.read`, set in `ReadSeal`),
  no fight, not resting, mounted, on a flight or dead; then the plate stands alone in the box's place: the large
  one (214x34, 21), NO SEAL in red, steady, no glow ("calm"; the beat and glow stay for a fight or a target).
  `/owl sealidle`, Settings "NO SEAL shown between fights too (not in towns)", `OwlHUDDB.sealIdle`. Rig: fourteen
  more steps in `tests/harness-cues.py`. Code only: /reload. 275 and 276 not yet seen in his game.
- 275 (Claude): "its not saying no seal" (in a fight in Maraudon; the screenshot seconds later: the plate read
  NO SEAL, 16 points and at the low point of its beat, while the seal's circle was blue with Command's picture
  on its corner, and no seal among his buffs). Two things said at once, the large one wrong: the game hides buffs
  from an addon in a fight, so the counter kept the seal last cast. Owl.lua, seal counter: `S.castAt` at a seal's
  cast; in the tick, in a fight, when the row has said its plain `NO SEAL` (not `SEAL?`) for 0.6 s and no seal was
  cast in the last 1.5 s, `S.active = nil` (so the ring, the corner badge and the pips' logic follow). Docked
  circle with no seal where one is wanted (a fight, or the row warning): ring and glow `S.WARN` red, beating (was
  a dim violet). Plate while it warns (NO SEAL or SEAL?): 214x34, Morpheus 21, brighter red, a red glow round it,
  always beating, floor of the beat 0.62 (was 0.45); with a seal up it is the calm 170x28 plate. The row's seal
  time is still 30 s from a cast seen in a fight (`SEAL_TIME`, HUD.lua, unchanged): if his seals last longer than
  that the row itself would warn early; not seen so far. Rig: a new part of `tests/harness-cues.py` (eleven
  steps). Code only: /reload. Not yet seen in his game.
- 274 (Claude): "did that weird thing and cleard off my ui when i went open mic": a finer trap, nothing else
  changed. `Owl.uiTrap` (Owl.lua, after the open mic block): from a frame outside the interface, every quarter
  second, how fourteen always-up pieces stand (hers and the game's; up, hidden, or see-through by effective
  alpha). When 60% or more of those lately up are gone for two looks it keeps `GONE n of m: which, how; still up;
  the interface's own shown/alpha/scale/width; fight, mount, flight, film; open mic; what she was doing; her
  windows open; whole-screen window; what of hers was pressed in the 40 s before (talk, open mic); who hid her
  perch and two shortcut buttons (OnHide hooks, debugstack)`, then `BACK after Ns`. Also a stall (no frame for
  1.5 s), and the count 3 s after each open mic switch. Quiet during loading screens and 15 s after login; an
  absence over 120 s is closed and counted afresh. `OwlHUDDB.uiTrap`, 20 lines, written at /reload or logout.
  It shows, hides and changes nothing. Rig: `tests/harness-trap.py` (11 cases, problems: 0). Code only: /reload.
  Also seen on 23 Dec: the painted Nel (273) in his game, in her arch, Night Warden (he changed her plumage from
  Cinder that session; `body.p` 6 to 1); the plate reading NO SEAL; no foot ring out of a fight; Emotes button.
- 273 (Claude): "Nel_Plumes.zip ... real quick this step": ChatGPT's twelve flattened idle paintings of Nel (ten
  in the plumage order, two rare concepts), kept in `art/nel-plumes/`. Its note is clear that this is one step
  (no blink, glances, wings, flight, other eyes; a slimmer head the wardrobe was not cut for; her own pictures
  to stay). `tools/convert-nel-plumes.py` writes `nel2_1..10.tga`, `nel2_aurora.tga`, `nel2_dawn.tga` (each
  painting 1.13 as large, talons on the sprite's line); marks `art5.ogg`, `m273.ogg`; `MEDIA_BUILD = 273`, so a
  full restart. Owl.lua: `Owl.paint` (a preview): with `OwlHUDDB.painted` the `Skin` hook shows `nel2_<plumage>`
  for his own owl's standing pictures (`STAND`), her flying ones stay the sprite, and crest, mark, cloak, neck,
  extra, gem and hat of his own two stacks are put away (`Tuck`, halos too). On the first time the files are
  found; `/owl painted`, Settings "Her painted look". Nothing of hers is overwritten; other owls are untouched;
  the two rare ones are installed and unused. Rig: `tests/harness-painted.py`. Not yet seen in his game.
- 272 (Claude): "can u turn off the pawn add on that is showing me ret armour upgrades ... i just use BIS add
  on for that". New block "another addon he asked to have switched off": once (`OwlHUDDB.pawnOff`), four
  seconds after login, `DisableAddOn("Pawn")` and `SaveAddOns()`, and a chat line asking for one more /reload
  (a running addon unloads only then). Pawn 2.14.12 is in his AddOns folder and nothing lists it as a
  dependency. Also open, not built: the Flock page clean-up (research done, three mock-ups sent,
  `tools/mock-flock-menu.py`; waiting for his letter) and the calmer box (`tools/mock-amethyst-calmer.py`).
- 271 (Claude): "you can get rid of the weapon swing lil icon cus the triangle does it now i see". His
  MelloUI settings (read by targeted match): module `SwingTimers` on, `PersonalDisplay` off. Seal counter:
  `S.TheirSwing()` switches that module off with MelloUI's own `SetModuleEnabled` while the docked seal's ring
  shows the swing (`seals.tookSwing`), and on again if the ring's swing is switched off; if MelloUI's letting
  go leaves the game's `showSwingTimer` at 1 it is set to 0 (`seals.swingCvarWas`) and given back with the
  module. Five seconds after login, at `/owl seals swing`, and at a fight's end when asked in one. Not yet seen
  in his game.
- 270 (Claude): "can i get an icon for my emote bar its hard to go to setting fast enough kind like when i could
  click them once but i wanna keep the style". A third round button, `OwlHUDShortEmotes` (`W.Shortcut` takes a
  seventh argument, the set's line icon: `icon_chat`): a click flips `OwlHUDDB.emoFold` and redraws the emote
  buttons, and the button stays lit (`am_shortcut_on`) while they are out (`W.EmoteLit`). With no saved place it
  stands one step on from Settings in line with Wheel and Settings (`InLine`). Rig: `tests/harness-shortcuts.py`.
  Not yet seen in his game.
- 269 (Claude): the game's answer, read from his chat by screenshot: 1880 settings, ten about the ring
  (`findYourselfAnywhere`=1, `...OnlyInCombat`=0, `findYourselfInBG`=1, `...InBGOnlyInCombat`=0,
  `findYourselfInRaid`=1, `...InRaidOnlyInCombat`=1, `findYourselfMode`=0, `findYourselfModeCircle`=1,
  `findYourselfModeIcon`=0, `findYourselfModeOutline`=1), none for a colour. Told so: "just switch to only
  fight". Owl.lua sets `findYourselfAnywhereOnlyInCombat` to 1 once (`OwlHUDDB.ringFight`, the old value in
  `OwlHUDDB.ringWas`), out of a fight; `/owl ringfight`, Settings "Under your feet". It is not re-set at each
  login. The probe no longer runs by itself (`/owl ringprobe`). Not yet seen in his game.
- 268 (Claude): "oh my aura under me" turned out (asked, twice) to be the yellow ring under his character: the
  game's own Self Highlight (`findYourselfAnywhere`, `findYourselfModeCircle`, `findYourselfModeOutline` = 1 in
  his config-cache). He wants "only in fight and maybe whole time i want new design"; an addon cannot draw on
  the ground and this client makes no player nameplate to anchor to (MelloUI's own probe), so he was told so and
  offered the game's ring in fights only, or a flat ring of ours at his feet's usual place. Then "can u edit that
  rins color at all in game": build 268 only ASKS the game (new block "a question for the game": reads
  `ConsoleGetAllCommands()` once per build, keeps the self-highlight / outline / colour settings in
  `OwlHUDDB.ringProbe` and says them in chat; `/owl ringprobe`). Nothing is changed. Open: read the answer.
- 267 (Claude): "can cleanse thing be smaller like itll be empty most of the time trying to not have so much
  open space" (said while three "calmer box" mock-ups were waiting for his letter: `tools/mock-amethyst-calmer.py`,
  A spotlight on the next press, B tinted zones, C both; still open). Cleanse's place and its game-drawn badge
  are 36 across (`CS` in `Owl.cluster`, `look.size` in `ROWS.boxcure`; were 56), 66 past the seal, the box
  ending 36 past it: the box is 39 narrower. Its word is 10 pt on the others' line. Not yet seen in his game.
- 266 (Claude): "i like the hammer being last btw cleanse be flipped to the beginning". Unclear which ends he
  meant, so he was asked with three orders to tap; he chose "Hammer left, Cleanse right" (Hammer, Judge, Strike,
  Consec, Seal, Cleanse). `Owl.cluster`: Cleanse's place is `sealX + 86` (or `edge + 49` with no seal in the box)
  and the box's right edge 55 past it; the Hammer's place is the far left one again. Not yet seen in his game.
- 265 (Claude): "Maybe some text over the top that says no seal where that is then command and the other color
  coded but in our style". Owl.lua (`Owl.cluster`): `box.ban`, a plate on the box's top edge (`am_counter` by
  `K.Piece`, new `K.SKIN.banner`; Morpheus 16) naming the seal: COMMAND blue, another seal red, NO SEAL or the
  row's SEAL? bright red and beating. `O.cueRow.banner`; `/owl cuebanner`, Settings. The seal's circle keeps
  only its advice under it while the plate is up. HUD.lua: the row's warning text goes to `O.cueRow.sealText`
  and its plain red line stands down while the plate is up (its sound now hangs on `sealOn`, not on the
  animation playing); the other warning line is lifted to 44. Not yet seen in his game.
- 264 (Claude): "how do we get cleanse in that box and my swing timer" (mock-ups first,
  `tools/mock-amethyst-cleanse-swing.py`; for the swing he chose A, "well b seems nice but maybe a works
  overall"), then "some diff icon showing which seal is on out of my 2". Owl.lua, three things:
  (1) Swing: `S.SwingStart(seconds)` from PLAYER_SWING (seconds, hand; the main hand's only) starts a Cooldown
  frame over the docked seal's ring (`f.sweep`: `am_ring` as its swipe, reversed so it fills); the ring under it
  is dimmed to 0.36 while a swing runs. `OwlHUDDB.seals.swing`, `/owl seals swing`, Settings. His swing ring so
  far is MelloUI's Swing Badge (module "SwingTimers"); it is NOT switched off: MelloUI holds the game's own
  `showSwingTimer` setting while its module is on, and letting go might bring the game's bars out. His call.
  (2) Cleanse: the box keeps a dim place at the far left (`CL.CureWanted`, `CL.CureSpot`); the badge itself is
  a new game-drawn row `boxcure` (`R.BoxCure()`: one HARMFUL|RAID badge, 56, HIGH strata, the cue look in
  `Init`), placed by the screen's corner at the row's scale and never anchored to the row (a guarded frame
  anchored to it would stop the row moving in a fight); it is re-put out of a fight whenever the place moves;
  the old debuff row's large "cure" group is off while it stands. `/owl cuecleanse`, Settings.
  (3) Which seal: `f.tag`, a 26 badge on the seal circle's upper right with the active seal's own spell
  picture, ringed in the seal's colour. Rigs: `harness-cues.py`, `harness-rows.py`. Not yet seen in his game.
- 263 (Claude): "is there a way i could move it with my mouse whenever and if it has a sizing option i could
  like use my mouse wheel to scroll for size percent" (262 seen in his game: "perfect!"). HUD.lua:
  `O.cueRow.Drag(start)` and `O.cueRow.Size(delta)` (0.05 a notch, 0.4 to 2.5, `OwlHUDDB.scale`; holds the
  box's middle where it is and re-anchors the row CENTER to BOTTOMLEFT); the row's own drag no longer waits for
  the fight to end; the wheel on Judge sizes too. Owl.lua: `OwlHUDCueBox` takes the mouse (drag, wheel), and a
  line under it while the pointer is on it: "Drag to move.  Wheel to size: 65%". Note: with the mouse on, a
  click on the box no longer reaches the world behind it. Not yet seen in his game.
- 262 (Claude): "look maybe make the triangle bigger" and "fancy up the health bars" (261 seen working in his
  game first). Seal counter docked: the triforce's square is 48 (was 34), centred on the triforce's own middle
  (11.8k up), empty pips a lighter violet-grey. The foot's bars: 14 and 9 high, ten blocks (nine cuts with a
  lit and a shaded edge, `CL.Cuts` re-lays them when the box's width changes), a shine and a shade on the fill,
  `am_icon_heart` / `am_icon_spark` tinted before each, `am_star_mark` at the far end. Preview drawn by
  `tools/mock-amethyst-vitals.py` (a sixth argument writes it). Not yet seen in his game.
- 261 (Claude): "now connecting my health bars and style to be cohesive maybe health bars can connect to
  bottom". Three mock-ups first (`tools/mock-amethyst-vitals.py`); he chose A, a foot inside the box. Owl.lua
  (`Owl.cluster`): with `OwlHUDDB.cueVitals ~= false` the box's foot is at -104 (was -70) and holds two
  StatusBars, health 12 high and mana 8, in `am_cast_track` (new `K.SKIN.vital`, `vital2`) with `am_cast_fill`
  tinted red and blue and the percent after each; filled by QoL.lua's own `Fill` and `Percent`, now also
  `O.sidesFill`, `O.sidesPercent`. QoL.lua: the upright side bars, the enemy's with them, hide while
  `O.cueRow.vitals` (I had said I would drop the enemy's bar unless he wanted it; he answered only "A").
  `/owl cuevitals`, Settings "Cooldown area". Not yet seen in his game.
- 260 (Claude): "oke now the triangle making it feel like a box that makes sense cohesion and look". Three
  mock-ups first (`tools/mock-amethyst-cluster.py`); he chose "A fo sho": one row in one box, the seal the last
  circle. Owl.lua: new block "the box round the cooldown cluster" (`Owl.cluster`, frame `OwlHUDCueBox`, a child
  of `OwlHUDFrame` one level under it): `am_tooltip` by `K.Piece` from -129 (or -51 with no Hammer place) to the
  seal + 55, a dim place kept for the Hammer (`H.Socket()`), a thin line before the seal. Royal Amethyst with
  the expansion only; `/owl cuebox`, Settings "Cooldown area"; any error switches it off and says so. Seal
  counter: `S.Docked()` (in the box unless dragged: `OwlHUDDB.seals.dock = false`; his old place stays in
  `seals.pos` and is where it stands with the box off); docked it is 56 wide at the row's scale on
  `am_slot_back`, ring blue / red / gold with SWITCH SEAL or HIT!, the triforce at 34, one line under it (the
  seal's name or the advice; NO SEAL is left to the row's red warning); it shows whenever the row shows.
  HUD.lua: `O.cueRow` { edge, shown, boxed, mid }, the row's frame level 4, and the two warnings lifted over the
  box's middle. Rig: `tests/harness-cues.py [am|mn|lk|none] [nobox]`. Not yet seen in his game.
- 259 (Claude): "lets tidy up my cool down like the hammer sign is too big i like the pop up and the looks like
  that whole area unified". Three mock-ups sent first (`tools/mock-amethyst-cooldowns.py`); he chose "A cus judge
  is important too": the Hammer of Wrath sign joins the cooldown row at the left of Judge, the size of Judge.
  Owl.lua: `K.Cue(b, size, over)` is the one look for a circle of the cluster (picture cut round, `am_slot_back`
  under it in Royal Amethyst with the picture at 0.86, ring violet / lilac, `c.over` with the ring in gold,
  `c.under` one frame level down with a gold glow). The hammer frame is 56 wide, anchored RIGHT to
  `OwlHUDFrame` LEFT -22 at the row's scale, re-placed each time it comes; its burst is 208 to 118 (was 300 to
  150 at full size). His old dragged place (1062, 461, full size) is kept in `OwlHUDDB.hammer.before259`;
  `/owl hammer move` still drags it free, `/owl hammer reset` docks it again. HUD.lua: `Round()` dresses Judge
  and the small circles with `K.Cue`; `ReadyLook()` lights gold ring and glow from the cooldown's own
  `IsZero()` through `SetAlphaFromBoolean` (small circles only where duration objects exist); the game's square
  `IconAlert` over Judge is hidden in art sets; JUDGE is written as HAMMER! is. New rig `tests/harness-cues.py
  [am|mn|lk|none]` (HUD.lua whole plus the hammer block). Not yet seen in his game. Not asked for and not
  done: the seal counter still has its own look and place.
- 258 (Claude): "can it have more of segmented look maybe deeper line ... but make ups for a reload": four
  mock-ups sent first (`tools/mock-amethyst-xp.py`: A ten blocks, B twenty, C ten raised blocks, D five with
  studs); he chose "C maybe with studs at beginning and end to signify or some design". Journey.lua: nine deep
  cuts at the tenths, each with a lit edge to its right and a shaded one to its left, a soft shine along the top
  of what is earned (anchored to the status bar's own texture), and `am_star_mark` 15 across at the bar's start
  and end (my pick over plain diamonds; told him). 257's gold end line and quarter marks are gone; its lighter
  trough stays. He had not reloaded 257 before this. NOT yet seen in the game.
- 257 (Claude): 256 SEEN ("look"): the wheel is clean, names outside the ring, the lit name gold, the middle
  plate with its gold line. Then "the xp bar i cant tell where it ends": on the expansion's track the part still
  to earn was as dark as the plate (xpBar.bg was clear), so the bar seemed to stop at the rested stripe.
  Journey.lua: the trough shows again in a lighter indigo (0.2, 0.14, 0.4), a gold mark 2 x 17 stands at the full
  end and three faint marks at the quarters (`xpBar.marks`, put away with the track). Owl.lua only carries the
  build number. NOT yet seen in the game.
- 256 (Claude): 255 SEEN ("look", with her wheel and the AI settings page open): the controller bar's slots,
  violet sockets and art brackets; Chess on his card; the wheel's plates with the lilac line pictures on Menus and
  Emotes. Then "the wheels jumbled feeling": with twelve places each name hung under its place, so the side names
  lay across the middle box and the next place, the time-dots ran through the box's corners and the lit place
  touched its neighbours. Now RADIUS 130 (was 118); each name stands outside the ring on its place's far side
  (W.Lay: centred above or below when |cos| < 0.3, else LEFT or RIGHT of the place, 13 off), the lit name gold;
  with the expansion the middle is SKIN `wheelmid` (am_wheel_center, 160 x 90, nine pieces on f.mid), the dots are
  gone (`f.dots = nil`) and the time left is the gold bar at the plate's foot (`W.barW` 130). Also seen: the AI
  settings page (`OwlHUDAISettings`) is not one of the dressed windows and had its plain night panel; it now wears
  SKIN `window` over solid indigo when made (`S2.skin`), unless `menuAmethyst == false`. Mock sent to him:
  `tools/mock-amethyst-wheel.py` (icons are stand-ins). NOT yet seen in the game: 256, a dressed window (Roost,
  wardrobe), the single zone title.
- 255 (Claude): "1234 and then well go from there" of my list of touch-ups. 254 SEEN first ("look it works"):
  Chess under the arch, coin and bag room on the plate while mounted, the market coin gone, and her remark box in
  the amethyst panel beside the arch. (1) ZONE NAME TWICE: not the game's line but the classic look's own older
  card (Classic.lua, yellow, 190 above the middle); it now stands down while her title cards are on
  (`titleCards ~= false and fancy`). Classic.lua changed on the PC too. (2) CONTROLLER BAR, Royal Amethyst only:
  each slot's disc is `am_slot_back`; idle sockets are tinted the art's #9160D5 (`VIOLET`; names, joins and
  brackets keep lilac); each named set's bracket is `am_bracket` in three pieces a side (`ArtBrackets`,
  `rawget(g, "art")`, the drawn lines hidden). The stars were already the set's (`am_star`): my "still the old
  pale style" to him overstated it. (3) FRIEND'S OWL: listed under the arch it stands on a card (`FriendTag`,
  `am_tooltip` through K.Piece on a box round the owl and its label); cards 6 apart. (4) WINDOWS: with
  `K.More()` and `menuAmethyst ~= false` the eight dressed windows wear SKIN `window` (am_tooltip at 0.5) over a
  solid indigo 6 in, the box's edges and corners hidden (`k.am`, `k.skin`); Settings line in "Her roost",
  `/owl menuamethyst`. Rigs: padbar reports slot and bracket pieces; new `tests/harness-windows.py`. NOT yet
  seen in the game: any of 255. The thin blue line beside a friend's name was not found in the code.
- 254 (Claude), 22 Dec evening: "look friend owl in weird place and when im on horse id like to see my bag space
  and stuff still also we can remove the owl market coin for now". Seen on a screenshot (mounted, Nel flying in
  the arch): Chess's owl and its three lines lay across the arch's foot, and the plate was empty. (1) `PlaceFriend`,
  the listed ("boxed") branch: with `Owl.arch.on` the list starts 5 clear of the arch's stone, its left edge on
  the arch's (-0.18 w; below at -0.4375 w, or above at +0.543 w when `slots.boxUp`). (2) `Status`: the row no
  longer goes away while she is in the air when the arch is up (the old row still does). (3) The market coin:
  `OwlHUDDB.marketButton = false` set once (`coinAway = 254`); its Settings line brings it back. On 21 Dec he said
  "look all good" of 250-253 (screenshot: DEEDS in capitals reads well, the arch right). Rig: harness-roost has
  the mounted case; the friend's place is not in a rig. NOT yet seen in the game.
- 253 (Claude): "i cant see debuffs either" (he had just died; screenshot showed no debuff on him at that
  moment). His saved `rows` = on, all unset, "buffs=made debuffs=made target=made; buttons dressed 90", no dress
  error: the rows work, but since 198 the row of every debuff on him was off unless asked for, so anything his
  cure does not take off never showed. Now on unless `rows.all == false` (the Settings line and `/owl rows all`
  toggle from that default). Curable ones stand twice (large teal on top, small red below), as 198 noted. Also
  seen in that screenshot: her remark box beside the arch, still in its old dark dress because 252 had not been
  reloaded yet. NOT yet seen: a debuff on him with 253, 252's boxes, 251's capitals.
- 252 (Claude): "the talk bubble needs a fix", "its out of place" (asked which and what: her speech box, both its
  place and its look). Nothing was on screen to look at, so both boxes she speaks from were done. THE ANSWER PANEL
  (`Owl.panel`, the AI's answers): his saved place was {0, 965}, just above the old box; the arch stands 37 higher,
  so long answers lay across its crown. With the arch up it now docks on top of the arch (BOTTOMLEFT at the arch's
  TOPLEFT + 82k - 2, +3: left edge on the arch's, growing upward) and wears `am_tooltip` (`P.Dress`, `P.skin`; its
  own ground and lines go clear). A drag sets `aiPanelDock = false` and his own place rules again; `/owl panel
  reset` docks it. `P.Place()` now runs at each opening. THE OLD TEXT BOX (pal.bubble, style "ocarina", her own
  remarks): it stood beside the box, which is out of sight and not the arch's size; it now stands 7 from the
  arch's own stone (`Owl.arch.Edges()`: left, right, top, foot of what is drawn) and wears `am_tooltip` too
  (`T.skin`), its mark lilac. Rig: harness-roost covers Edges and the panel. NOT yet seen in the game, and which
  of the two he meant is not known.
- 251 (Claude): 249 and 250 SEEN after his restart ("look"). The arch stands round Nel with Royal Eclipse behind,
  both lanterns, coin and bag room on its plate (76 and 18), her own perch in place of the stone; the fit is right.
  The quest list's title is above the band's line in MORPHEUS (the face exists in this game), the lilac quest
  picture beside it, the lone "Quests" line gone and the list starting under the band. Two things seen: the small
  round owl button (most likely `OwlHUDTalkButton`, placed by him at the old box's corner) now lies over the left
  end of the arch's plate (told him, not moved); and in MORPHEUS the small d and s read badly ("Deeð8"), so
  `M.NAME` is now "DEEDS" (code only, /reload). NOT yet seen: 251's capitals.
- 250 (Claude): NEL'S ROOST, the amethyst arch (his zip `OwlHUD-Nels-Roost.zip`, ChatGPT's art; sources and its
  note in `art/amethyst-roost/`, converter `tools/convert-amethyst-roost.py`). NEW FILES, so a full game restart:
  `am_roost_arch/c1/c2/c3/lantern/perch.tga`, `marks\art4.ogg` (`K.RoostArt()`, `OwlHUDDB.artSeen4`), `m250.ogg`
  (MEDIA_BUILD 250). The pack's coin and bag are the expansion's `am_icon_coin/bag` again (checked), not rewritten.
  What was there: `OwlHUDBox` (the "roost box": borders and backdrops, measured round `OwlHUDPerch`, her friends'
  owls and her trophies) and `OwlHUDStatus` (the row under her: bag room, a half-dial with the hour, coin). Now,
  with Royal Amethyst and the pictures found: `OwlHUDArch` (strata BACKGROUND, parent UIParent, hung from her
  frame: the art's square of 512 has her 256 square at 128,139, so the arch is twice her width, TOPLEFT at
  -128k, +139k with k = her width / 256) carries scenery, arch, two lanterns (118 and 356, 130; 38 x 100) and the
  perch stone (174,372; 164 x 37; hidden while `Owl.PerchWorn()`). The old box goes on measuring with alpha 0
  (`Owl.arch.on`), so everything that asks about the box still works; weather inside the box is not seen. Status
  lays coin (gold) and bag room (lilac, red when nearly full) on the arch's plate in ivory numbers, no dial (its
  tooltip still gives the hour). `OwlHUDDB.roostArch = false` puts the box back; `OwlHUDDB.roostScene` c3 (default)
  | c1 | c2. `/owl arch`, `/owl arch scene`; Settings group "Her roost" (added beside Status, because
  `Owl.moreSets` does not exist yet where the box's code runs). Rig: `tests/harness-roost.py`. NOT known: how
  her friends' owls and the trophies row sit against the arch; the small round badge at the old box's corner.
  NOT yet seen in the game. 249 was not seen either before this went on.
- 249 (Claude): "lets fix where it says quest on screen and name it something else in diff font". Seen on a
  screenshot: the expansion's tracker panel has a line under its header band and it ran through the title, and
  "Quests" stood twice (the title, and the grey name of the one group all quests share: this Questie's
  `TrackerUtils._GetZoneName` returns `l10n("Quests")` when the list is not sorted by zone). In `M.Polish`: the
  title reads `M.NAME` ("Deeds  32 / 40"; "Deeds +" folded) in `M.FACE` (Fonts\MORPHEUS.TTF, same size, set after
  each of Questie's SetFont + SetText through the SetText hook; `M.faceWas` to give it back); the label is now
  taken from `Questie_HeaderFrame.trackedQuests.label` (the region search is the fallback); with `K.More()` the
  small picture `Questie_HeaderFrame.questieIcon` is raised `M.RAISE` = 10 (its SetPoint is hooked, since Questie
  re-anchors it at each drawing; the title and the fold button hang from it) and wears `am_icon_quest` in lilac
  (`M.iconWas`); the lone group line (`linePoolN`, mode "zone", text exactly "Quests") is folded to 1 high with its
  word clear and its button hidden, through a hook on each line's SetHeight (`line.owlHook`, `line.owlFolded`).
  "Quests +" and zone names are left. All given back when the polish goes off. The name is my pick; he may want
  another. NOT known: whether this game has Fonts\MORPHEUS.TTF (if not, the face stays Questie's). Rig:
  harness-map covers every case above. NOT yet seen in the game.
- 248 (Claude): "working on roost box the rest good to go": the rest of the Royal Amethyst pieces, code only
  (/reload; every file was already loaded). He said of 247 "it looks amazing" (not screenshotted). LOW HEALTH:
  `K.LowMake(parent, size)`, `K.Low(t, unit, cur, max, dead)`, `K.LowPeek(t)` in the look module: `am_low` tinted
  red, pulsing under 35 in a hundred; when the game hides the numbers it asks `UnitHealthPercent(unit, true,
  curve)` with a curve from `C_CurveUtil.CreateCurve` (1 under 0.35, 0 above) and hands the answer to SetAlpha
  unread (`K.lowHow` = "curve" | "refused" | "no curves"; NOT known whether this game has curves). On his own plate
  the mark sits between the bar's point and the stone (`f.low`, LEFT of it 15 past the bar; 29 units clear there,
  measured on a screenshot), and it shows once for 12 s after the first reload (`OwlHUDDB.lowPeek = 248`) so its
  place can be seen. On party plates it lies over the far end of the health bar. SHIELDS: a party plate shows
  `am_role_tank/healer/damage` in place of the level where `UnitGroupRolesAssigned` says TANK/HEALER/DAMAGER
  (`f.roleArt`, `f.roleFile`; the level and its stone otherwise). CLEANSE: the teal badges wear `am_cleanse` at 1.36
  of the badge in place of the soft glow. COMPASS: SKIN `compass` (3 pieces of `am_compass_strip`, laid 24 past each
  end), the flat ground and its two lines stand down, the notch is the top and the foot of `am_compass_notch`.
  WHEEL: `W.LINE` names a line picture for the Menus ring, Emotes, Menus and Back (`b.line`; lilac, gold when lit,
  26 across). NOT wired on purpose: `am_roost` and `am_counter` (his owl box already shows bag space, the clock and
  gold inside it, and he is redrawing that box); the bag, coin and clock line pictures wait for it too. New flags
  are read with rawget, because the rigs' made-up frames answer every unset field with a function. Rigs:
  `tests/harness-low.py` (new), the frames and party rigs report marks and shields, `run-both-art.py`'s stub counts
  them. The compass strip and the wheel's pictures were checked with one-off variants of their rigs (not kept).
  `tools/mock-amethyst-248.py` draws the preview sent to him (a mock, not the game). NOT yet seen in the game.
- 247 (Claude): 246 SEEN after his restart, every piece in place (chat panel with tab pills, XP track with the level
  in its left end and the stone on the earned end, the zone pill, the tracker panel, the Settings button with its
  cog). SECOND BATCH ("yee next!"), all by /reload since the files are loaded: tooltips wear `am_tooltip`
  (`tip.owlSkin`, the game's NineSlice made clear; hidden again when her tooltips are off); the game's target cast
  bar gets `am_cast_track` behind it (`bar.owlTrack`, in F.Clamp); `K.Round(b, file)` puts her round buttons on the
  expansion's plates with her tinted ring standing down: emote buttons and the whistle on `am_emote`, the wheel's
  places on `am_wheel_slot`, the chosen place lit with `am_shortcut_on`. NOT yet seen. Still not wired: roost,
  counter, meter, seal, quest_focus, divider, wheel centre, services, 20 icons; role shields, cleanse ring,
  low-health arrows, compass strip, menu buttons, portrait/prompt rings, bevelled bar fill.
- 246 (Claude): the expansion's FIRST BATCH is wired ("perf go ashead"). `K.More()`: Royal Amethyst in use and
  `art3.ogg` plays (`OwlHUDDB.artSeen3`). `K.Piece(f, box, name, layer, sub, x0, y0, x1, y1)` lays a picture at any
  size with its corners kept (nine textures of one file by tex coords, or three for a pill; `K.SKIN` holds each
  picture's cuts and scale) and returns its textures. Both modules' `Lines(..., skin, back)` use it, so a box's
  pieces are shown and hidden wherever its gold lines were:
  chat panel (`am_chat`, the plate 31 taller for the tab band), a pill behind each chat tab (`am_tab_active` for the
  front one, `tab.owlPills`), the typing line (`am_entry`), the quest list (`am_tracker`), the zone plate under the
  map (`am_clock`, words 17 in from the stones), the Settings and Wheel buttons (`am_shortcut`, `am_shortcut_on`
  while pointed at, `am_icon_settings` / `am_icon_wheel` in lilac), and in Journey.lua her XP bar: `am_xp_track`
  400 x 25 at the foot, the bar 300 x 11 inside it (`am_xp_fill`, violet), `am_xp_rested` striped ice-blue,
  `am_xp_tip` riding the earned end, level and percent in the track's left end, kills to go at the bar's right.
  MEDIA_BUILD 246 (`m246.ogg`): he is asked to restart. Mocked to scale (`tools/mock-amethyst-expansion.py`); NOT
  yet seen. NOT wired yet: tooltip, meter, roost, counter, emote/service/wheel slots and centre, cast track, seal,
  quest_focus, divider, the other 20 icons; and from the first pack: role shields, cleanse ring, low-health arrows,
  compass strip, menu buttons, portrait/prompt rings.
- 245 (Claude): 243 and 244 SEEN on a Twilight Raider (an ordinary enemy): the nameplate line snug above and below,
  the level circle and the target plate's gem both showing 39 in GREEN with a green ring (the classic rule), the
  plain plate with the red ring. The line stood two units wide on the right and one on the left: `N.Lay` is now
  l, r, t, b = 1, -2, -10, -11.5. Still unseen: any of the four kind plates, the quest disc on a nameplate.
- 244 (Claude, art by ChatGPT): `OwlHUD-Final-Targets.zip`: the four kind plates redrawn "so it apparent" (elite: an
  orange ring with horns; rare: ice-blue with diamonds; boss: magenta, spiked, a crowned owl, trim along the body;
  pvp: red with crossed swords), same names, 512 x 128, window still 63.5,63.5 r 49, crest from 420 (boss 330).
  Converted over `am_frame_elite/rare/boss/pvp.tga` (the PC's four were verified as the ones from 237 first; sources
  and its note in `art/amethyst/`, `For-Claude-targets.txt`). Its note, done in code: no rim of hers over a kind's
  plate (her tinted ring's alpha 0 and the spiked ring hidden while `f.artFile ~= "frame"`); a hostile player gets
  `am_pennant` + `am_skull` under the plate (69 x 69 at 68,68 of the turned picture, shown only on the pvp plate);
  a boss's whole plate is 1.25 larger about its portrait (`F.Boss(f, on)`: scale and point changed out of a fight
  only, `f.bossWant` waits for PLAYER_REGEN_ENABLED, `Place()` forgets it). A "??" enemy (level <= 0) counts as a
  boss. Rig: harness-frames now has O.On, a movable target and the kinds. NOT yet seen. The four pictures are
  existing files changed in place: a /reload may show them, a full restart surely does.
- 243 (Claude): 242 SEEN and it DRAWS: on a targeted Young Paletusk the gold line stands round the painted bar and
  the level circle "36" at its left end. So the rule for nameplates in this game is settled: a child of the PLATE,
  `SetAllPoints(skeleton bar)`, bar level + 3, pieces anchored to the skeleton bar and moved by `N.Lay`'s offsets.
  (241's version, laid over the whole plate at plate level + 10 with a box frame, drew nothing.) The line was a
  little loose, so the offsets are re-measured: l, r, t, b = 0, 0, -10, -11.5 for every plate. Level colours:
  `GetCreatureDifficultyColor` called a 36 grey for a 45 while the game's name box wrote it green, so
  `Owl.LevelColor` uses the classic rule alone. Also SEEN: 236's name box for an enemy, in her tooltip colours.
  Not yet seen: the quest disc on a plate, an elite's ring, the plates of enemies that are not the target.
- 242 (Claude): 241 SEEN: 239's bar trough is right (the gold bevel round the target's health bar, lighter empty
  parts), and 241's nameplate pieces showed NOTHING (child of plate laid over the plate at plate level + 10, pieces
  on a box frame). Which of those three changes hid it is not known. 242 goes back to 223's recipe exactly (child of
  plate, `SetAllPoints(skeleton bar)`, bar level + 3, pieces anchored to the skeleton bar) and only moves the pieces
  by offsets (`N.Lay(o, mine)`: l, r, t, b = -1.5, -0.5, -9.5, -12.5; target -4, 2, -8.5, -13.5; circle 11 left,
  disc 12 right). If hers is not in sight on the target it prints one "np2 ..." line itself (plate / hers in a few
  words, N.err), and an error while making her pieces prints "np2 ... could not be made". He is having ChatGPT redo
  the elite / rare / boss / pvp plates "so it apparent": they drop in if they keep 512 x 128, the round window
  centred 63.5,63.5 radius 49, and the names plate_elite / plate_rare / plate_boss / plate_pvp.
- (no build number: files only) **Royal Amethyst expansion**, sent 22 Dec as `Amethyst-Full.zip` ("when ur ready").
  Its RoyalAmethyst folder is byte-for-byte the 42 already in. Its AmethystExpansion folder is 49 NEW pieces plus
  ChatGPT's layout note (sources and note in `art/amethyst-expansion/`, converted by
  `tools/convert-amethyst-expansion.py`): panels (chat 1024x512, tracker 512x512, tooltip, meter, roost), bars
  (xp_track/fill/rested/tip, cast_track/fill, meter_fill), chat tabs (tab_active, tab_idle) and typing line (entry),
  round buttons (shortcut, shortcut_on, emote, service, wheel_slot, wheel_center), pills (clock, counter, services,
  quest_focus), divider, a white seal triangle, and 22 white line icons (icon_*). All are converted to
  `Media\am_<name>.tga` and ARE ON HIS PC with `marks\art3.ogg` (the probe for "the game has been started with them
  there"), but NOTHING IN THE CODE USES THEM YET and MEDIA_BUILD was not raised, so he has not been asked to restart.
  Next: wire them (chat panel + tabs + typing line first, then the XP track, the quest list, the round buttons and
  wheel, the cast bar), guarded by a probe on art3.ogg, raise MEDIA_BUILD, and ask for one restart.
- 241 (Claude): the nameplate answer. 240's probe printed (read off his screen): every frame under the plate's
  UnitFrame, its health bar and hers included, is `shown=y seen=n` (IsVisible false), effective scale 0.74 on a
  target. THE NAMEPLATE YOU SEE IS PAINTED BY THE GAME, NOT BY THOSE FRAMES: they are a skeleton. So anything
  parented under UnitFrame never shows (229, MelloUI's pattern), a child of the bar never shows (226), and a child of
  the plate anchored to the skeleton's bar shows in the wrong place (223). From 223's screenshot, on two plates: the
  painted bar's middle is 11 below and 1 left of the skeleton bar's middle; painted size 117 x 16 (122 x 18 on the
  target). `Over()` now makes hers a child of the plate with `o.box` laid there, and every piece hangs on the box
  (level circle 11 left of its end, quest disc 12 right: the game paints its bar over hers). `N.Fill` sizes the box
  for the target. The probe no longer runs by itself (`/owl npprobe`, `/owl npprobe auto`). NOT yet seen: expect to
  nudge the 11 / 117 x 16 by a unit or two from the next shot.
- 240 (Claude): 239 SEEN loaded, and its probe said nothing with a Young Paletusk targeted and its plate up. The
  probe only ran if `PlateOf("target")` answered at the instant of targeting and was silent otherwise. Now the wish is
  kept (`N.wantProbe`) and the driver puts the question once the target has a plate, or after four seconds says
  "np: no plate for the target" with what `C_NamePlate.GetNamePlateForUnit("target")` gave, whether it is forbidden,
  how many plates are in sight, how many of hers are made, and the plate's `namePlateUnitToken`. If THAT line is what
  comes, `PlateOf` is refusing the plate (the lock-on star in Classic.lua anchors to the same plate without asking
  IsForbidden and shows), and that is the whole reason nothing of hers has drawn. 239's trough is unseen still
  (his bars were full in the shot).
- 239 (Claude): two "look"s on 22 Dec, in and after a fight. SEEN: 238's chat tabs (General, Combat Log, Chat,
  party, Guild above the box); the Amethyst target plate turned round on a hostile beast (red ring, level on the gem,
  name, 7%, "! QUEST: LOOT", the Hammer notch); 236's name box counted 1,221 let through. The "37" over the enemy in
  the first shot was the game's floating damage number across the lock-on star, not hers.
  Fixed: the bars' empty part was as dark as the plate picture (his own bar at 72% read as a bar that just stops):
  hp/mp backgrounds are a lighter indigo on player, target and party plates with either later set, and with Royal
  Amethyst the health bar lies in `am_bar_back` (f.hpBack, drawn so its straight inside is exactly the bar).
  STILL NOT SHOWING: her nameplate pieces (line, level circle, quest disc), on the target and on a far plate alike.
  `N.Probe()` (twice a session on targeting an enemy with a plate; `/owl npprobe`) says in chat, as "np ..." lines,
  the plate's and unit frame's children with shown / seen / alpha / scale / size / level, the bar's parent chain, and
  how hers stands; kept in `OwlHUDDB.names.probe`. An error while her pieces are made is kept in `N.err` and said
  there. Read those lines (screenshot or saved settings) before the next attempt.
- 238 (Claude): "look" on 22 Dec, after the restart. SEEN: Royal Amethyst is live and fits (his plate with the gem
  under the portrait, bars inside the body; minimap ring with its N; quest list, zone plate and chat box in gold and
  lilac lines; star sockets; party not grouped, no target: the kind plates, party plate and nameplates are still
  unseen). SEEN too: the game does shade (235's borders and the XP bar's fill come out as fades).
  NOT fixed by 233, found now: no chat tab in any shot. Cause read from MelloUI's files and saved settings: its Chat
  module is still on with `tabsOnMouseover = true` (and `hideEditBox = true`), which keeps the tabs clear until the
  pointer rests on the chat and fades them in. `C.TheirTabs(true)` switches that one setting off with
  `MelloUI:NotifySettingChanged("Chat", "tabsOnMouseover", false)` (out of a fight; `OwlHUDDB.chat.theirTabs` marks it
  as hers to give back, `.tabsHow` says what happened). The rest of MelloUI's Chat module still runs (short channel
  names, typing line hidden until typed in, its Fader with show_chat = always): taking the chat off MelloUI entirely
  means disabling its "Chat" module and doing short names ourselves. A dark red square stood left of the LT+RT buttons
  in one shot and was gone a minute later: not traced, nothing of ours draws one there.
- 237 (Claude, art by ChatGPT): **Royal Amethyst**, a third art set. Christian sent `Royal-Amethyst.zip` ("and the new
  concept"): 42 PNGs, purple and gold, with ChatGPT's own note of where things sit (kept with the sources in
  `art/amethyst/`, `For-Claude.txt`; converted by `tools/convert-amethyst.py` to `Media\am_*.tga`, 43 files). The art
  choice is now a table, `K.SETS` (mn, am): each set carries its plate window (am: 63.5,63.5 radius 49 -> scale 0.637;
  party 0.359), its border colours, and am its `kinds` (frame_elite / frame_rare / frame_boss / frame_pvp: the target
  plate's picture follows the target's kind, pvp for a hostile player) and `gem` (the level sits on am_gem).
  `K.art` is the set in use; `K.mn` is true for either later set; `K.Pick()` takes the newest set whose silent sound
  plays (`art2.ogg` -> `OwlHUDDB.artSeen2`), `OwlHUDDB.art` = nil | "midnight" | "first"; `/owl art amethyst | midnight
  | first | force`; the Settings line `arttoggle` steps through the three and reloads. MEDIA_BUILD 237 (`m237.ogg`).
  Wired with Amethyst on: everything Midnight wires (same proportions for ring, dot, star, elite ring, map ring) plus
  the kind plates and the gem. Converted and installed but NOT wired yet (they need layout work and a look in the
  game): am_bar_back / am_bar_fill (bevelled bars), am_role_tank/healer/damage, am_cleanse, am_low, am_compass_strip /
  am_compass_notch, am_menu_idle / am_menu_selected, am_panel_frame, am_portrait_ring, am_prompt_ring, am_slot_back,
  am_sweep, am_star_mark, am_pennant / am_skull, am_pill2, am_bracket, am_xp. NOT yet seen (needs a full restart).
- 236 (Claude): "i lost my tool tip when hovering over enemies and stuff could u make me one". Cause, read from his
  saved settings: the tidy screen set `worldTips = false`, which closes every box naming something in the world while
  the controller is in his hands (`tipsWorld` 3,420 closed). Now a creature's or a person's box is let through out of
  a fight (`tip:GetUnit()` names a unit, or a mouseover unit exists): `OwlHUDDB.unitTips ~= false`, `/owl unittips`,
  Settings line under Tidy screen; counted in `OwlHUDDB.tipsUnit`. Boxes for things stay shut; in a fight nothing
  comes up, as before. The box is the game's own in her tooltip colours (Owl.tips). NOT yet seen.
- 235 (Claude): "for now try to match the color scheme on some elements like chat box". 234 was SEEN first (he had
  restarted): the feathered plate, the ornate minimap ring with its N, the star sockets and the sky behind chat and
  quests all stand where the mock put them. The plain boxes still had one thin gold line, so with Midnight on they
  wear its colours, by code only: `K.Border(f, box, layer, sub, small)` (a 2-thick gold line shaded corner to corner,
  inside it a fine blue-to-violet line with magenta down the right, a soft glow inside top and foot; `small` for a
  one-line box: the two lines only) and `K.Shade(texture, orient, a, b, keep)` (SetGradient with colour objects, else
  SetGradientAlpha, else one middle colour). Both modules' `Lines()` hand over to it: chat box, its typing line (small),
  quest list, the zone plate under the map (small). Journey.lua: her XP bar's fill is shaded blue to violet.
  NOT yet seen. Whether this game shades at all is unproven: if the lines come out one flat colour, that is the
  fallback speaking.
- 234 (Claude, art by ChatGPT): the **Midnight** art set. Christian sent `Midnight.zip` (13 PNGs drawn to the brief of
  20 Dec; sources kept in `art/midnight/`, converted by `tools/convert-midnight.py`, to-scale mock by
  `tools/mock-midnight.py`). All 13 were the right size, transparent, and white where they are tinted. They are a
  SECOND set beside the first: `Media\mn_*.tga` where the first set has `lk_*.tga` (mn_icons, mn_tail, mn_pill, mn_plate
  are copies of the lk_ ones, so `K.LK .. name` works for either). `K.Pick()` (called by `K.Ready()`) switches
  `K.LK` to `mn_` and sets `K.mn` once the silent `Media\marks\art1.ogg` plays (the game was started with the files
  there), remembered in `OwlHUDDB.artSeen`; `OwlHUDDB.art == "first"` keeps the first set. `K.Midnight()` asks.
  `/owl art midnight | first | force`, Settings line `arttoggle` under Your screen (reloads by itself).
  MEDIA_BUILD is 234 (`m234.ogg`): the restart notice shows until the game is started again.
  Fitted in with Midnight on: ring/dot/glow/badge everywhere (same proportions as the first set: ring 0.86-0.96, dot
  0.81); `mn_frame` as the player and target plate (0.66 scale, ring window centred 58.6,69 of 512x128 on the portrait;
  target's turned round by tex coords; the plain box and lines hidden; the tinted ring only shown when not gold);
  `mn_party` on party plates (0.372; cleanse rows start 24 out, not 6); `mn_mapring` round the minimap ((w+1.7)/0.84, a
  gold N on its top disc, zone plate 26 below); `mn_elite` as the elite ring (plate PORT+30, nameplate 36);
  `mn_quest` as the nameplate quest disc; `mn_star` as the controller buttons' socket (S*1.236); `mn_sky` behind the
  chat box and the quest list. NOT wired: `mn_xp` and `mn_bracket` (plain white shapes, the same as what the code
  draws already). Rig fixes: harness-frames and harness-padbar answered `f.dressed` with a function, so their dress
  code had never run in the rigs; it does now. `tests/run-both-art.py <rig>` runs a rig with each set;
  `tests/harness-art.py` checks the choice. NOT yet seen in the game (needs a full restart).
- 233 (Claude): "the chat thing look when i hover ... it takes a lil for it to appear": in two shots of the chat
  (mouse away, then hovering) no tab was in sight at all; the game shows chat tabs only after the mouse rests on the
  chat. `C.Tabs2(true)` raises the game's `CHAT_FRAME_TAB_SELECTED/NORMAL/ALERTING_NOMOUSE_ALPHA` (1 / 0.8 / 1), calls
  `FCFTab_UpdateAlpha` on every window and restores them when her chat goes off; the tick also lifts a shown tab's
  alpha if it is below that. NOT yet seen.
- 232 (Claude): "how do i get this thing on the left side to go away": the game's `CompactRaidFrameManager` (the
  tall strip with a button at the left edge while grouped) came back when MelloUI's GroupFrames went off; it joins
  PartyFrame and CompactPartyFrame in the party module's `GAMES` (driven to "hide" while her party plates stand).
  SEEN in that shot: her party plate with a real member again (Sir, 41, 79%). No enemy was close: 229-231 still unseen.
- 231 (Claude): "colors for the enemies like green grey red or normal based off level": `Owl.LevelColor(level)` (the
  game's `GetCreatureDifficultyColor`, else the classic rule) colours the level number and its circle's ring on the
  target plate (hostile targets) and on the nameplates. NOT yet seen. Still unseen too: 229's nameplate layer, 230's
  elite look.
- 230 (Claude): "a quick design for elite enemies and stuff cus i didnt notice i fought one". Target plate: on an
  elite / rare elite / rare / world boss the portrait wears a second wider ring (`f.eliteRing`, orange / silver-blue /
  red), the plate's line is 2 thick, and ELITE / RARE ELITE / RARE / BOSS is written in that colour over the plate
  beside the quest tag. Nameplates: a second ring round the level circle in the same colours (`o.kindRing`), if the
  229 layer shows at all (still unseen). NOT yet seen.
- 229 (Claude): 226's child-of-the-bar overlay SEEN on a close target's plate: NOTHING of hers showed (no line, no
  circle, no quest disc), and no error was printed. So: child of the plate = drawn but a bar's height off; child of
  the bar = not drawn. 229 copies what MelloUI's Nameplates.lua does for its quest icon (lines ~2795-2815): a layer
  frame child of `plate.UnitFrame`, SetAllPoints(unitFrame), frame level = the health bar's + 5, pieces anchored to the
  bar. Also: Hammer of Justice joins the bubble and Lay on Hands off the cooldown row (his "yes"); the row is
  Judgement, Holy Strike, Consecration. SEEN in the same shot: a real party member on her party plate (Castironpan,
  36, 100%, class-coloured name), the first real one. 229 NOT seen.
- 228 (Claude): 227 SEEN: the cooldown row where he put it, Judgement and three larger circles; their rings just
  touched, so the step is 54 (was 46). The nameplate fix of 226 could NOT be judged: the only enemies in view were far
  off and showed a name only, no bar. Needs a look with an enemy close.
- 227 (Claude): he dragged the cooldown row to where he wants it ("i like it around all my stuff"; left of his
  character in the last shot) and asked for his rotation only, a little larger. HUD.lua: Divine Protection and Lay on
  Hands are off the row unless `OwlHUDDB.cuesExtra` (`/owl cuesextra`, Settings); the small circles are 38 (were 30),
  step 46. Left on it: Judgement, Holy Strike, Consecration, Hammer of Justice (a stun, not rotation: asked him).
  His dragged place is kept (nothing here writes `pos`). NOT yet seen.
- 226 (Claude): 225's chat lines READ off his screen: `plate refused,refused 140x28 L100 | uf ... 140x28 L2`,
  `box ... 116x13 L2 | bar ... 116x13 L2 | hers ... 116x13 L5`, `sb 1.1* shown 116x13 L2`, `sb 2.1 hid 116x6 L102`
  (the cast bar). Every GetLeft/GetBottom on a nameplate piece is refused: nameplate POSITIONS cannot be read by an
  addon in this client, and a frame parented to the plate and anchored to the bar is drawn somewhere else than the
  bar. Her overlay is now a child of the bar itself (`CreateFrame("Frame", nil, bar)`). The measuring print is gone.
  Also SEEN in that shot: the "!" quest disc on a nameplate and "! QUEST: LOOT" over her target plate. 226 NOT seen.
- 225 (Claude): after a second clean reload her nameplate line and circle are STILL one bar's height above the
  visible bar, with her lower line hidden behind that bar: so the visible bar is another frame than
  `HealthBarsContainer.healthBar`, drawn at a higher level. 224's `names.diag` was never written (one failing read
  inside a single pcall lost it all). 225 reads each value on its own and PRINTS the measurements to chat ("np ..."
  lines, once, for the target's plate): plate, uf, box, bar, hers, and every StatusBar under the unit frame with level
  and whether shown. Read them from a screenshot of the chat, then anchor to the right frame.
- 224 (Claude): 223 SEEN in a fight (after ONE reload): the level circles and rim are drawn, but one bar's height
  ABOVE the bar that is visible, and thinner than it; a faint second level number sits in that upper strip. Guess:
  MelloUI's own painted plate (its custom plate size) still stands until a second reload and the game's real bar is
  the thin strip. Asked him to reload again. 224 writes each piece's screen rect to `OwlHUDDB.names.diag` (plate, uf,
  box, bar, hers, fill, shown children) for the target's plate. Also SEEN in that shot: the target's game-drawn badge
  row under her target plate (three badges) for the first time, the party sample gone after reload, MelloUI's race bar
  gone, the brackets on the controller bar at rest.
- 223 (Claude): her nameplates ("ours of course"), `Owl.names`, "-- ---- her nameplates ----", `OwlHUDDB.names.on`
  (once on a tidy screen), `/owl namestoggle`. Learned from MelloUI's Nameplates.lua: Forever's own nameplate already
  draws the health numbers and percent, the cast bar and crowd-control icons; MelloUI only adds to it. So hers is a
  dress on the game's plate, nothing replaced or hidden: on each attackable unit's plate
  (`plate.UnitFrame.HealthBarsContainer.healthBar`, `plate.namePlateUnitToken`, never a forbidden one) a child frame
  with four rim lines (gold; 2 thick on the target; orange/red by `UnitThreatSituation` when it is not secret), the
  level in a circle at the bar's left end, a gold "!" disc at its right end when `O.QuestKind(unit)` says a quest needs
  it (asked on add and half a second after QUEST_LOG_UPDATE, not on the half-second look). MelloUI's `Nameplates`
  module off through its own switch (`names.took`). So of the losses I listed to him only MelloUI's own threat
  colours, hide-at-full-health and plate sizes go; the health number STAYS (it is the game's). Test:
  tests/harness-names.py. NOT yet seen: needs a look in a fight.
- 222 (Claude): cleanse badges on her party plates: `ROWS.party1..4` (unit partyN, group "cure" HARMFUL|RAID, max 3,
  size 24, teal glow), placed by `R.Apply()` TOPLEFT at each `OwlHUDPartyN`'s TOPRIGHT 6, -8 while `party.on`
  (and `party.cure ~= false`); `P.Apply()` calls `Owl.rows.Apply()` once the plates stand; GROUP_ROSTER_UPDATE asks
  each for its auras again. NOT seen (needs a group and a curable debuff). Enemy nameplates: NOT begun; a mock-up
  (look/nameplate_options.png) and what would be lost from MelloUI's (health numbers, threat colours, plates hidden
  at full health, its debuff/cc icons) were put to him first, since nameplates matter most in a fight.
- 21 Dec, 00:54 (Claude): he confirms 220/221 in his game by word, not by my screenshot: the quest tag on the
  target plate, her tooltips, and the Party and Guild chat tabs are "all there", and he likes them. Standing as of
  build 221: hers are the minimap, quest plate and title, chat box and tabs, plates with level circles and quest tag,
  party plates, cooldown row, buff rows, controller bar with brackets and letter discs, experience bar, tooltips.
  Off: Chattynator (unticked by him), MelloUI's MinimapPanel, Services, QuestTracker, Reminders, GroupFrames, Tooltip
  modules and its race bar. Still MelloUI's by his choice: the bag window (he needs its sorting). Still MelloUI's and
  untouched: enemy nameplates, action bars behind her controller bar, stance/micro/bag strips (tucked).
- 221 (Claude): "2nd dps meter gone plz": MelloUI's race bar ("Current DPS", its Meter module's setting `bar`) off
  once through `MelloUI:NotifySettingChanged("Meter", "bar", false)` (`raceStep`; Settings line / `/owl racebar` flips
  it). Bags: he keeps MelloUI's bag window ("i need sorting so mello"); ours would need its own sorting. And "those bag icons are gone if i wanna switch out my bags": the tucked corner comes out for 20 s
  from her wheel (Menus, "Bag slots": `Owl.corner.Reveal(20)`, `K.revealUntil`); pointing at the corner still works.
  NOT seen.
- 220 (Claude): 218/219 SEEN in his game mid-fight: three sample party plates down the left edge; the face
  buttons' letters on coloured discs clear of each other with RT's bracket gold; side bars out in the fight; level
  circle on the target plate; quest list and meter faint. Also seen: MelloUI's "Current DPS" bar top-left in a fight
  (`MelloUIMeterBar`), a second meter; asked him. New: (a) her tooltips (`Owl.tips`, `OwlHUDDB.tips.on`, `/owl
  tipstoggle`): MelloUI's `Tooltip` module off through its own switch, the game's tooltips painted night-blue with a
  gold rim (hook on `SharedTooltip_SetBackdropStyle` + OnShow of GameTooltip and kin: NineSlice SetCenterColor /
  SetBorderColor). (b) "i lost enemy health bar to the side and that told me if it was a quest or not": QoL.lua
  exposes `O.QuestKind`; the target plate shows a gold tag over its far upper corner: "!  QUEST: KILL / LOOT / QUEST".
  Bags NOT begun: MelloUI's BagWindow sorts by kind (his own order and placements); the game's plain grid would lose
  that, so he is asked first. NOT yet seen.
- 219 (Claude): Paul left the group before 218 could be looked at. Settings line "Party plates: show a sample of
  you" (`/owl partysample`, `P.Sample`): the first three plates take unit "player" until switched off or reloaded.
- 218 (Claude): his picks "1 2 then 4" (party frames, health twice, then bags/tooltips). (1) Her party plates
  (`Owl.party`, "-- ---- her party plates ----", `OwlHUDDB.party.on` set once on a tidy screen, `/owl partytoggle`):
  four `SecureUnitButtonTemplate` buttons `OwlHUDParty1..4` (unit partyN, left click target, right click menu,
  `RegisterUnitWatch`), TOPLEFT 14, -330 stepping 52 down the left edge over Nel's box; round portrait, level circle,
  name in class colour, health bar with % (secret values handed to the bar, `UnitHealthPercent` for the text), thin
  power bar, Dead/Offline, alpha 0.55 out of range. Made only out of a fight. MelloUI's `GroupFrames` module off
  through its own switch (`party.took`); `PartyFrame`/`CompactPartyFrame` driven to "hide". No cleanse badges on the
  party yet (offered). (2) `OwlHUDDB.sidesFight` (set once, `/owl sidesfight`): QoL.lua's side bars show only in
  combat, no longer for a mere target. Test: tests/harness-party.py. NOT yet seen. (4) bags and tooltips: not begun.
- 217 (Claude): he meant the A/B/X/Y letters ("a x and all that look close to each other", "over lapping on other
  circles"), though he likes 216's LT/RT brackets. Each letter now sits dark on a disc of its button's colour
  (`b.keyDot`, lk_dot 20) on the outer edge of its own star: Y over the top star, B right of the right one, A under
  the bottom one, X up and to the left of the left one (straight left is the D-pad's right star). The star's ring
  takes the button's colour while its set is held. The bracket sits 6 lower to clear A's disc. NOT yet seen.
- 216 (Claude): controller bar, "the letters for buttons kinda look confusing for which it goes to": each trigger's
  name (LT, RT, LT+RT) is larger (FRIZQT 13 outline; 18 on the small both-triggers set) and stands in the middle of
  a bracket under its whole set (`g.bracket`, four lines), lilac at rest and gold while held. NOT yet seen.
- 215 (Claude): 214 SEEN: her experience bar (violet, teal rested part, gold line, "Lv 44 85%" over it) and the quest
  list's title "Quests 29 / 40" with dimmed buttons. The chat tabs could not be seen (the game fades tabs with the mouse
  away; `chat.tabs` in SavedVariables will say). `chat.diag` from 212/213 read: every step answered, scale 1, but
  "left=31": the game keeps ChatFrame1 31 from the left edge, so `C.Held()` found it moved and placed it again each
  time (the hitching). `WANT.x` is 31 now. Seen too: he is grouped, and MelloUI's party frames stand over Nel's
  speech bubble by her roost box (told him; not changed).
- 214 (Claude): his picks 1, 2, 4 of the next list (5 is a look in a fight). (1) Her own experience bar
  (`OwlHUDDB.xpOwn`, set once on a tidy screen; `/owl xptoggle`, Settings "Her experience bar"): Journey.lua's xpBar
  re-parented to UIParent at BOTTOMLEFT 10, 12, 400 by 7, violet on night-blue with gold lines, rested part teal,
  the level line ("Lv 44  84%  ~N kills") just over it; `MelloUIStatusBar1/2` alpha 0 meanwhile (corners' K.Tick).
  (2) Quest list polish (`M.Polish`, with her quest plate): Questie's title "Questie Tracker: 30/40" reads
  "Quests  30 / 40" (a hooksecurefunc on that FontString's SetText, found among `Questie_HeaderFrame`'s regions);
  `linePool.expandQuestN` alpha 0.5, `linePool.questFocusN` 0.6. (4) Chat tabs (`C.Tabs`, once, `chat.tabs`):
  `FCF_OpenNewWindow("Party")` and ("Guild") with their own message groups, then General in front. NOT yet seen.
- 213 (Claude): 212 WORKED, seen in his game: her chat box against the left edge at full size, letters readable
  ("i like it"). Right after that reload the game stuttered for a few seconds and then settled ("frame stuterring bad
  now ... maybe good now"): most likely the up-to-six placings half a second apart, each making MelloUI write its
  layout. Now at most two placings a session, checked every two seconds. `chat.diag` / `chat.drift` in SavedVariables
  will say what 212 did once he reloads. He chose to untick Chattynator by hand; the code's own switch is unproven.
- 212 (Claude): chat STILL small with 211 loaded (seen). `C.Place()` rewritten: every step its own pcall (one failing
  step used to skip the rest), `MelloUI:ForgetPosition("ChatFrame1")` before and `MelloUI:SavePosition("ChatFrame1",
  f, scale)` after (Core.lua 2875/2912: its layout had the window at scale 0.5 and put it back), a fallback when the
  scale will not move (size, offsets and letters divided by the scale), and what each step answered in
  `OwlHUDDB.chat.diag` (+ `chat.drift` when `C.Held()` finds it moved; at most 6 placings a session). READ THOSE TWO
  from SavedVariables after his next two reloads before guessing again. NOT yet seen.
- 211 (Claude): 209's level circle SEEN on his plate (44 in a gold ring, clear). Chat still small after 210: the
  size took but MelloUI's layout holds `ChatFrame1` at scale 0.5 (its saved UIModifications.positions for Owlishi:
  `ChatFrame1{relPoint:BOTTOMLEFT,scale:0.5,x:308.6,y:252.4}`). `C.Place()` sets scale 1 as well, and `C.Held()` looks
  twice a second and puts it back when another interface has moved or shrunk it (`C.moved` counts); `/owl chat free`
  stops that. MelloUI also has a Chat module of its own (settings Chat.view=minimal); not touched. NOT yet seen.
  (Do not print MelloUI's SavedVariables to the console again: one line of it is tens of thousands of characters.)
- 210 (Claude): her chat box SEEN in his game once he unticked Chattynator by hand (plate and gold line right), but
  "super small": the game's ChatFrame1 came back about 250 by 165 with tiny letters, loose in the lower left. `C.Place()`
  (a second after her look goes on each login, and `/owl chat home`): BOTTOMLEFT 10, 80, size 400 by 280,
  `FCF_SetChatWindowFontSize` 14 on every window, `FCF_SavePositionAndDimensions`. `/owl chat free` stops it. NOT seen.
- 209 (Claude): (1) 208 failed too: AddOns.txt untouched, Chattynator still loaded; he is unticking it by hand
  in the game's AddOns window. `Addon()` now tries DisableAddOn/EnableAddOn with no character, the name and the GUID,
  saves after each and READS `GetAddOnEnableState` after: true only when the list says what was asked. Whether any
  form works in this client is still unknown. (2) Plates: the level stands in a circle of its own at the foot of the
  portrait (`f.lvlDot` lk_dot night-blue 34, `f.lvlRing` lk_ring in the plate's tone 33, number FRIZQT 14): "maybe a
  circle for the level and number on it to see better". NOT yet seen.
- 208 (Claude): 207 did nothing in the game ("i did two reloads nothing"): `chat.on`/`chat.took` were set but
  AddOns.txt still said `Chattynator: enabled` and was last written 10 Dec. `DisableAddOn` alone is forgotten at the
  /reload; `C_AddOns.SaveAddOns()` is called after it now, and each login with hers on and Chattynator still loaded
  switches it off again and says so. NOT yet seen.
- 207 (Claude): her own chat box (`Owl.chat`, "-- ---- her chat box ----"): "i want our own off them completley". The
  chat was Chattynator's (addon, enabled; Prat-3.0 is installed but disabled; MelloUI has no chat module). On
  (`OwlHUDDB.chat.on`, set once on a tidy screen; `/owl chattoggle`, Settings "Her chat box"): Chattynator is switched
  off for the character with `C_AddOns.DisableAddOn` (`chat.took`; the same switch enables it again) and, once it is
  not loaded, the game's own chat windows are dressed every 0.1 s: the art named by `ART`/`CHAT_FRAME_TEXTURES`, the
  tab art and the typing box art at alpha 0; `OwlHUDChatPlate` (night-blue, gold lines) behind the window in front; a
  plate on each EditBox; the front tab's name gold; `ChatFrameNButtonFrame` and the menu/channel/voice buttons alpha 0
  until the mouse is over the chat. Test: tests/harness-chat.py. BLIND: the game's own chat in this client not yet seen.
- 206 (Claude): 205 SEEN in his game (map picture back, ring, plates, corners). One button still peeked from under
  the ring: most likely `MelloUIServicesButton` (a Button child of Minimap, not LibDBIcon's). The mouse-over set now
  also takes any named Button child of Minimap 24 to 40 wide that is not a pin (Questie*, HereBeDragons*, Gather*,
  *Pin*) nor the zoom buttons. 206 NOT yet seen.
- 205 (Claude): 204 SEEN in his game (screenshot, Stormwind): round map in the gold ring, the plate with place and
  time, the quest plate with its gold line, the corners tucked. Three faults mended: (1) the map's own picture was gone
  (a flat night-blue circle with only pins): the filled dot behind the map and `SetMaskTexture("Textures\\MinimapMask")`
  are both out; the rim is a second `lk_ring` tinted night-blue outside the gold one and the game's mask is left alone;
  (2) the addon drawer's count ("13", `AddonCompartmentFrame`) and the addons' round buttons on the ring
  (`LibDBIcon10_*` children of Minimap) wait for the mouse like tracking and the calendar; (3) the quest plate ran off
  the right edge of the screen: it stops two short of it. 205 itself NOT yet seen.
- 204 (Claude): her own minimap and quest plate (`Owl.map`, "-- ---- her minimap and her quest plate ----"; he picked
  neither mock-up, so round, as his badges: "circle shape is nice"). `OwlHUDDB.map.on` (set once on a tidy screen;
  `/owl maptoggle`, Settings "Her round minimap and quest plate"). On: MelloUI's modules MinimapPanel, Services and
  QuestTracker are switched off through `MelloUI:SetModuleEnabled` (those that were on are noted in `map.took` and
  given back by the same switch). Hers show only while MelloUI's are off: the game's minimap with `MinimapCompassTexture`,
  `MinimapCluster.BorderTop`, `.ZoneTextButton`, `TimeManagerClockButton` at alpha 0, `.Tracking` and `GameTimeFrame`
  alpha 0 until the mouse is over the cluster, the round mask, `OwlHUDMapBack` (lk_dot, night-blue rim), `OwlHUDMapRing`
  (lk_ring, gold), `OwlHUDMapPlate` (zone name and time under the map); on `Questie_BaseFrame` a night-blue texture at
  BACKGROUND 7 with four gold lines. Test: tests/harness-map.py. BLIND: written without seeing the game's own
  minimap in this client; needs a look and tuning (sizes, the Questie tracker's place after MelloUI gives it back).
- 203 (Claude): top-left corner under the same `tuck` switch. `LayerSwapMini` ("Current layer") is alpha 0 until
  pointed at. The damage meter at the top left is Details! (`DetailsBaseFrame1` + `DetailsRowFrame1`, two frames),
  not ForeverThreat: alpha 0.25 in a fight, 1 for 20 s after (`K.calmAt`), then 0 until pointed at. The small
  "Details! 1.60.1" text is that window's own version line, shown a while after login. NOT yet seen in game.
- 202 (Claude): bottom-right corner (`Owl.corner`, "-- ---- the corners"). The C-F1/C-F2 buttons are MelloUI's
  stance bar (`MelloUIStanceBar`, his two auras); the strip at the edge is `MelloUIMicroMenu` + `MelloUIBagBar`. On a
  tidy screen all three are alpha 0 until the mouse is over them (`OwlHUDDB.tuck`, `/owl tucktoggle`); alpha only.
  New ring "Menus" on her wheel (`W.MENUS`, `W.Page("menus")`): Bags, Character, Spells, Talents, Quest log, Map,
  Friends, Guild; all but Bags and Map refuse in a fight. No new aura badges: the aura that is up already shows in
  her buff row. MelloUI's round reminder button by the portrait (restock/mail/repair) switched off once through
  `MelloUI:SetModuleEnabled("Reminders", false)` (`remStep`, `/owl remindtoggle` flips it). NOT yet seen in game.
- 201 (Claude): cue row "a lil bigger and a lil more up": scale 0.65, 325 up (`cuesSpot = 3`, set once).
- 200 (Claude): after he switched the game's squares off, her cue row stood where they had been, beside his head:
  "too big and odd place other than that really good lookin". Now set once (`cuesSpot = 2`): scale 0.55, middle of
  the screen 290 up, just over her buff row (`pos = { "LEFT", "BOTTOM", -122, 527 }`). `/owl gamecds` only switches
  the CVar now and moves nothing. The row drags by its large icon with no unlock, out of a fight. Settings page:
  labels keep to their own width (no wrap, cut with dots) and the longest ones were reworded shorter. NOT yet seen.
- 199 (Claude): CORRECTION to 198's note. The six square icons by the seal in fights are NOT a MelloUI bar: they are
  the game's own Cooldown Manager (`EssentialCooldownViewer`; his config-cache.wtf has `cooldownViewerEnabled "1"`;
  MelloUI's Bars > Cooldowns tab and ForeverAuras only dress it). New Settings line "The game's square cooldown icons
  in a fight" (`/owl gamecds`, HUD.lua): off sets that CVar to 0 and puts her round cue row's middle where the game's
  row stood (old place kept in `cuesWas`); on restores both. Refused in a fight. NOT yet seen in game. Still unknown:
  the C-F1/C-F2 buttons and cut-off strip at the right edge (likely the game's bars 4/5, shown from the game's Options).
- 198 (Claude): clean-up items 1, 2, 4, 5 of his list. (1) Her paladin cue row (HUD.lua `OwlHUDFrame`: JUDGE + five
  cooldowns, with NO SEAL / NO BLESSING over it) sat at BOTTOMRIGHT -251, 0, its label and half the icons off the
  screen: lifted to y 30 once (`cuesLifted`). (4) Those icons are round now (`Round`: mask, ring, circular sweep).
  (2) Double debuffs: the "all" group of the debuff row is off unless `rows.all` (`/owl rows all`, Settings); only
  HARMFUL|RAID shows, large and teal with Cleanse. (5) The lone button was the whistle (an emote): it folds away with
  the emote buttons and is on the emote ring. NOT OURS, told Christian: the row of six square icons by the seal in
  fights and the C-F1/C-F2 buttons and cut-off strip at the right edge look like MelloUI action bars (ForeverAuras has
  no displays saved; nothing in our files draws them). NOT yet seen in game.
- 197 (Claude): "finish the screen". The grey sliver inside her target plate: with MelloUI's frame see-through, the
  game's own TargetFrame (its parent) showed through in places, so `F.Clamp` now clears the parent too, only when it is
  named TargetFrame or PlayerFrame; `TargetFrame.spellbar` gets `SetIgnoreParentAlpha(true)` so the target's cast bar
  stays. The tidy switch now also carries her plates (`Owl.plates.TakeOver`) and her controller bar
  (`Owl.padbar.Switch`). The top-left list is ForeverThreat's meter (no global to reach; it has its own "only in a
  group" setting under /threat): not touched, told Christian. NOT yet seen in game.
- 196 (Claude): "do all" of the remaining list. (1) Emotes on her wheel: `W.ITEMS` gained "Emotes" (raw icon, `stay`),
  the wheel now lays out whichever list is in use (`W.list`, `W.Lay`, `W.Page("emotes")`; sprite pictures keep their
  numbers through `item.slot`), the emote ring is built from the emotes he switched on plus "Back"; on the tidy
  screen the on-screen emote buttons are folded away (`OwlHUDDB.emoFold`, `/owl emofold`, Settings). (2) Drag handles
  for the game-drawn rows: a dark box at each row's first badge while unlocked (hold Shift), drop lays the row from
  there (`OwlHUDDB.rows.pos`, `/owl rows reset`). (3) The target's row is made clear whenever there is no target
  (`R.Target`, alpha, allowed in a fight). `tests/harness-wheel.py`. NOT yet seen in game: 195 and 196.
- 195 (Claude): the target's game-drawn row is told `UpdateAllAuras()` on PLAYER_TARGET_CHANGED (it follows "target",
  not who that is; his own buff stayed under an enemy's plate after he targeted himself; MelloUI does the same).
  Nel in a hard fight (`O.OwlHard`: tidy + quiet, in combat, target elite/rare/boss or his health under half): Journey's
  `Say` drops everything but urgent lines and "ask" answers, and `A.Chip` waits. `LayerSwapMini` dims in fights too.
  SEEN IN GAME 21:39 (a level 48 Horde rogue jumped him): the Cleanse row works, two large teal badges with "Cleanse"
  under them and five small red ones, left of his character; her star bar correctly stepped aside while the game
  showed another bar (he was stunned).
- 194 (Claude): THE BAG, found: it is Questie's objective icon on the target frame (`QuestieNameplate.lua`
  `GetTargetFrameIconFrame`: a nameless frame with `.Icon`, `SetParent(TargetFrame)`), a sibling of MelloUI's frame on
  the game's TargetFrame, so it floated over her plate. `F.Strays` now clears nameless `.Icon` children of that parent.
  (193's star move was a wrong guess but harmless; 190 blamed MelloUI, also wrong.) Also: quiet in a fight, first part:
  on the tidy screen `Questie_BaseFrame` goes to alpha 0.25 in combat and back after (`/owl quiet`, Settings).
  SEEN IN GAME 21:27: the game-drawn buff row (191/192) kept six round badges with timers up through an elite fight
  that blinds Lua. Christian: "i love where its at and i like the look", "circle shape is nice". MelloUI's target cast
  bar still shows under her plate (useful: her own cast line is blind in fights); left alone on purpose.
  Still to do from his list: Nel calmer in hard fights, emotes into her menu, top-left cluster (MelloUIMeterBar,
  LayerSwap's "Current layer" box), drag handles for the game-drawn rows, the Cleanse row and target row unconfirmed.
- 193 (Claude): the "bag" over the target's name was HER OWN Hammer star (`f.star`, anchored above the 20% notch, right
  where the name is written), not a MelloUI mark as 190 assumed (his phone photo showed it sitting on the notch line).
  The star now hangs under the bar. 190's `F.Strays` stays (harmless, and right for real leftovers).
- 192 (Claude): he tapped the old "Her tidy buffs and debuffs" line instead of the new rows' line (three buff lines in
  Settings). Now there is one ("Her buff and debuff rows" = `rowstoggle`); the old two left the page (commands kept).
  The tidy screen means the game-drawn rows: step 3 at login turns `rows.on` on once and the old Lua rows off; Tidy
  on/off switches the rows with it.
- 191 (Claude): her buff rows drawn by the game (`Owl.rows`, `/owl rows on | off`, Settings: Your screen), the answer to
  blind fights. Three `AuraContainer`s from `CustomAuraContainerTemplate` (calls learned from MelloUI's NewContainer):
  `OwlHUDRowbuffs` (player HELPFUL, bottom middle), `OwlHUDRowdebuffs` (player: group "cure" = HARMFUL|RAID large teal
  with "Cleanse", then "all" = HARMFUL small red; left of the character), `OwlHUDRowtarget` (HARMFUL then HELPFUL, anchored
  under her target plate while frames.takeover). Each button is dressed in `Init` (round mask, ring cooldown through
  `SetDurationCooldown`, `SetDurationText`, `SetApplicationCount`, `SetHideTooltipInCombat`). Protected frames: made,
  placed, shown, hidden out of combat only (`R.pending`). MelloUI's player row is switched off only once hers were
  made; a game that refuses the container changes nothing. Off by default. `OwlHUDDB.rows.seen` says what was made.
  The plate's old Lua badge rows stand down while `Owl.rows.targetOn`. `tests/harness-rows.py`. NOT yet seen in game.
  No drag handles yet (protected); the old Lua rows (`Owl.auras`) stay off (handedBack).
- 190 (Claude): the quest bag floating over her target plate ("weird position covering the name") is one of the marks
  on MelloUI's see-through target frame; `F.Strays` now clears alpha-ignoring descendants and the game frame's
  `...ContentContextual` pieces a few times a second and restores them on hand-back. NOT yet seen in game.
  THE AURA LOG (read 21:12): out of a fight every API answers (byIndex = buffData = slots = list = 6); in EVERY fight
  logged, elite or normal, `C_Secrets.ShouldAurasBeSecret()` is true and GetAuraDataByIndex / GetBuffDataByIndex return
  nothing, GetAuraSlots and GetUnitAuras error, UnitAura does not exist. So Lua cannot read auras in those fights at
  all. NEXT BIG JOB: rebuild her buff/debuff rows (and the target plate's rows) on the game-drawn widget, as MelloUI does:
  `CreateFrame("AuraContainer", nil, parent, "CustomAuraContainerTemplate")`, see MelloUI Modules/Auras.lua
  NewContainer (line ~812) for the calls. Until then MelloUI's buff row stays (auras.handedBack = true, on = false).
- 189 (Claude): target plate's long name no longer runs over "Elite" (name width limited, cut with dots). Seen in game
  with 188: his plate small at the top middle with 84% / 99%; target plate beside the character; the Hammer of Wrath
  pop-up ("HAMMER!") showing at 14% in a real fight; MelloUI's buff row back at the bottom middle, so the blind-fight
  hand-back did fire (blind fights are real). auraLog not read yet (needs a reload after fights on 188+).
- 188 (Claude): plates as Christian asked after seeing them low ("i have to look down a lil too much", "a top me bar
  to see my percentage of mana and health at all times"): in takeover, his plate is small (0.8) at the top middle with a
  mana % on its bar, the target's stands beside the character (CENTER 330, -30). Compass sits under whichever player
  frame is top-middle. `FromAura` now also knows the buff box by name (BuffFrameTooltip has no owner), so the box that
  "cycled by itself" out of a fight is closed. FOUND: against an elite the buff row showed nothing though he had six
  buffs (pill back after the fight): `C_UnitAuras.GetAuraDataByIndex` seems to answer nothing in some fights. Now the row
  is left as it stood in such a fight (`U.blindNow`, `OwlHUDDB.auras.blind`), and after one, if hers was the only row,
  MelloUI's row is handed back and hers put away (`handedBack`). `U.Probe` writes what each aura API answers to
  `OwlHUDDB.auraLog`: READ IT after his next fights. If nothing answers in blind fights, her rows must be rebuilt on the
  game's own AuraContainer (as MelloUI's are, Modules/Auras.lua NewContainer). The target plate's badge rows have the
  same blindness.
- 187 (Claude): her plates can stand in for MelloUI's player and target frames (`F.TakeOver`, `/owl frames takeover`,
  Settings: Your screen). Theirs are only made see-through, every frame (`MelloUI_API.UnitFrame(unit):SetAlpha(0)` for
  player, target, targettarget; alpha is not protected, so it works in fights and nothing of theirs is hidden, moved or
  switched off; party, pet and focus frames are untouched). Their target buff row is switched off through
  `NotifySettingChanged("Auras", "target", false)` and restored on hand-back. Plates then sit at BOTTOM ±380, 232.
  The compass treats a see-through frame as gone. NOT yet seen in the real game. Christian confirmed 185/186: no
  tooltip seen in a fight. Controller bar confirmed in game.
- 186 (Claude): the fight tooltip's culprit, from 185's log: `BuffFrameTooltip` (the game's own buff bar's box, owner nil),
  shown each time a buff lands, even with the bar hidden. Hide is allowed in a fight; 185 closed all five within a frame.
  186 also hooks OnShow on every tooltip-type frame so it is closed before it is drawn.
- 185 (Claude): tooltips in fights, third pass. Seen in game with 184: a stale "Vengeance ... 29 seconds remaining" box
  stuck at the bottom middle through a fight and after it, so the box is either not `GameTooltip` or cannot be closed
  from the hooks. Now `Owl.auraTips.Fight` runs every frame over every frame of type GameTooltip (collected in the
  45-second sweep, `T.tips`), closes or clears any that is up in a fight on the controller, closes a buff box left up
  with a still pointer out of a fight, and writes what it found to `OwlHUDDB.tipLog` (box name, text, owner chain,
  owner position, pointer, whether Hide and SetAlpha were allowed). READ THAT LOG after his next fight + reload.
  Controller bar seen working in game (stars, RT gold, Mello's pictures gone); a few red squares of Mello's ignored
  alpha, so its header is now also scaled to 0.001 while hers stands.
- 184 (Claude): her controller bar, concept A "twin constellations" (`Owl.padbar`, `OwlHUDPadBar`, `/owl padbar on | off |
  move | size N | reset`, Settings: Your screen). Pictures only: it mirrors the game's own crossbar
  (`GamepadMainActionBarFrame.PageUnit.actionBars.{topBar,leftBar,rightBar,bottomBar}.actionButtons[k].action`, the
  held set from `PageUnit.activeBar`, presses from a post-hook on `PressActionButton`), the same source MelloUI's
  pad bars read, so no button, binding or slot is touched. Left constellation LT, right RT, small in the middle the
  no-trigger D-pad (top) and both-triggers set (bottom). Held set turns gold, the rest dim, nothing moves (the
  both-triggers set swells in place). On: MelloUI's pad pictures get alpha 0 (`MelloUI.OwnBars.Pad.header`; only alpha is
  touched); off: alpha 1. With no MelloUI the game's crossbar is made see-through instead. Off by default.
  Cooldowns via `C_ActionBar.GetActionCooldownDuration` + `SetCooldownFromDurationObject`. `tests/harness-padbar.py`.
  NOT yet seen in the real game.
- 183 (Claude): compass smaller (0.75) and, on the tidy screen, only while she is leading (`OwlHUDDB.compass.when == "lead"`,
  `/owl compass leading | always`); otherwise the map numbers alone sit beside the minimap (`OwlHUDSpot`). Applied once
  to an already-tidy screen at login (`tidyStep` 2). Christian: "the compass is a lil to big", "i dont need it center all
  the time". He also passed on a list from ChatGPT (fade meter and quest tracker in fights, emotes into Nel's menu, Nel
  quieter in hard fights, bars keep their places and brighten the held trigger's group): optional, Claude's call.
- 182 (Claude): the tidy screen. `/owl tidy` (Settings: Your screen, first row; `Owl.Tidy`) is one switch that retires the
  hearts (`OwlHUDDB.hearts == false`, Classic.lua; the level and kills-to-next line stays, text only, Journey.lua) and the
  clock-and-wallet dial (`OwlHUDDB.dial == false`), moves the level line to the bottom left, clears the compass's saved
  spot, hides world tooltips on the controller (`OwlHUDDB.worldTips == false`) and makes hers the only buff row
  (`Owl.auras.TakeOver`: MelloUI's `NotifySettingChanged("Auras", "player", false)`, the same call its settings page
  makes, then BuffFrame/DebuffFrame put away with a visibility state driver; works with no MelloUI too). Off restores
  everything from `OwlHUDDB.tidyWas`. Nothing is forced on anyone: it is a switch, off until tapped. The compass's default
  place is the top of the screen, or just under MelloUI's player frame while that sits there (`C.Top`).
  `tests/harness-tidy.py`. Layout plan agreed with Christian: compass top, plates low either side of one buff row,
  controller bar (concept A) under them, seal/bars/pop-ups round the character in fights only.
- 181 (Claude): tooltips cycling in fights (seen in four screenshots: MelloUI's buff row sits where the hidden pointer
  rests, and each buff sliding under it showed its box). In a fight with the controller active (`Owl.auraTips.OnPad`,
  GAME_PAD_ACTIVE_CHANGED or the GamePadEnable setting) every GameTooltip is hidden. `OwlHUDDB.tipsFight` counts them.
- 180 (Claude): the target plate shows two rows of badges: enemy = the player's debuffs, then its buffs; friend = their
  buffs, then their debuffs (teal where the player's cure removes them). An art size sheet for 15 textures went to
  ChatGPT through Christian (plate_frame, portrait_ring, level_gem, bar_fill, bar_back, star_mark, badge_back/ring/glow,
  pill, prompt_ring, compass_strip/notch, slot_back/ring); the style is his pick of three.
- 179 (Claude): hold Shift and drag moves every piece without /owl unlock (Core.lua; `/owl shiftdrag` toggles). Plates
  made smaller after seeing them beside MelloUI's in a screenshot (bars 170 wide), `/owl frames size N` added. Seen in
  the game by screenshot: the player plate, the compass with coordinates and the +long pill all render.
- 178 (Claude): her own player and target plates (`/owl frames`, `Owl.frames`), concept B "night-sky plate": display only,
  no protected code; bars are handed hidden values unread. Target has the 20% line and the Hammer star, and the player's
  debuffs on it through `Owl.auras.Read/Badge/Fill`. Christian chose controller bar concept A (twin constellations): next.
- 177 (Claude): tidy buffs and debuffs, first version (`/owl auras`, `Owl.auras`): short buffs as badges with a draining
  ring, long ones counted in a pill, debuffs in a column with a teal glow on curable ones (the game's HARMFUL|RAID list).
  In a fight the aura numbers are hidden: nothing reads them; they go to the game's Cooldown widget. Not yet seen in the
  game: `/owl auras` prints what the client allowed. Plan agreed with Christian: replace MelloUI piece by piece
  (controller bar concept D "clock with every set in view" is the one he asked to see).
- 176 (Claude): the compass shows the player's map coordinates under the notch (`/owl compass coords` toggles), with
  the distance beside them while Nel is leading.
- 175 (Claude): `/owl pin drop old | all | <name>` (and clear/remove/delete), and Nel is told she may order them when
  asked to clear marks. Before this she claimed she could but had no such order.
- 174 (Claude): her map mark is a north star (Media/plan_star.tga; marker Media/marks/look3.ogg, `OwlHUDDB.look3Seen`):
  newest large with a glow and its name, older ones small with names on hover; on the game's own map and through
  MelloUI's. Christian plans to move away from MelloUI, so nothing new should depend on it.
- 173 (Claude): fixed lead-the-way switching itself off: a reply that both matched "lead me" and carried her own
  `lead` order ran the toggle twice. Her order now always starts it; only the player's own `/owl lead` toggles.
- 172 (Claude): a compass strip at the top of the screen (`/owl compass`), with a gold star for the place Nel is
  leading to. Bridge: speech to text asks for scribe_v3 first; answers lose Sources lists, links and [1] numbers
  before they are shown or spoken. Not yet seen in the game.
- 171 (Claude): Hammer of Wrath prompt for paladins (`/owl hammer`): pops up when the target is at 20% or less and the
  spell can be cast; asks the game for usable, health and cooldown, each only where the answer is not hidden.
  Not yet seen in the game.
- 170 (ChatGPT's Flock kit, reviewed and installed by Claude): the Flock page is a ranked leaderboard (tabs, a list of
  numbers to pick, eight rows a page, bars, ties share a place, a tied week gives no crown, a friend with no report
  this week is "waiting" and never a zero); `/owl party` lists the current group only; tied awards name everyone.
  Claude's two changes on review: the progress bar is put on its own draw layer, and money is floored before printing.
- 169 (Claude, from ChatGPT's review kit): voice "stop listening" really pauses the open mic; no whisper context in
  open-mic questions; mic-off not held up by a remark; screenshot cleanup on failure; planner context fixed.
- Bridge (Claude): she finishes what she is saying; new lines wait their turn.
- 167, 168 (Claude): a watch for the vanishing interface.
- 166 (Claude): tooltips for buffs and bar buttons only when the pointer has really been moved.
- 165 (Claude): `/owl put <spell, macro or item> on <buttons>`.
- 159 to 164 (Claude): ring machinery removed; her own remarks work; wheel; answer box with history; settings page;
  seal counter folded in; night-sky look; Wheel and Settings buttons.
