#!/bin/bash
set -e

TAG=${1:-V1.4}
REPO="fairelatharizsasmita-hue/Cmdsfrl"
TMP=$(mktemp -d)

pkg install -y curl unzip python

curl -fL -o "$TMP/r.zip" "https://github.com/$REPO/archive/refs/tags/$TAG.zip"
unzip -q "$TMP/r.zip" -d "$TMP"

mkdir -p ~/bin
cp "$TMP"/Cmdsfrl-*/{cmdsfrl,frl_lang.py,system_monitor.py} ~/bin/
chmod +x ~/bin/cmdsfrl

grep -q 'HOME/bin' ~/.bashrc 2>/dev/null || echo 'export PATH="$HOME/bin:$PATH"' >> ~/.bashrc

rm -rf "$TMP"
echo "Done! Restart Termux, then type: cmdsfrl"
