# CMDSFRL 1.50 (The Time travelers)

![screenshoot](Screenshot_20261211-193526_Termux.jpg)

A command shortcut menu for Termux. Type a number, the command runs. It also has its own tiny language, **FRL Lang**, a file editor, and an app store for `.frl` apps.

Made because I was bored (*gabut*). It still makes my boredom disappear.

**Website:** https://fairelatharizsasmita-hue.github.io/Cmdsfrl/
**App store:** https://github.com/fairelatharizsasmita-hue/frl-store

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
curl -L https://raw.githubusercontent.com/fairelatharizsasmita-hue/Cmdsfrl/main/install.sh | bash -s V.1.50.serverless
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
   cd ~/storage/downloads/cmdsfrl.V.1.50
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

The first time, it asks for your name. That's it. Nothing else is collected and nothing leaves your device. Your name and settings are saved in `~/bin/cmdsfrl_config.json`. Delete that file to reset everything.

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
| 9 | file editor | Opens nano, or the FRL File Editor (alpha) |
| 10 | FRL Terminal | Your Termux terminal, with our name on it |
| 11 | Frl app store | Downloads `.frl` apps from the FRL store |
| 12 | home app | Lists your downloaded apps and runs the one you pick |
| 13 | settings | Boot loading speed, your name, and adding your own apps |
| 0 | exit | Closes CMDSFRL |

You can also type `whoami` at the menu to see your saved name. There are a couple of secret commands too. Good luck.

---

## FRL Lang

FRL Lang is a small language for CMDSFRL, written in Python. The name is short for Fairel. Open it from menu option 8. Type one command per line.

Text goes in quotes. Variables and numbers don't.

| Command | What it does | Example |
|---|---|---|
| `write` | Shows text, a variable, or a calculation | `write "Hello World!"` |
| `set` | Saves a value in a variable | `set age = 15` |
| `ask` | Asks you to type a value and saves it | `ask name` |
| `repeat` | Runs a command several times (up to 1000) | `repeat 3 write "hi"` |
| `vars` | Lists all your variables | `vars` |
| `run` | Runs a script file | `run hello.frl` |
| `clear` | Clears the screen | `clear` |
| `help` | Shows the command list | `help` |
| `ext` | Leaves FRL Lang (`exit` works too) | `ext` |

```
set x = 6
write x * 7
```

Output: `42`

- Math works with `+`, `-`, `*`, `/` and `%`.
- `+` also joins two pieces of text that are stored in variables. It's a feature.
- Lines starting with `#` are comments.
- Mistakes show an error message instead of closing the program.
- You can run a script from the shell: `python3 frl_lang.py hello.frl`

FRL Lang has no `if` or loops yet. FRL Lang **1.5**, written by me, is coming.

---

## Apps

An app is just a `.frl` script.

- **Store (option 11):** downloads an app from the [FRL store](https://github.com/fairelatharizsasmita-hue/frl-store) into the `apps` folder next to `cmdsfrl`.
- **Home app (option 12):** lists the apps in that folder and runs the one you pick.
- **Your own apps:** write a `.frl` file, then use settings (13), then option 3 to add it to the home apps.

The store only has my own apps.

---

## FRL File Editor (alpha)

In option 9, choose `2=FRL File Editor`. Type your lines, then `ext()` to finish. It only adds lines to the end of a file, so you can't edit old lines yet.

---

## FRL Terminal

The normal Termux shell, running inside CMDSFRL. Type `ext()` to leave.

- `read` shows what's inside a file.
- `run_python` runs a Python file.
- `cmdsfrl --version` shows the version.
- Typing `cmdsfrl` asks if you want to enter the **cmdsfrl multiverse**: CMDSFRL inside CMDSFRL. It's funny, and it uses a lot of RAM with every level. Your phone has been warned.
- `cd` doesn't stick between commands, because each command runs in its own shell.

---

## Known issues

- On the normal build, options 3 and 4 close the menu with an error if `acodeX-server` or `code-server` isn't installed. Use the serverless build.
- Termux only for now. The Alpine Linux port (Acode's terminal) is planned.
- The file editor, the store and the home app are alpha.
- Alpha software. Things can break.

---

## Roadmap

| Version | Plan |
|---|---|
| **1.50** | Current: FRL Lang 1.0, app store, file editor |
| 1.6 and 1.70 | More updates |
| **1.75** | Alpine Linux port |
| 1.8 to 1.95 | More updates |
| **2.0** | The big update |

Every update has a silly name. They're in `OptionalToRead.md`, which is optional to read.

---

## Developer

Created by Fairel (aka Athariz21).

Thanks for checking out CMDSFRL!

---

## Bonus

What GitHub Copilot thinks about my `OptionalToRead.md`:

![Copilot review](copilot_reaction.jpg)

---

*FRL Lang 1.0 and this README were written with help from AI.*
