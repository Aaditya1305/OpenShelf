# Terminals and Shells

Terminal emulators, and the multiplexer people run inside them. A terminal displays a shell. The shell, such as bash or zsh, is a separate program.

Entries follow the [resource template](../../templates/resource-template.md). Names are trademarks of their owners.

## Windows Terminal

- Official Website: https://github.com/microsoft/terminal
- Category: Terminals and Shells
- Type: Desktop application
- Pricing: Free
- License: MIT
- Platforms: Windows
- Documentation: https://learn.microsoft.com/windows/terminal/

### Description

Windows Terminal is Microsoft's terminal application for Windows. It hosts shells such as PowerShell, Command Prompt, and distributions installed with WSL, in tabs and panes. The project is MIT-licensed. It does not include a Unix shell of its own. The program you run inside a tab is separate.

### Key Features

- Tabs and panes for several shells
- Profiles for PowerShell, Command Prompt, and WSL
- GPU-accelerated text rendering
- MIT-licensed and maintained in the open

### Best For

Windows developers who want one terminal window for local shells and Linux distros under WSL.

### Last Verified

2026-12-03

## Ghostty

- Official Website: https://ghostty.org/
- Category: Terminals and Shells
- Type: Desktop application
- Pricing: Free
- License: MIT
- Platforms: macOS, Linux
- Documentation: https://ghostty.org/docs

### Description

Ghostty is a terminal emulator that uses native platform widgets and GPU rendering. It is MIT-licensed and published for macOS and Linux. The project is a terminal, so your existing shell runs inside it. Feature details and install steps live in the official documentation.

### Key Features

- Native user interface on macOS and Linux
- GPU-accelerated rendering
- Tabs, splits, and configurable key bindings
- MIT license with no paid tier for the terminal itself

### Best For

macOS and Linux developers who want a fast native terminal and are comfortable reading the docs for configuration.

### Last Verified

2026-12-03

## WezTerm

- Official Website: https://wezfurlong.org/wezterm/
- Category: Terminals and Shells
- Type: Desktop application
- Pricing: Free
- License: MIT
- Platforms: Windows, macOS, Linux
- Documentation: https://wezfurlong.org/wezterm/

### Description

WezTerm is a GPU-accelerated terminal emulator with tabs, panes, and configuration written in Lua. It runs on Windows, macOS, and Linux under the MIT license. Fonts bundled with the application, such as those under the SIL Open Font License, are licensed separately from the program. The documentation site is also the project home page.

### Key Features

- Multiplexing with tabs and panes inside the terminal
- Lua configuration
- Cross-platform builds, including Windows
- MIT-licensed application, with bundled fonts under their own licenses

### Best For

Developers who want one terminal config they can carry across Windows, macOS, and Linux.

### Last Verified

2026-12-03

## Alacritty

- Official Website: https://alacritty.org/
- Category: Terminals and Shells
- Type: Desktop application
- Pricing: Free
- License: Apache-2.0
- Platforms: Windows, macOS, Linux
- Documentation: https://alacritty.org/

### Description

Alacritty is a terminal emulator focused on speed and a small feature set. It does not implement tabs or splits itself. People who want those often pair it with a multiplexer such as tmux, or with their window manager. The project is licensed under Apache-2.0.

### Key Features

- GPU-accelerated terminal with a simple scope
- Configuration file instead of a large settings interface
- Cross-platform builds
- Apache-2.0 license

### Best For

Developers who want a fast terminal and already handle tabs or splits somewhere else.

### Last Verified

2026-12-03

## kitty

- Official Website: https://sw.kovidgoyal.net/kitty/
- Category: Terminals and Shells
- Type: Desktop application
- Pricing: Free
- License: GPL-3.0-only
- Platforms: macOS, Linux
- Documentation: https://sw.kovidgoyal.net/kitty/

### Description

kitty is a GPU-based terminal emulator with its own tabs, windows, and keyboard-driven layouts. It is licensed under GPL-3.0-only. It runs on macOS and Linux. The name is easy to confuse with unrelated tools. This entry is the terminal from kovidgoyal.

### Key Features

- Tabs and window layouts inside the terminal
- GPU rendering
- Remote control and kitten extensions
- GPL-3.0-only license

### Best For

macOS and Linux developers who want a feature-rich terminal, including splits, without adding a separate multiplexer.

### Last Verified

2026-12-03

## tmux

- Official Website: https://github.com/tmux/tmux
- Category: Terminals and Shells
- Type: Command-line tool
- Pricing: Free
- License: ISC
- Platforms: macOS, Linux, and other Unix-like systems
- Documentation: https://github.com/tmux/tmux/wiki

### Description

tmux is a terminal multiplexer. It keeps a session running after you disconnect, and it splits one terminal into panes. It is licensed under the ISC license. tmux is not a terminal emulator. You run it inside Ghostty, Windows Terminal, or another emulator.

### Key Features

- Persistent sessions on a remote machine
- Panes and windows inside one terminal
- Scriptable layouts
- ISC-licensed and standard on many servers

### Best For

People who run long tasks on a remote computer and want to pick up where they left off after disconnecting. For example, start a build in tmux, close your laptop, and reconnect later to see the output.

### Last Verified

2026-12-03

## iTerm2

- Official Website: https://iterm2.com/
- Category: Terminals and Shells
- Type: Desktop application
- Pricing: Free
- License: GPL-2.0-only
- Platforms: macOS
- Documentation: https://iterm2.com/documentation.html

### Description

iTerm2 is a terminal emulator for macOS, with split panes, search, and saved profiles. It is free of charge and licensed under GPL-2.0-only. It does not run on Windows or Linux. Many macOS developers use it in place of Terminal.app. The shell inside it is still whichever shell you configured.

### Key Features

- Split panes and profiles on macOS
- Search and instant replay of terminal output
- Triggers and a large preference set
- GPL-2.0-only and free of charge

### Best For

macOS developers who want a graphical terminal with splits and do not need the same app on other operating systems.

### Last Verified

2026-12-03
