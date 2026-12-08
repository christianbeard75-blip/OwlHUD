# OwlHUD

A talking owl companion for **World of Warcraft: Forever**. He sits on your screen, watches what you do, remembers it, and helps. He has a wardrobe, goals of his own, and he knows your friends' owls.

**Current version: 6.6**

## Get it

### [Download OwlHUD](https://github.com/christianbeard75-blip/OwlHUD/archive/refs/heads/main.zip)

That link always gives you the newest version.

## Install (first time, about a minute)

1. Click **Download OwlHUD** above.
2. Right-click the downloaded zip and choose **Extract All**.
3. Open the new folder and double-click **Install OwlHUD**.
4. Close World of Warcraft completely and start it again.

If Windows shows a blue warning at step 3, click **More info**, then **Run anyway**.

On the character screen, click **AddOns** and check that OwlHUD is ticked. Then log in and meet your owl. Click him, or type `/owl`.

## Update (later on, about ten seconds)

The folder you extracted also contains **Update OwlHUD**. Drag it to your desktop and keep it.

Whenever there is a new version:

1. Double-click **Update OwlHUD**.
2. In the game, type `/reload`.

That is all. It fetches the newest version from this page and puts it in the right place.

## What is new in 6.6

- **Settings you can find your way around.** The Settings page is sorted under plain names now: Audio, Talking, His look, Text and boxes, Roost box, Menus, Your screen, Living details, Friends, Market and coins, Done for you. The Paladin-only lines show only if you play a Paladin.
- **The red patches are gone from the world map.** They sat on top of quest marks.
- **Map icons, one by one.** A new Map icons group in Settings has a switch for each kind of mark the owl puts on your map and minimap: where a kill counted, where a quest item dropped, marks from friends, and the rest.
- **Music is separate from his sounds.** Turning off the owl's Sounds no longer turns off the zone and gryphon music; those have their own switches under Audio.

- **Booty Bay has its own song,** and songs can now belong to a place inside a zone, not only a whole zone. A zone's or place's song plays once, rests five minutes while the game's music returns, then plays again.
- **No more noise as he starts to speak.** Only the soft tone when he finishes.
- **A sound when you enter a zone.** A soft trumpet and choir as the name comes up. Not on a gryphon, and not in a zone that has its own song. The switch is under Audio.

This one adds a sound file, so close the game completely and start it again after updating.

## Earlier, in 6.5

This is a big one: everything since 4.1. It adds a lot of pictures and sounds, so the download is larger than before, and you must **close the game completely and start it again** after updating (a `/reload` is not enough this time).

- **The roost box.** Your owl and your friends' owls now sit in a framed box, with a choice of borders and backdrops: night skies, moons, clouds, stone, plain colours. Friends are listed under him.
- **Menus in the same style.** The Roost and the other windows have borders and night backdrops you can pick. Nearly everything new has a switch in the Roost under Settings.
- **An old-adventure text box**, coloured key words, an item-get moment for good loot, and a status row under him with a clock, the moon, your gold and your bag space.
- **He flies.** On a gryphon or a mount he turns side-on and glides, with wind streaming past.
- **Little reactions** over his head, and a dozen small living details: he glances at things, moults, reacts to weather and night.
- **Zone openings.** Crossing into a new zone shows its name with a crest and gold lines, says whose territory it is, and plays a short piece of music to match. The game's own zone text is hidden while his is up.
- **Your own music.** An .mp3 in `Media\MyMusic` named after a zone plays in place of the game's music for as long as you are in that zone, and `flying.mp3` plays on gryphon flights. Stormwind and the flying song come with it. `/owl mymusic` tells you the name to use for where you stand. The short music on entering a zone is off to begin with; `/owl zonesound` turns it on.
- **The Market.** If you use Auctionator, a new Market page in the Roost shows what is hot, rising, falling and priciest, with charts, a search box and filters by trade. A small coin on the roost box opens it; you can drag the coin anywhere.
- **Coins and fortune.** Eight coins to earn and choose between, a coin to flip (right-click the market coin), price alerts (`/owl alert`), a morning market report, what your bags would fetch, and a weekly gold ledger against your friends (`/owl ledger`).
- **The night sky.** Shooting stars cross the box now and then, his constellation fills in as you level, and the clock's moon shows tonight's real phase.
- **Herbs on the minimap** can be switched off and on with `/owl herbs` (uses GatherMate2 if you have it).
- The mouse wheel no longer turns pages in the Roost; it scrolls the Market list.

