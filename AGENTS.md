# Working on OwlHUD (for AI assistants)

OwlHUD is Christian's personal addon for World of Warcraft: Forever, with a talking owl companion (Nel) driven by a
helper program on his PC. Two assistants work on it: **Claude** (builds, tests, installs to his PC) and **ChatGPT /
Codex** (reviews and proposes fixes). This file is how we stay out of each other's way. Read `HANDOFF.md` first: it
says what changed last and what is open.

## The source of truth is this repository

`main` is what is installed on Christian's PC. Do not work from an older copy or a zip: fetch `main` first.
The build number is the `local BUILD, MEDIA_BUILD = ...` line in `OwlHUD/Owl.lua`.

## How to propose a change (ChatGPT / Codex)

1. Branch from the newest `main`: `codex/<short-topic>`.
2. Keep each branch to one concern. Small diffs get merged; large rewrites do not.
3. Open a pull request. Say what was wrong, how you know, and what you ran.
4. Do **not** push to `main`, bump the build number, or install anything on the PC. Claude reviews, runs its own game
   simulation, merges, bumps the build, installs, and notes it in `HANDOFF.md`.
5. If you cannot open a pull request, leave a patch kit (patch files, tests, a README) and name the commit it was made
   against. Claude applies it with `git apply --directory=OwlHUD`.

Add a line to `HANDOFF.md` under "Open" for anything you found but did not fix.

## Layout

- `OwlHUD/Owl.lua`: nearly everything in the game (about 26,000 lines). `Core.lua`, `HUD.lua`, `QoL.lua`,
  `Classic.lua`, `Journey.lua`, `Chat.lua` are smaller parts. `OwlHUD.toc` lists them in load order.
- `OwlHUD/Bridge/owl-bridge.js`: the helper (Node, Windows). It reads questions the game paints as coloured squares at
  the top-left of the screen, asks Claude, speaks with ElevenLabs, and writes answers into 200 small load-on-demand
  addons (`OwlMail_001..200`) that the game opens on a timer.
- `OwlHUD/Media/`: pictures and sounds.
- `tests/`: offline checks. `node tests/check-bridge.cjs OwlHUD/Bridge/owl-bridge.js` must pass 12 of 12.
  `node OwlHUD/Bridge/owl-bridge.js selftest` must print `all good`.

## Things that will bite you

- **The game cannot be told anything by the helper in real time.** No file the helper writes can be told from an
  empty one by this client, so there is no "ring". Answers are fetched on a timer. Do not reintroduce signal files.
- **Open-mic answers are voice only.** No arrow, pins, commands or chat text can come from them.
- **Lua 5.1 limits:** 200 local variables per function (the main chunk of `Owl.lua` is near it: put new state on a
  table such as `Owl.<name>`), 60 upvalues per function.
- **New files** (pictures, sounds, Lua files, `.toc` changes) are only found when the game is started afresh, not on
  `/reload`. Code that needs a new picture must work without it until then.
- **Combat lockdown:** no bindings, no secure frame changes, no action-bar placement during a fight.
- **Values from the game can be "secret"** in this client. Existing code passes them through `Plain()` and `Num()`.
- **His controller is MelloUI's.** Never rebind a controller button. Put macros in bar slots only when he names the
  buttons, and never replace what is there unless he says so.
- Messages to the player are in plain words, and the owl is "she".

## Never

- Never commit or print `OwlHUD/Bridge/elevenlabs-key.txt`, `config.json`, `memory.json`, logs or anything from his
  `WTF` folder. They are in `.gitignore`: keep them there.
- Never add anything that presses keys, moves the mouse, reads game memory, or plays the game for him.
- Never send whispers or chat on his behalf except through the existing auto-reply rules (people he knows, opted in).
- Never widen what is sent to outside services (Claude, ElevenLabs) without saying so plainly in the pull request.
