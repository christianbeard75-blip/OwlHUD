Owl Bridge
==========
Lets your owl answer anything you ask him in the game, using an AI on this PC.

What you need
  1. Node.js            https://nodejs.org (the LTS one)
  2. Claude Code        https://claude.com/claude-code , signed in with your Claude plan:
                        open PowerShell and type   claude auth login

Starting it
  Double-click "Start Owl Bridge.bat" and leave the window open while you play.
  The first time, it makes 100 small "OwlHUD mail" addons.
  The game only finds new files when it starts, so exit the game fully and start it again once.
  Leave the "OwlHUD mail" addons ticked in the AddOns list.

Asking
  In game:  /owl ai where do I train mining?
  Or open the Roost, Ask page, and type in the box at the bottom.
  /owl ai status tells you what is working.

Voice
  He reads his answers out loud in a Windows voice.  /owl ai voice switches that off and on.
  With an ElevenLabs key he speaks in an ElevenLabs voice and can hear you:
    put the key, alone, in a file called elevenlabs-key.txt in this folder (it is never uploaded anywhere but ElevenLabs),
    then in game  /owl talk  (or  /owl talk key F8  to put it on a key), wait for the beep, and speak.
  Your microphone is only recorded while he is listening, and the recording is deleted once it has been turned into words.
  "elevenVoice" in config.json picks the voice by name;  node owl-bridge.js voices  lists yours.

Open mic (/owl openmic in the game)
  With it on, you just talk: no button and no name. The bridge listens all the time the game is running, sends each
  thing you say to ElevenLabs to be turned into words, and the owl answers what is meant for him and lets the rest pass.
  It stops when you turn it off in the game, and when the game is closed. "openGate" in config.json is how loud a sound
  must be to count as speech (raise it if noises set him off).
  Open-mic answers are spoken only: for an arrow, map pins or a command, use the talk button.

How it works
  The addon paints your question as a strip of coloured squares in the top-left corner of the screen for a moment.
  This program reads those squares off the screen, asks the AI, and writes the answer into the mail addons,
  which the game reads from disk. It reads nothing from the game's memory and presses no keys.
  The game must be windowed or borderless ("Fullscreen (Windowed)") for the squares to be read.

This is unofficial. Blizzard has not said whether tools like this are allowed; use it at your own risk.

Settings are in config.json (made on first run): the model, how long answers may be, and so on.
