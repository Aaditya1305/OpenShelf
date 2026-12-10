# Developer Utilities

Small tools that show up in everyday development: search, JSON, formatting, linting, version switching, and local tunnels.

Entries follow the [resource template](../../templates/resource-template.md). Names are trademarks of their owners.

## ripgrep

- Official Website: https://github.com/BurntSushi/ripgrep
- Category: Developer Utilities
- Type: Command-line tool
- Pricing: Free
- License: MIT or Unlicense
- Platforms: Windows, macOS, Linux
- Documentation: https://github.com/BurntSushi/ripgrep/blob/master/GUIDE.md

### Description

ripgrep searches the contents of files from the terminal. It respects `.gitignore` by default, which makes it practical inside a source tree. Many editors call it for their search feature. The project is dual-licensed under the MIT license and the Unlicense. Its home page is the GitHub repository.

### Key Features

- Recursive search with a regex syntax
- Skips ignored and hidden files unless you ask otherwise
- Used underneath search in several editors
- Dual-licensed under MIT and the Unlicense

### Best For

Anyone who wants to find where a word or error message appears across a project. Run `rg "error"` from the project folder to see the matching files and lines.

### Last Verified

2026-12-03

## jq

- Official Website: https://jqlang.org/
- Category: Developer Utilities
- Type: Command-line tool
- Pricing: Free
- License: MIT for jq; docs CC BY 3.0; bundled decNumber library under ICU License
- Platforms: Windows, macOS, Linux
- Documentation: https://jqlang.org/manual/

### Description

jq filters and reshapes JSON from the command line. A typical use is picking one field out of an API response inside a shell pipeline. The program is MIT-licensed. The project's documentation is under CC BY 3.0, which is a different license from the code. The bundled decNumber library is under the ICU License; the project's COPYING file lists this and other third-party notices.

### Key Features

- Query and transform JSON in a pipeline
- Pretty-print API responses
- No runtime service and no account
- Component licenses and third-party notices are listed in the project's COPYING file

### Best For

People who work with JSON in a terminal and need to select fields, filter arrays, or reshape API responses into data a script can use.

### Last Verified

2026-12-07

## fzf

- Official Website: https://github.com/junegunn/fzf
- Category: Developer Utilities
- Type: Command-line tool
- Pricing: Free
- License: MIT
- Platforms: Windows, macOS, Linux
- Documentation: https://github.com/junegunn/fzf/blob/master/README.md

### Description

fzf is a fuzzy finder. It reads a list of lines, filters them as you type, and prints the line you pick. Shell integrations use it for history, files, and Git branches. The project is MIT-licensed, and the GitHub repository is its home. It does not search file contents by itself. People often combine it with a search tool such as ripgrep.

### Key Features

- Interactive fuzzy filter for any line-oriented list
- Shell key bindings for history and file picking
- Composes with other command-line tools
- MIT license

### Best For

Use fzf to pick an item from a long list in your terminal, such as a file name or a command from your history. Type a few letters to narrow the list, then choose a match.

### Last Verified

2026-12-03

## Prettier

- Official Website: https://prettier.io/
- Category: Developer Utilities
- Type: Command-line tool
- Pricing: Free
- License: MIT
- Platforms: Windows, macOS, Linux
- Documentation: https://prettier.io/docs/

### Description

Prettier reformats source so a project has one mechanical style. It supports JavaScript, TypeScript, JSON, Markdown, and other languages through its core and plugins. It is MIT-licensed. It does not decide whether code is correct. A linter such as ESLint does that job, and many teams let Prettier own formatting only.

### Key Features

- Opinionated formatting with little per-rule debate
- Editor integrations and a command-line runner
- Ignores files through a project config
- MIT license

### Best For

JavaScript and TypeScript teams that want formatting to be automatic and uninteresting in code review.

### Last Verified

2026-12-03

## ESLint

