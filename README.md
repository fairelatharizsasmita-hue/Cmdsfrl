# CMDSFRL 1.4.5

![sc](Screenshoot.jpg)

A command shortcut menu for Termux. Type a number, the command runs. It also comes with its own tiny language, **FRL Lang**.

Made because I was bored. It still makes my boredom disappear.

**Website:** https://fairelatharizsasmita-hue.github.io/Cmdsfrl/

---

## Which download do I pick?

Every release has two builds. They are the same program, except for options 3 and 4.

| Build | Pick it if | Options 3 and 4 |
|---|---|---|
| **Normal** | You use `acodeX-server` and `code-server` | Run the servers |
| **Serverless** | You don't have them (code-server is heavy) | Print a message and do nothing |

Not sure? Pick **serverless**. The normal build closes with an error if you press 3 or 4 without those programs installed.

Both are on the [Releases page](https://github.com/fairelatharizsasmita-hue/Cmdsfrl/releases) and on the website above.

---

## Requirements

- Android device
- [Termux](https://termux.dev)
- Python 3

---

## Quick install (curl)

Normal build:

```
curl -L https://raw.githubusercontent.com/fairelatharizsasmita-hue/Cmdsfrl/main/install.sh | bash
```

Serverless build:

```
curl -L https://raw.githubusercontent.com/fairelatharizsasmita-hue/Cmdsfrl/main/install.sh | bash -s V.1.4.5.serverless
```

Then close Termux, open it again, and type `cmdsfrl`.

Don't trust a script you haven't read? Good instinct. Open the `install.sh` link above in your browser first. It's short.

---

## Manual install

1. Download a zip from the [Releases page](https://github.com/fairelatharizsasmita-hue/Cmdsfrl/releases) and extract it.
2. Open Termux and give it storage access:
   ```
   termux-setup-storage
   ```
3. Install Python:
   ```
   pkg update
   pkg install python
   ```
4. Go to the folder you extracted. For example, if it's in Downloads:
   ```
   cd ~/storage/downloads/cmdsfrl_v.1.45
   ls
   ```
   You should see `cmdsfrl`, `frl_lang.py` and `system_monitor.py`.
5. Copy the files and make the launcher executable:
   ```
   mkdir -p ~/bin
   cp cmdsfrl frl_lang.py system_monitor.py ~/bin/
   chmod +x ~/bin/cmdsfrl
   ```
6. Add `~/bin` to your PATH (only once):
   ```
   echo 'export PATH="$HOME/bin:$PATH"' >> ~/.bashrc
   source ~/.bashrc
   ```
7. Launch it:
   ```
   cmdsfrl
   ```

`cmdsfrl` is a Python launcher with no `.py` on the end. `frl_lang.py` and `system_monitor.py` are its modules, so all three files must stay together.

---

## First launch

The first time, it asks for your name. That's it, nothing else is collected and nothing leaves your device. Your name and settings are saved in `~/bin/cmdsfrl_config.json`.

---

## The menu

| # | Option | What it does |
|---|---|---|
| 1 | update | Runs `pkg update` and `pkg upgrade -y` |
| 2 | python | Opens Python |
| 3 | acode | Starts `acodeX-server` (normal build only) |
| 4 | vscode | Starts `code-server` (normal build only) |
| 5 | more info | Shows the app and developer info |
| 6 | system update | A very convincing update that does nothing |
| 7 | system monitor check | Shows platform, kernel, Python version, architecture and folder |
| 8 | Frl lang | Opens FRL Lang |
| 9 | FRL Terminal | Your Termux terminal, with our name on it |
| 10 | settings | Boot loading speed and your name |
| 0 | exit | Closes CMDSFRL |

You can also type `whoami` at the menu to see your saved name. There is one more secret command. Good luck.

### Settings

- **Loading on boot:** 1 second, 2 seconds, 0.5 seconds, or disabled.
- **Change username:** changes the name that shows in the menu.

---

## FRL Terminal

It's the normal Termux shell, running inside CMDSFRL. Type `ext()` to leave.

- Typing `cmdsfrl` inside it asks if you want to enter the **cmdsfrl multiverse**: CMDSFRL inside CMDSFRL. It is funny, and it uses a lot of RAM with every level. Your phone has been warned.
- `cd` doesn't stick between commands, because each command runs in its own shell.

---

## FRL Lang

FRL Lang is an experimental language for CMDSFRL, written in Python. The name is short for Fairel.

Open it from menu option 8.

```
write "Hello World!"
```

- `write` shows text (like `print` in Python).
- `ext` leaves FRL Lang.

The current version is **0.1**. FRL Lang **1.0** is planned for CMDSFRL 1.5.

---

## Known issues

- On the normal build, options 3 and 4 close the menu with an error if `acodeX-server` or `code-server` isn't installed. Use the serverless build.
- Termux only for now. The Alpine Linux port (Acode's terminal) is planned.
- Alpha software. Things can break.

---

## Roadmap

| Version | Plan |
|---|---|
| **1.4.5** | Current: first-boot name, settings, FRL Terminal, config file |
| **1.5** | FRL Lang 1.0 |
| **1.75** | Alpine Linux port (probably) |

---

## Developer

Created by Fairel (aka Athariz21).

Thanks for checking out CMDSFRL!

---

## Bonus

What GitHub Copilot thinks about my `OptionalToRead.md`:

![Copilot review](copilot_reaction.jpg)

---

*README written with help from AI.*