## Earlier, in 4.1

- **Friends on the map.** Friends who run OwlHUD show up on your world map as small owls, grouped or not. Point at one for their name, level and zone. `/owl map` lists where everyone is, `/owl map off` stops your owl sharing where you are.
- **He says where an enemy is**, when the game lets him tell: left, right or ahead, and a rough number of yards.
- His hoots now come with a short music-box tune.
- After an update he tells you what is new, once.
- Fixes: no more "No player named ..." lines in chat when a friend logs off, and his distance checks no longer run during a fight.

## Earlier, in 4.0

- **He hoots.** A hoo-hooo when an enemy player shows up, a quick high three when one has you targeted, and one low note when the news comes from a friend's owl. A few dark bars of music play under each one. `/owl hoot` plays it, `/owl hoot music` drops the music, `/owl hoot off` silences it.
- This version adds sound files, so **close the game completely and start it again** after updating.

## Earlier, in 3.9

- **A sharper lookout for enemy players.** He now checks your focus and whoever your group is targeting as well as nameplates, your target and your pointer.
- **"He has you targeted."** A warning the moment an enemy player picks you as their target.
- **Owls share sightings.** When a friend's owl sees an enemy player, yours hears about it, and warns you if you are in that zone or walk into it soon after.
- **Better memory of who killed you**, using the last enemy he saw targeting you.
- `/owl foes` lists enemy players seen in the last half hour, by you or by a friend's owl.

The game only lets an addon see players it is already showing you (about 40 yards), so there is no radar and no stealth detection.

## Earlier, in 3.8

- **Replies that fit the whisper.** Guild invites get Sure! and No thanks!, and whispers about groups, trades, summons and more get answers that match.
- **The Roost.** Click your owl for one window with everything: the owls in their outfits, the Flock board, owl post and your trophies. Scroll to turn the page. Settings and everything you used to type are pages in it too.
- **The Flock board.** `/owl board` ranks you and your friends this week: gold earned, kills, dungeon runs, levels gained, deaths.
- **A weekly challenge you share.** The same goal for everyone, counted across the whole group. Finish it and everybody gets a flock feather.
- **Owl post.** `/owl post Paul See you at eight` flies a letter to a friend. If they are offline your owl holds it and delivers it later.
- **Tricks.** `/owl show dance` (or bow, spin, cheer, wave) and your friends see your owl do it.

## Earlier, in 3.7

- **A box for the big moments.** Dungeon awards, level-ups and your session recap open in a dark box in the middle of the screen, with the words writing themselves out. Click it to close. `/owl notices` turns it off.
- **Hover card and windows** now match the new bubble style.

## Earlier, in 3.6

- **Entrances.** Owls swoop, drop, pop, roll or peek their way onto the branch, and fly off when their player leaves. `/owl enter` replays it.
- **One column.** Your friends' owls stand in a column with yours, every owl the same size. `/owl branch` lines them up along one branch instead.
- **Their own speech bubbles.** A friend's owl talks from its own bubble, and the others turn to look.
- **A new bubble style.** A soft dark box with white letters that write themselves out. `/owl bubble` switches styles.
- **Bigger wings, and they hold things.** In the rain every owl holds an umbrella in its wing. `/owl rain` shows it off.
- **At a glance.** Class-coloured names and scarves, a level badge, a helmet in dungeons, asleep when their player is away.
- **Point at an owl** to see who it is. Click to whisper, right-click to invite.
- **Personality.** `/owl catchphrase Fear the beak` sets what your owl says when it lands. `/owl nick` shows what yours calls your friends.

## Earlier, in 3.5

