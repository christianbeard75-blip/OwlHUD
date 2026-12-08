Owl Bridge
==========
Lets your owl answer anything you ask him in the game, using an AI on this PC.

What you need
  1. Node.js            https://nodejs.org (the LTS one)
  2. Claude Code        https://claude.com/claude-code , signed in with your Claude plan:
                        open PowerShell and type   claude auth login

Starting it
  Double-click "Start Owl Bridge.bat" and leave the window open while you play.
  The first time, it makes 100 small "OwlHUD mail" addons and some silent sound files.
  The game only finds new files when it starts, so exit the game fully and start it again once.
  Leave the "OwlHUD mail" addons ticked in the AddOns list.

Asking
  In game:  /owl ai where do I train mining?
  Or open the Roost, Ask page, and type in the box at the bottom.
  /owl ai status tells you what is working.

How it works
  The addon paints your question as a strip of coloured squares in the top-left corner of the screen for a moment.
  This program reads those squares off the screen, asks the AI, and writes the answer into the mail addons,
  which the game reads from disk. It reads nothing from the game's memory and presses no keys.
  The game must be windowed or borderless ("Fullscreen (Windowed)") for the squares to be read.

This is unofficial. Blizzard has not said whether tools like this are allowed; use it at your own risk.

Settings are in config.json (made on first run): the model, how long answers may be, and so on.