- Official Website: https://eslint.org/
- Category: Developer Utilities
- Type: Command-line tool
- Pricing: Free
- License: MIT
- Platforms: Windows, macOS, Linux
- Documentation: https://eslint.org/docs/latest/

### Description

ESLint reports problematic patterns in JavaScript and TypeScript. Rules are configurable, and frameworks often publish a shared config so a project does not invent every rule. The project is MIT-licensed. When a team also uses Prettier, the usual split is Prettier for layout and ESLint for correctness rules.

### Key Features

- Pluggable rules for JavaScript and TypeScript
- Shareable configs from frameworks and organizations
- Editor hints and CI failure on violations
- MIT license

### Best For

JavaScript and TypeScript projects that want consistent checks in the editor and in CI.

### Last Verified

2026-12-03

## mise

- Official Website: https://mise.jdx.dev/
- Category: Developer Utilities
- Type: Command-line tool
- Pricing: Free
- License: MIT
- Platforms: Windows, macOS, Linux
- Documentation: https://mise.jdx.dev/getting-started.html

### Description

mise installs and selects versions of languages and developer tools per project, using a config file in the repository. That replaces one global Node, Python, or Go version for every repo on the machine. The project is MIT-licensed. It is a version manager, not a package registry. The runtimes it installs keep their own licenses.

### Key Features

- Per-project versions of languages and CLI tools
- A config file you can commit
- Shims so the selected version is the one on your PATH
- MIT license

### Best For

Developers who move between repositories that require different language versions.

### Last Verified

2026-12-03

## Oh My Zsh

- Official Website: https://ohmyz.sh/
- Category: Developer Utilities
- Type: Shell configuration
- Pricing: Free
- License: MIT
- Platforms: macOS, Linux, and other systems that run Zsh
- Documentation: https://github.com/ohmyzsh/ohmyzsh/wiki

### Description

Oh My Zsh is a configuration framework for the Zsh shell. It bundles a prompt theme, plugins, and aliases. It is MIT-licensed. It is not a terminal emulator, and it is not Zsh. You install Zsh first, then Oh My Zsh. Plugins can change shell behavior, so it is worth reading what a plugin does before enabling it.

### Key Features

- Prompt themes and a plugin loader for Zsh
- Git-aware prompt information
- A large community plugin and theme list
- MIT license

### Best For

Developers who use Zsh and want a starting configuration instead of writing a prompt from scratch.

### Last Verified

2026-12-03

## ngrok

- Official Website: https://ngrok.com/
- Category: Developer Utilities
- Type: Command-line tool
- Pricing: Freemium
- License: Proprietary
- Platforms: Windows, macOS, Linux
- Documentation: https://ngrok.com/docs/

### Description

ngrok opens a public URL that forwards to a server on your machine. Developers use it to receive webhooks and to share a local site for a short time. The agent and the service are proprietary. A free plan exists with limits, and paid plans raise those limits. The free plan is not an open-source license.

### Key Features

- Public HTTPS URL to a local port
- Useful for webhook development
- Agent for Windows, macOS, and Linux
- Free and paid plans under proprietary terms

### Best For

Developers who need a temporary public address for a service running on their own computer.

### Last Verified

2026-12-03

## Delta

- Official Website: https://github.com/dandavison/delta
- Category: Developer Utilities
- Type: Command-line tool
- Pricing: Free
- License: MIT
- Platforms: Windows, macOS, Linux
- Documentation: https://dandavison.github.io/delta/

### Description

Delta formats Git changes and search results for reading in a terminal. It highlights changes within a line, which helps you spot a small edit in a long block of code. An optional side-by-side view puts the old and new versions next to each other.

### Key Features

- Syntax colors and line numbers in Git diffs
- Optional side-by-side diffs with line wrapping
- Highlighted output for Git blame and ripgrep

### Best For

Developers who review changes from the terminal and want to see exactly which part of a line changed.

### Last Verified

2026-12-07