- **Dungeon awards.** When a run ends, every owl in the group hands out the same awards: Floor Inspector for the most deaths, Closest Shave, Finisher, Untouchable. Type `/owl awards` to call them yourself.
- **He sizes you up.** The first time he meets you, he looks your character over and gives his verdict. `/owl reading` to hear it again.
- **Owls talk to each other.** Group up with a friend and your owls trade a line. You both see the same exchange.
- **Recap when you log off:** time played, kills, deaths, levels, gold, and who got you. `/owl recap` any time.
- **Battle.net friends count now.** A friend's owl sits beside yours whenever they are online, grouped or not, even if you only know them through Battle.net.

## Earlier, in 3.4

- **Friends' owls** sit in a tidy column beside yours, stay there whenever your friends are online, and react: they talk, cheer, slump when their player dies, and fly over to visit.
- **In a dungeon** the owls line up on one branch together, and yours remembers how long the last run took.
- **Real weather.** He reads the actual rain, snow and sandstorms, keeps notes for each zone, and starts guessing what comes next.
- **Other players.** He remembers who has killed you and who you keep beating, by name.
- **He knows you better:** your kills by type, your favourite victims, your professions, your records.
- **Quieter.** Small repeat reminders become a word over his head instead of a speech, and he no longer talks every time you go underwater.
- **Fixes:** he no longer mistakes you for one of your own friends, no longer forgets everything when the game withholds the realm name, keels over properly when you die, and never tells you to sell your fishing pole.

## Handy commands

| Type this | What it does |
| --- | --- |
| `/owl` | Everything he can do |
| `/owl map` | Where your friends are |
| `/owl hoot` | Hear his hoot |
| `/owl foes` | Enemy players seen lately, by you or a friend's owl |
| `/owl board` | The Flock leaderboard and weekly challenge |
| `/owl post` | Send a letter by owl, or read yours |
| `/owl show dance` | A trick your friends can see |
| `/owl enter` | Replay the entrances |
| `/owl catchphrase` | What your owl says when it lands |
| `/owl nick` | What he calls your friends |
| `/owl awards` | Dungeon awards for your group, right now |
| `/owl recap` | This session so far |
| `/owl weather` | The weather now and his notes for this zone |
| `/owl pvp` | Who has killed you, and who you have beaten |
| `/owl signals` | Words over his head instead of repeated reminders, on or off |
| `/owl friendowl` | Friends' owls beside yours, on or off |
| `/owl report` | Saves a report for troubleshooting |

## Something wrong?

Type `/owl report`, then `/reload`, and tell whoever sent you this page. The report says exactly what happened.

## Updating

Download the newest copy, replace the `OwlHUD` folder in `Interface\AddOns`, then:

- most updates only need `/reload` in game;
- an update that adds pictures or sounds needs the game **fully closed and started again**.

You do not have to guess: after an update the owl tells you if a restart is owed, and when a friend's owl has a newer build than yours he says an update is out and which of the two it will need. `/owl version` shows the same at any time.

## Asking the AI (the Owl Bridge)

`/owl ai where do I train mining?` and a real AI answers as your owl, in chat and on the Ask page of the Roost. It knows your level, class, zone and quest names, so the answer fits you (`/owl aicontext` switches that off).

An addon cannot reach the internet, so a small program on the same PC carries the words. It is in `OwlHUD\Bridge`:

1. Install [Node.js](https://nodejs.org) and [Claude Code](https://claude.com/claude-code), and sign in once with `claude auth login` (it uses your Claude plan).
2. Double-click `Start Owl Bridge.bat` and leave the window open while you play.
3. The first time, it makes 100 small "OwlHUD mail" addons. Exit the game fully and start it again so the game finds them. Leave them ticked.

How it works: the addon paints your question as a strip of coloured squares in the top-left corner of the screen for a moment, the bridge reads the squares off the screen, asks the AI, and writes the answer into the mail addons, which the game reads from disk. It reads nothing from the game's memory and presses no keys. The game must be windowed or borderless. `/owl ai status` says what is working.

This part is unofficial and at your own risk: Blizzard has not said whether tools like this are allowed. Everything else in OwlHUD works without it.
