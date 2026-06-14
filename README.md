# Emoji Cursor

Small Linux X11 tool that turns every mouse cursor shape into any emoji.

## Requirements

- Python 3
- Pillow (`python3-pil`)
- `xcursorgen`
- Emoji font, preferably `fonts-noto-color-emoji`

## Use

```bash
chmod +x emoji-cursor
./emoji-cursor '🔥'
./emoji-cursor '🚀' --size 72
./emoji-cursor '🎯' --hotspot 32,32
./emoji-cursor --status
./emoji-cursor --reset
```

Install command globally for current user:

```bash
install -Dm755 emoji-cursor ~/.local/bin/emoji-cursor
emoji-cursor '😎'
```

Tool writes generated theme to `~/.icons/EmojiCursor`. XFCE and GNOME-compatible
settings are updated. Already-open applications may cache cursors and need restart.

Wayland compositors generally do not allow one process to replace every application's
cursor live. Use an X11 session for reliable behavior.
