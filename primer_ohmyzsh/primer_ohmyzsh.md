# Oh My Zsh: A Practical Guide to Your Shell

---

## Introduction

Many users first encounter Oh My Zsh through a theme and a familiar plugin such as `git`. This primer looks beyond prompt appearance: it explains what Zsh (the Z shell) provides, how Oh My Zsh (OMZ) layers plugins and themes over it, and how to decide which parts are useful in your own setup.

It compares Zsh with Bash, explains how OMZ is structured, examines selected plugins and shell features, and ends with a worked configuration audit you can adapt to your setup.

### What This Primer Covers

- What Zsh adds over Bash that matters in daily use
- How Oh My Zsh works under the hood — plugins, themes, the `custom/` directory
- The plugins worth knowing deeply, with real examples of what they do
- Themes: what a good prompt gives you and when to switch
- Zsh features that are easy to overlook
- A concrete worked audit and a checklist you can apply to your own shell

### What This Primer Is Not

This is not a Bash-to-Zsh migration guide, and it does not cover every plugin in the OMZ repository. It does not compare alternative shells or frameworks in depth. The focus is on helping someone who already has OMZ installed understand and configure it.

### Assumed Background

You are comfortable in a terminal, have used Bash or Zsh before, and already have Oh My Zsh installed. You know what a `.zshrc` is. You don't need to know Zsh internals.

As a starting model, Zsh provides programmable completion, filename generation with qualifiers, and a programmable prompt and line editor. Bash also supports programmable completion; the two shells differ in their interfaces and built-in capabilities. OMZ adds configuration, plugins, and themes on top of Zsh rather than replacing the shell.

Verified against primary sources for sections 2–6 and 9; unverified claims are flagged inline.

---

## Why ZSH Over Bash

Understanding Zsh's own features makes it easier to distinguish them from what OMZ adds. Zsh and Bash are separate shells, and both can be extended with completion functions.

### Completion

Zsh's tab-completion system, called `compsys`, is programmable and context-sensitive. With suitable completion functions loaded, it can offer command-specific flags and arguments, hostnames from Secure Shell (SSH) configuration, container names, systemd units, and manual-page sections. OMZ bundles completion functions for many tools. Bash also has programmable completion, for example through the `bash-completion` project; the available candidates depend on the functions installed and configured in either shell.

For example, a configured completion function can offer Git subcommands after `git <Tab>` or Docker flags after `docker run --<Tab>`. The exact candidates depend on the installed completion definitions and tool version.

### Globbing

Zsh provides glob qualifiers that can filter filename matches by metadata. This can replace some pipelines for tasks that fit the available qualifiers.

```zsh
# Match .log files recursively (**/ is a Zsh glob pattern)
ls **/*.log

# Only files (not directories) modified in the last day
ls *(m-1.)

# Only executable files
ls *(x.)

# Files larger than 1MB
ls *(Lm+1)

# Combine: executable files modified in the last week
ls *(x.m-7)
```

The glob qualifiers (the characters inside `(...)`) filter on file metadata such as type, modification time, size, and permissions. Use them when the selection fits the glob syntax; `find` remains useful for more complex traversal and actions.

### Parameter Expansion

Zsh adds parameter-expansion flags beyond the forms shared with Bash:

```zsh
path="$HOME/projects/example-project/notes.md"

# Bash-compatible: get filename without path
echo ${path##*/}          # notes.md

# ZSH-only: split on delimiter and get last element
echo ${path:t}            # notes.md

# Strip extension
echo ${path:t:r}          # notes

# Directory part
echo ${path:h}            # your projects/example-project directory

# Uppercase
str="hello world"
echo ${(U)str}            # HELLO WORLD

# Split into array on /
parts=(${(s:/:)path})
echo $parts[1]            # home
```

The `(U)`, `(L)`, `(s:delim:)` and similar parameter flags are Zsh-specific. They can handle some string transformations that might otherwise use external tools such as `awk` or `sed`.

### History

Zsh history behaviour is configurable through options such as:

```zsh
HISTSIZE=100000          # lines in memory
SAVEHIST=100000          # lines on disk
setopt HIST_IGNORE_DUPS  # don't record adjacent duplicates
setopt HIST_IGNORE_SPACE # don't record commands starting with space
setopt SHARE_HISTORY     # share history across sessions in real time
setopt EXTENDED_HISTORY  # record timestamp with each command
```

`SHARE_HISTORY` imports and appends history entries across sessions, so another shell can see commands without being reopened. `HIST_IGNORE_SPACE` omits commands beginning with a space from the shell's history list. Treat it as a convenience, not as protection for secrets: other session logging, shell integrations, or process inspection may still expose a command.

Before copying these into your `.zshrc`, note that OMZ's history library sets `HIST_IGNORE_SPACE`, `HIST_IGNORE_DUPS`, `SHARE_HISTORY`, and `EXTENDED_HISTORY` during initialisation, independently of the selected theme and plugins. The block above is shown for completeness, not because you need to add it yourself.

### Named Directories

Zsh lets you name directories and use them like variables in paths:

```zsh
hash -d work="$HOME/projects"
hash -d proj="$HOME/projects/example-project"

# Now you can use ~work and ~proj anywhere
cd ~proj
ls ~work/another-project
```

Put these in your `.zshrc` and they persist. It's the equivalent of shell aliases for paths, except they work in any context where a path is accepted.

---

## How Oh My Zsh Works

Understanding the structure of OMZ makes it easier to know what to change and where. The repository lives at `~/.oh-my-zsh/` and has a clear layout:

```text
~/.oh-my-zsh/
  lib/           # Core ZSH configuration loaded at startup
  plugins/       # Bundled plugins (git, docker, fzf, etc.)
  themes/        # Bundled themes
  custom/        # Your overrides: themes, plugins, functions
    plugins/     # Third-party or custom plugins go here
    themes/      # Custom themes go here
    aliases.zsh  # Put custom aliases here
    functions.zsh# Put custom functions here (or any .zsh file)
  templates/     # Template for new .zshrc
  tools/         # Install/update scripts
```

When your shell starts, OMZ loads `oh-my-zsh.sh`, which:
1. Loads everything in `lib/` (history config, completion setup, key bindings, utility functions)
2. Sources each enabled plugin's `.plugin.zsh` file
3. Sources everything in `custom/` that ends in `.zsh`
4. Loads the theme

The `custom/` directory is where your personalisations live and where they survive OMZ updates. If you write a custom function and put it in `~/.oh-my-zsh/custom/myconfig.zsh`, it gets loaded automatically. If you put the same function in a bundled plugin file, the next `omz update` will overwrite it.

The theme loading last matters in practice: because it runs after `custom/`, a theme can clobber prompt-related settings you set in a custom file. If a customisation to your prompt doesn't seem to be taking effect, check whether the theme is overwriting it on load.

### The `lib/` Layer

Most users never look at `lib/`, but it does a lot. The files there configure:

- `completion.zsh` — sets up `compsys`, enables menu completion, configures case-insensitive matching
- `history.zsh` — the history options described earlier
- `key-bindings.zsh` — registers Ctrl+R for history search, Ctrl+A/E for line navigation, etc.
- `git.zsh` — the helper functions used by git-aware themes
- `functions.zsh` — utility functions used internally, like `omz_urlencode`

You rarely edit these directly, but knowing they exist explains why certain behaviours appear without you configuring them.

### Enabling and Disabling Plugins

The `plugins` array in `.zshrc` is straightforward:

```zsh
plugins=(
  git
  docker
  fzf
  zsh-autosuggestions
)
```

Each name must match either a directory in `~/.oh-my-zsh/plugins/` or `~/.oh-my-zsh/custom/plugins/`. OMZ looks in both places. Third-party plugins (like `zsh-autosuggestions`) are cloned into `custom/plugins/` and added to the list.

OMZ sources each enabled plugin during shell initialisation, so plugins add startup work. The cost depends on the plugin, configuration, machine, and environment; keep plugins you use and measure before and after changing the list.

### Choosing Plugins Without Bloating Startup

To avoid enabling plugins without a clear use, consider this selection framework:

1. Keep plugins that remove frequent friction from your real workflow (for example `git`, `fzf`, `sudo`, `extract`).
2. Keep plugins that provide completions or aliases for tools you use weekly (`gh`, `docker`, `systemd`, `mise`).
3. Remove plugins that only looked useful once but do not change your daily command lines.

There is no useful universal plugin-count target. A longer list may be fine for your workflow; measure rather than guess:

```zsh
time zsh -i -c exit
```

Run this before and after plugin changes. If startup jumps meaningfully, the extra plugin had a real cost.

### A `.zshrc` Structure That Scales

Many OMZ setups become hard to reason about because `.zshrc` turns into an unsorted script. A predictable layout avoids that:

```zsh
# 1) Environment and path basics
export EDITOR=vim
export PATH="$HOME/bin:$PATH"

# 2) Core OMZ settings
export ZSH="$HOME/.oh-my-zsh"
ZSH_THEME="robbyrussell"

# 3) Plugin list (must be set before sourcing OMZ)
plugins=(git fzf zsh-autosuggestions)

# 4) Load OMZ
source "$ZSH/oh-my-zsh.sh"

# 5) Local options and bindings
setopt AUTO_CD
setopt CORRECT

# 6) Project/personal customizations
# (aliases/functions in ~/.oh-my-zsh/custom/*.zsh)
```

Two ordering rules matter most in practice:

1. The `plugins=(...)` list must be defined before `source "$ZSH/oh-my-zsh.sh"`.
2. Load syntax highlighting after other code that creates widgets or changes the line buffer. Being last in the plugin list alone does not ensure this: themes or later `.zshrc` commands can still run afterwards.

If something "doesn't load", check the complete startup order, not just the plugin list.

---

## Plugins Worth Knowing Deeply

This is not a list of every plugin. It is a deep look at the ones that change how you work, with concrete examples of what they actually do.

### git

The `git` plugin ships a large alias set. Two aliases to start with are `gst` (git status) and `gaa` (git add --all). Other examples include:

```zsh
# Commonly used
gst    # git status
ga     # git add
gaa    # git add --all
gcmsg  # git commit -m
gp     # git push
gl     # git pull
gco    # git checkout
gcb    # git checkout -b
gd     # git diff
gds    # git diff --staged
glog   # git log --oneline --decorate --graph

# Less obvious but very useful
gpra   # git pull --rebase --autostash
gcf    # git config --list
gclean # git clean -id (interactive clean)
gwip   # create a work-in-progress commit
gunwip # remove the current WIP commit
```

The `gwip` / `gunwip` pair can help when you need to switch tasks, but it changes more than the commit message. In the [current Git plugin](https://github.com/ohmyzsh/ohmyzsh/blob/master/plugins/git/git.plugin.zsh), `gwip` stages all tracked changes and untracked files with `git add -A`, then commits with `--no-verify` and `--no-gpg-sign`. This bypasses the `pre-commit` and `commit-msg` hooks and disables signing for that commit; it can include unrelated or sensitive untracked files. Review your installed aliases with `alias gwip gunwip`, since versions can differ.

For example, start with a tracked file partly staged and partly unstaged (`MM` in `git status --short`) and an untracked file (`??`). After `gwip`, both versions and the new file are in the WIP commit and the working tree is clean. `gunwip` checks whether the current commit's subject contains `--wip--`, then performs a mixed reset to its parent. The tracked file becomes unstaged (` M`) and the new file becomes untracked again (`??`): the original staged/unstaged split is lost. The subject check does not identify a particular invocation, and later work or a different matching commit makes assumptions about what will be reset unsafe.

Before using either alias, inspect `git status --short`, `git diff` and `git diff --cached`. If the staging split or unrelated data must survive, avoid the pair: use a separate worktree for the other task, or deliberately record and verify a recovery copy of both index and working-tree changes before choosing a transition. Do not run `gunwip` merely because a commit looks temporary; inspect `git log -1` and its contents first.

The plugin also provides `git_prompt_info()`, which most themes use to show the current branch and status in the prompt.

### fzf

`fzf` is a fuzzy finder for the terminal. When `fzf` and its shell key bindings are installed and enabled, the integration provides these key bindings:

```text
Ctrl+R    — fuzzy search your command history
Ctrl+T    — fuzzy find a file in the current directory tree
Alt+C     — fuzzy cd into a subdirectory
```

If Ctrl+R is the only binding you use, try the others. `Ctrl+T` can help when you remember a filename but not its path; `Alt+C` offers another way to navigate nested directories.

`fzf` also integrates with commands directly:

```zsh
# Preview files while browsing
fzf --preview 'cat {}'

# Select one of *your* processes, then send the normal TERM signal.
# Cancel or an empty selection does nothing. Review the command before running it.
selected_pid="$(
  ps -u "$USER" -o pid=,command= |
    fzf --prompt='process> ' |
    awk '{print $1}'
)"
[[ -n "$selected_pid" ]] && kill -- "$selected_pid"

# Open a selected local branch; canceling leaves the current branch unchanged.
selected_branch="$(git branch --format='%(refname:short)' | fzf --prompt='branch> ')"
[[ -n "$selected_branch" ]] && git switch -- "$selected_branch"

# Select a single-line history event, then retrieve its stored command unchanged.
zmodload zsh/parameter
selected_event="$(
  for event in ${(Onk)history}; do
    [[ ${history[$event]} == *$'\n'* ]] && continue
    printf '%s\t%s\n' "$event" "${history[$event]}"
  done | fzf --prompt='history> ' | cut -f1
)"
[[ -n "$selected_event" && -n ${history[$selected_event]+present} ]] &&
  print -z -- "${history[$selected_event]}"
```

The underlying tool accepts any input on stdin and returns the selected line on stdout, so it composes with everything. The OMZ plugin just provides the shell integration; learning `fzf`'s flags unlocks the full power. Treat a process picker as a destructive operation: inspect the selected command, start with the normal `TERM` signal, and reserve `kill -9` for a process that has not responded. The history picker displays single-line events and retrieves the selected event from Zsh’s in-memory history by number, preserving spaces and special characters in the stored command. It omits multiline events because `fzf` selects lines, not complete multiline records; it cannot recover text already changed or omitted by history settings. Cancel leaves the buffer alone. Do not use `eval` to re-run fuzzy-selected history: `print -z` queues the command for inspection or editing at the next prompt before pressing Enter.

### zsh-autosuggestions

This plugin shows a greyed-out suggestion as you type, based on your history. The plugin's model splits into two groups of key bindings: widgets that accept the *whole* suggestion, and widgets that accept it one word at a time.

```zsh
# You type:
git commit

# It shows (in grey):
git commit -m "fix typo in README"   ← suggestion from history

# Right arrow, End, and Ctrl+F all accept the whole suggestion
# Alt+F accepts one word at a time
```

By default, right arrow (`forward-char`), `End` (`end-of-line`), and Ctrl+F (also bound to `forward-char` in emacs mode) are all in `ZSH_AUTOSUGGEST_ACCEPT_WIDGETS` — that array controls which movement widgets, when invoked, accept the entire suggestion rather than just moving the cursor. There's no character-at-a-time acceptance by default; anything in that array takes the whole line.

Word-by-word acceptance is a separate array, `ZSH_AUTOSUGGEST_PARTIAL_ACCEPT_WIDGETS`, and it's driven by `forward-word` — Alt+F in emacs mode. There's no default Ctrl+Space binding for this.

If you want a custom key to accept a suggestion (whole or partial), you don't invent a new widget name — you bind an existing movement widget and add it to the relevant array. For example, to make Ctrl+Space accept one word at a time:

```zsh
bindkey '^ ' forward-word
ZSH_AUTOSUGGEST_PARTIAL_ACCEPT_WIDGETS+=(forward-word)
```

One tuning option worth knowing: by default it only suggests from history. You can also enable completion-based suggestions:

```zsh
ZSH_AUTOSUGGEST_STRATEGY=(history completion)
```

This means that if history has no match, it falls back to Zsh completions.

### zsh-syntax-highlighting

This plugin is not in the default OMZ bundle — it requires a separate install. It is, however, one of the highest-value things you can add. It highlights commands in real time as you type:

- Commands that exist: green
- Commands that don't exist: red
- Strings and quoted arguments: yellow

The upstream `main` highlighter recognises options, separators and redirections as token types. In its current [default styles](https://github.com/zsh-users/zsh-syntax-highlighting/blob/master/highlighters/main/main-highlighter.zsh), option and command-separator styles are `none`, while redirections are yellow. Styles and installed versions can differ; customise `ZSH_HIGHLIGHT_STYLES` if needed.

The highlighter can flag an unrecognised command such as `pythno script.py` before you press Enter. It does not validate a command's option semantics: `ls --recusrive` can remain unmarked even though `ls` rejects the option. Check the command's help or manual and inspect the complete line before running it; colouring is not proof that a command will succeed.

Install:

```zsh
git clone https://github.com/zsh-users/zsh-syntax-highlighting.git \
  ${ZSH_CUSTOM:-~/.oh-my-zsh/custom}/plugins/zsh-syntax-highlighting
```

A reliable arrangement is to omit it from `plugins=(...)` and source it once at the end of `.zshrc`, after Oh My Zsh, the theme, custom widgets and any hooks that modify the command-line buffer:

```zsh
highlight_dir="${ZSH_CUSTOM:-$HOME/.oh-my-zsh/custom}/plugins/zsh-syntax-highlighting"
source "$highlight_dir/zsh-syntax-highlighting.zsh"
```

The highlighter observes the line editor buffer; it does not need to modify the command being typed. Current upstream uses a `zle-line-pre-redraw` hook on Zsh 5.9 and newer, and hooks run in registration order. A later hook that changes the buffer can leave highlighting out of date. Older versions can wrap widgets instead; widgets defined after the wrapper may not update highlighting. Consult the [upstream load-order explanation](https://github.com/zsh-users/zsh-syntax-highlighting#why-must-zsh-syntax-highlightingzsh-be-sourced-at-the-end-of-the-zshrc-file) for the installed version.

In an interactive Zsh 5.9 session, `zstyle -L zle-line-pre-redraw widgets` shows registered redraw hooks and their order. Test a known command and a misspelling after reloading the configuration; this is a practical smoke test, not proof that every widget or later hook behaves correctly.

### history

The `history` plugin provides convenient aliases:

```zsh
h          # full history (with timestamps if HIST_STAMPS is set in .zshrc)
hs         # history | grep (case-sensitive)
hsi        # history | grep (case-insensitive)
```

```zsh
# Find all git commands you've run
hs git

# Find recent docker run commands
hsi "docker run"
```

These aliases provide shortcuts for repeated filtered-history searches.

### sudo

Press `Esc Esc` (two taps) to prepend `sudo` to the current command line or re-run the last command with `sudo`.

```zsh
# You run:
apt install something-big
# Permission denied.

# Press Esc Esc
# Line becomes:
sudo apt install something-big
```

### extract

The `extract` plugin provides `x` (an alias for `extract`) for a set of recognised filename suffixes, including these examples:

```zsh
x archive.tar.gz
x archive.zip
x archive.bz2
x archive.7z
x archive.tar.xz
x archive.rar
```

The plugin chooses a handler from the filename suffix; it does not identify arbitrary formats from their contents. Supported suffixes and handlers can differ between versions: consult the [upstream plugin](https://github.com/ohmyzsh/ohmyzsh/blob/master/plugins/extract/extract.plugin.zsh) or your installed copy. Each handler needs its corresponding tools (for example, `tar`, `unzip`, or a supported 7-Zip executable), and a matching suffix and installed tool do not guarantee that a damaged or incompatible file can be extracted.

### colored-man-pages <!-- typos: ignore-line --> <!-- Preserve the exact plugin name. -->

Makes `man` pages render with colour instead of monochrome. The improvement is significant for readability, especially for long man pages with lots of structure. No configuration needed; just include it in your plugins list.

### command-not-found

When you type a command that doesn't exist, instead of a bare "command not found" error, the shell suggests the package you need to install:

```text
$ tree
zsh: command not found: tree

Command 'tree' not found, but can be installed with:
sudo apt install tree
```

Requires a compatible system `command-not-found` handler to be installed and configured; support differs by platform. See the plugin's supported-platform list before relying on it.

### timer

Shows how long each command took, appended to the right side of your prompt after the command completes. Useful for scripts and builds where you want a rough sense of runtime without explicitly using `time`.

```text
some-long-command           [12s]
```

No configuration needed. If you find it noisy for short commands, set a minimum threshold:

```zsh
TIMER_THRESHOLD=2  # only show if command took > 2 seconds
TIMER_FORMAT='%d seconds'
```

### rsync

The [bundled plugin source](https://github.com/ohmyzsh/ohmyzsh/blob/master/plugins/rsync/rsync.plugin.zsh) defines these aliases; inspect your installed version with `alias rsync-synchronize` because definitions may change:

```zsh
rsync-copy        # rsync -avz --progress -h
rsync-move        # rsync -avz --progress -h --remove-source-files
rsync-update      # rsync -avzu --progress -h
rsync-synchronize # rsync -avzu --delete --progress -h
```

`-a` enables archive mode, `-v` verbose output, `-z` compression, and `-u` skips a destination file newer than its source. `rsync-synchronize` can **delete destination entries absent from the source** within the transferred directories; it is not a guarantee that the destination becomes an exact copy, because `-u` can retain newer destination files. `rsync-move` removes successfully transferred source files; it is not just a copy. Consult the [rsync manual](https://download.samba.org/pub/rsync/rsync.1) for filters, deletion and transfer semantics.

Before using a destructive alias, identify and back up the destination, check source and destination paths, and preview with the same options plus `--dry-run`. For a directory source, the trailing slash on `source/` copies its contents; omitting it changes the destination path layout. For example, with two already-created disposable directories:

```zsh
# Substitute your own disposable directories and inspect the preview.
rsync -avzu --delete --progress -h --dry-run -- "$source_dir/" "$destination_dir/"
```

A dry run makes no transfer or deletion and is not a rollback. Review deletions and the path layout, and compare modification times where a newer destination may be skipped, before deciding whether to repeat without `--dry-run`. Files or paths can change between preview and execution.

### systemd

Provides short aliases for common `systemctl` operations. There's no `journalctl` coverage in this plugin — if you want short aliases for log commands, those are worth adding yourself.

```zsh
sc-status      # systemctl status
sc-start       # sudo systemctl start
sc-stop        # sudo systemctl stop
sc-restart     # sudo systemctl restart
sc-enable      # sudo systemctl enable
sc-enable-now  # sudo systemctl enable --now
sc-disable     # sudo systemctl disable
sc-disable-now # sudo systemctl disable --now
sc-mask-now    # sudo systemctl mask --now
sc-list-units  # systemctl list-units
```

The read-only `sc-status` and `sc-list-units` aliases do not include `sudo`. The listed state-changing `sc-` aliases use `sudo` by default; newer plugin versions allow a different prefix through `ZSH_SYSTEMD_SUDO`. The corresponding `scu-` aliases use `systemctl --user` without that prefix for user-level units: for example, `scu-status` and `scu-restart`. Check your installed aliases with `alias sc-status sc-start scu-status`, since definitions can change between versions; see the [systemd plugin source](https://github.com/ohmyzsh/ohmyzsh/blob/master/plugins/systemd/systemd.plugin.zsh).

If you interact with systemd services regularly, these cut down the typing considerably.

### mise

The `mise` plugin initialises `mise` (the polyglot version manager, formerly `rtx`) and enables its completions. It runs `mise activate zsh` during shell startup so that tool versions are correctly set in every shell session. Without this, you'd need to call `eval "$(mise activate zsh)"` manually in your `.zshrc`. That `eval` is appropriate only for initialisation code emitted by a locally installed, trusted executable; never adapt the pattern to execute output fetched from the network.

### gh

When the GitHub CLI (`gh`) is available, its plugin generates a completion file in OMZ's cache by running `gh completion --shell zsh` in the background on each plugin load, rather than generating it only once. The existing file can be used while it is refreshed. Details of the refresh and failure handling vary by plugin version, so inspect your installed plugin when diagnosing stale completions. Completion candidates and any dynamic lookups depend on the installed `gh` version and context; the plugin itself supplies the generated completion script. See the [gh plugin source](https://github.com/ohmyzsh/ohmyzsh/blob/master/plugins/gh/gh.plugin.zsh).

### Commonly Worth Trying Next

These are common upgrades in mature setups. None are mandatory, but each can be high leverage in the right workflow.

1. **`vi-mode`**
  - Gives Vim-style command-line editing in Zsh's line editor.
  - Best if you already use Vim/Neovim motions.
  - Skip if you strongly prefer emacs bindings.

2. **`direnv` integration**
  - Auto-loads per-project environment via `.envrc`.
  - Useful for separating project-specific executable search paths and environment variables.
  - Requires the `direnv` binary and disciplined `.envrc` review.

3. **`kubectl` and cloud CLI plugins (`aws`, `gcloud`, `azure`)**
  - Useful completion and aliases when those CLIs are daily tools.
  - Not worth loading if you use them only occasionally.

4. **One version manager strategy (`mise` or `asdf`)**
  - For polyglot stacks, one manager lowers cognitive overhead.
  - Avoid stacking multiple managers unless compatibility forces it.

5. **`starship` prompt (theme alternative)**
  - Strong choice for cross-shell consistency with TOML config.
  - Worth trialling if you routinely jump between shells.

---

## Themes: What a Good Prompt Does

The theme controls what your prompt looks like. When choosing one, consider which information helps you act and whether the prompt remains readable and responsive in your terminal.

### What Information Belongs in a Prompt

A practical prompt should show:

1. **Current directory** — always. Abbreviated to the last 2-3 components if deep.
2. **Git state** — current branch, whether there are staged changes, unstaged changes, untracked files, and whether the branch is ahead/behind the remote.
3. **Last command exit code** — some indication of whether the last command succeeded or failed.
4. **Optionally:** active virtual environment, tool versions, execution time, user@host for remote sessions.

What a prompt should not do: show things that never change (always the same user on the same machine), show timestamps on every line (the `timer` plugin handles that better), or take noticeable time to render.

### robbyrussell

The default theme. Clean, minimal:

```text
➜  example-project git:(main) ✗
```

Shows directory and git branch. The `✗` indicates there are uncommitted changes. It's good for its simplicity, but it doesn't show whether changes are staged vs unstaged, doesn't show remote divergence, and gives no indication of exit status.

### agnoster

A powerline-style theme that uses special Unicode characters to create a segmented prompt:

```text
you@hostname  ~/projects/example-project  main ✘
```

(The segments have coloured backgrounds in the actual terminal.) Shows user, host, path, git branch, and git state. More information than robbyrussell. Requires a Nerd Font or Powerline-patched font; without one, the segment characters render as boxes.

A common `agnoster` variant, `agnoster-timestamp-newline`, adds a timestamp and puts command input on its own line, which makes long paths more readable.

### Powerlevel10k (p10k)

Powerlevel10k is a third-party theme, not bundled with OMZ. As of 12 October 2026, its [upstream README](https://github.com/romkatv/powerlevel10k#powerlevel10k) warns of very limited support: no new features are planned, most bugs will remain unfixed, and help requests will be ignored. An existing setup can still work well, but do not assume that future compatibility problems will be fixed. For a new setup, compare its features with [Starship](https://starship.rs/) and [Pure](https://github.com/sindresorhus/pure) before accepting that maintenance constraint.

What makes p10k different:

- **Configuration wizard** — runs `p10k configure` and walks you through every prompt option interactively, showing previews. You end up with a `.p10k.zsh` config that captures exactly what you chose.
- **Instant prompt** — p10k renders a partial prompt immediately, before the shell finishes loading. Shell startup feels instant even with slow plugins.
- **Async segments** — git status and other slow segments render asynchronously so they don't block input.
- **Transient prompt** — old prompts in the scroll buffer collapse to a minimal form, keeping the terminal cleaner.

For a full git-aware, multi-context prompt (git state, virtualenv, node version, exit status, command timing), p10k's instant prompt and configuration wizard remain useful features. Choose it if those features justify the limited support for your setup.

Install:

```zsh
git clone --depth=1 https://github.com/romkatv/powerlevel10k.git \
  ${ZSH_CUSTOM:-$HOME/.oh-my-zsh/custom}/themes/powerlevel10k
```

Then set `ZSH_THEME="powerlevel10k/powerlevel10k"` and run `p10k configure`.

### Quick Theme Comparison

If you are deciding between common options, this is the short version:

| Theme | Strength | Tradeoff | Best For |
|---|---|---|---|
| `robbyrussell` | Minimal, no setup | Limited status detail | Simple prompt, low cognitive load |
| `agnoster` | Denser git/path signal | Needs patched font, can feel busy | Users who want always-visible context |
| `powerlevel10k` | Rich status, fast rendering, wizard | Very limited upstream support; extra config | Users who accept the maintenance constraint |
| `pure` | Clean async prompt | Less built-in segment breadth | People who want modern and minimal |
| `starship` | Cross-shell consistency | External binary and separate config | Mixed-shell workflows |

---

## Features Most OMZ Users Never Find

### Custom Aliases and Functions in `custom/`

Any `.zsh` file in `~/.oh-my-zsh/custom/` is sourced automatically. This means you don't need to clutter `.zshrc` with personal aliases — put them in `~/.oh-my-zsh/custom/aliases.zsh` and they load automatically and survive OMZ updates:

```zsh
# ~/.oh-my-zsh/custom/aliases.zsh

alias ll='ls -lAh --color=auto'
alias ports='ss -tlnp'
# This contacts a third party, which sees your public IP address and request metadata.
# Do not use it from a network where that disclosure is sensitive.
alias myip='curl --fail --silent --show-error https://api.ipify.org'
alias reload='source ~/.zshrc'
alias ...='cd ../..'
alias ....='cd ../../..'
```

Functions go in the same place or their own file:

```zsh
# ~/.oh-my-zsh/custom/functions.zsh

# Create directory and cd into it
mcd() { mkdir -p "$1" && cd "$1" }

# Quick find by name
f() { find . -name "*$1*" 2>/dev/null }

# Show the last N lines of a log file with color
lf() { tail -f "${1:-/var/log/syslog}" | grep --color=auto -E "ERROR|WARN|INFO|$" }
```

### The `omz` Command

OMZ ships a management command that most users don't know exists:

```zsh
omz update               # Update oh-my-zsh
omz plugin list          # List all available plugins
omz plugin enable git    # Enable a plugin without hand-editing .zshrc
omz plugin disable git   # Disable a plugin
omz theme list           # List available themes
omz theme use agnoster   # Switch theme temporarily
omz changelog            # Show recent OMZ changes
```

The `plugin list` output is useful for discovery — there are plugins for tools you use that you may not know OMZ ships.

### Smart Directory Navigation Without `cd`

Zsh can change directories without typing `cd`, if you enable it:

```zsh
setopt AUTO_CD
```

With this set, typing a directory name alone (without `cd`) changes into it:

```zsh
# Without AUTO_CD:
cd ~/projects/example-project

# With AUTO_CD:
~/projects/example-project
# or if it's in CDPATH:
example-project
```

Combine with `CDPATH` to jump to frequently used directories:

```zsh
CDPATH=.:~:~/projects
```

With this set, typing `example-project` from anywhere searches `.`, `~`, and `~/projects` for that directory name and changes into it if found.

### `z` — Smarter Directory Jumping

The `z` plugin (bundled with OMZ) tracks visited directories and lets you jump to matches by partial name. Its ranking combines visit frequency with time since the last visit:

```zsh
# After you've visited ~/projects/example-project a few times:
z example       # cd's to ~/projects/example-project
z project       # same

# It picks the highest-ranked match for the pattern
z notes         # might jump to ~/projects/example-project/notes
```

This combined ranking (often called "frecency") uses both visit count and access recency. It can reduce repeated path entry in workflows where you revisit the same directories.

`zoxide` is a separate directory-jumping tool with a similar use. It integrates with Zsh and can be configured to replace `cd`. As with other shell initialisation snippets, only `eval` output from a locally installed executable you trust:

```zsh
# Install zoxide, then add to .zshrc:
eval "$(zoxide init zsh --cmd cd)"
# Now 'cd' uses zoxide's frecency ranking
```

### ZSH Suffix Aliases

Zsh supports suffix aliases — aliases that apply to the file extension, so the shell knows what program to use to open a file type:

```zsh
alias -s py=python3
alias -s md=glow       # terminal markdown renderer
alias -s pdf=evince
alias -s html=firefox
```

With these, typing `script.py` at the prompt opens it with `python3`, `README.md` opens with `glow`, and so on. You don't need to prefix the program name.

### Global Aliases

Regular aliases only work at the start of a command. Global aliases work anywhere in a command line:

```zsh
alias -g G='| grep'
alias -g L='| less'
alias -g T='| tail -f'
alias -g NE='2>/dev/null'
alias -g NUL='>/dev/null 2>&1'
```

```zsh
# With global aliases:
ps aux G python     # ps aux | grep python
cat big_log T       # cat big_log | tail -f
some-command NUL    # some-command >/dev/null 2>&1
```

This is a Zsh-specific feature with no Bash equivalent.

### ZSH Line Editor (ZLE) Widgets

Zsh's line editor is programmable. You can write functions and bind them to key sequences:

```zsh
# Paste last argument of last command (already bound to Alt+. by default)
# But you can write custom widgets:

# Widget: prepend sudo to the current command
prepend-sudo() {
  BUFFER="sudo $BUFFER"
  CURSOR=$((CURSOR + 5))
}
zle -N prepend-sudo
bindkey '^[s' prepend-sudo   # Alt+S
```

Realise halfway through typing a command that it needs root? Alt+S prepends `sudo` without you having to jump to the start of the line, type it, and jump back. `BUFFER` is the whole command line as a string, and `CURSOR` is the cursor's character offset into it — direct edits to both are the basic pattern for any custom ZLE widget.

Stock Zsh (not something OMZ adds) provides a related widget: `push-line` (bound to Ctrl+Q in the emacs keymap by default). If you're mid-command and realise you need to run something else first, Ctrl+Q parks your current input, you run what you need, and your original command returns at the next prompt. If terminal flow control is enabled (`stty ixon`), the terminal driver may intercept Ctrl+Q as XON (the resume-output control character) before Zsh receives it. If so, run `stty -ixon` or use the Esc-q alternative binding.

### Configuration Areas Worth Periodic Attention

Beyond plugins and themes, these settings often determine whether a shell feels excellent or annoying:

1. **History policy**
  - Validate `HISTSIZE`, `SAVEHIST`, and history sharing behaviour against real usage.
  - Keep `HIST_IGNORE_SPACE` active and use leading-space deliberately for sensitive commands.

2. **Completion behaviour and cache health**
  - Slow completion is often stale cache or plugin overload.
  - Revisit completion behaviour after major toolchain changes.

3. **Editing mode and keymap consistency**
  - Pick `emacs` or `vi` intentionally and stay consistent.
  - If using vi mode, make insert/normal status obvious in the prompt.

4. **Prompt signal-to-noise**
  - Keep status fields that change decisions (git state, exit code, env) and remove decorative noise.
  - Re-check latency whenever adding new prompt segments.

5. **Executable search path (`PATH`) ordering and shim collisions**
  - Ensure one intentional winner when multiple version managers provide the same binary.
  - Remove duplicate additions to the executable search path across shell files.

6. **Custom file hygiene**
  - Keep aliases/functions/options organised in `custom/` files instead of growing one giant `.zshrc`.
  - Periodically delete stale helpers you no longer use.

7. **Terminal/font compatibility**
  - Nerd/Powerline prompts require compatible fonts.
  - If symbols render as boxes, fix terminal/font config before debugging shell logic.

### High-Leverage Checks Most People Miss

These are small checks that often catch real issues quickly:

1. **Custom guard files are loaded at all**
  - If you keep policy helpers in standalone files (for example, host-execution guards), verify they are explicitly sourced.
  - A correct file in the wrong location is still inactive.

2. **Duplicate settings agree across files**
  - If key behaviour is configured in both plugins and aliases/functions (for example SSH key lifetime), align them.
  - Inconsistent values create hard-to-explain behaviour after reloads.

3. **Generated completions are not rebuilt every shell start**
  - Prefer one-time generation for tools like `just` unless you truly need dynamic regeneration.
  - Rebuilding completion scripts on every startup adds avoidable latency and extra disk I/O.

4. **Theme and prompt ownership are not mixed accidentally**
  - If you use an OMZ theme, avoid silently overriding `PROMPT` later unless intentional.
  - Mixed ownership causes confusing prompt changes and harder troubleshooting.

---

## Worked Example: Auditing an OMZ Setup

This configuration and its observations are hypothetical. The example shows how evidence can lead to a decision; it is not a measurement of a real person's shell. The reader in this scenario uses Git daily, occasionally unpacks archives, and wants a short prompt. They do not currently use fuzzy key bindings. Their goal is to remove surprises without adding features for their own sake.

### Starting Configuration

Their relevant `~/.zshrc` is:

```zsh
export ZSH="$HOME/.oh-my-zsh"
ZSH_THEME="robbyrussell"
plugins=(git extract sudo)
HISTSIZE=100000
SAVEHIST=100000
setopt SHARE_HISTORY
source "$ZSH/oh-my-zsh.sh"
```

They also have this file, which OMZ sources before the theme:

```zsh
# ~/.oh-my-zsh/custom/prompt.zsh
PROMPT='work> '
```

They expected `work> ` but see the theme's prompt. Their first question is whether the custom file failed to load or whether a later setting replaced it. They also want to know what is enabled before deciding what to keep.

### Checks and Decisions

The following transcript shows **illustrative results**, not output measured on a real machine. Run the commands in your own interactive shell: paths, definitions and output depend on your configuration. `whence -w` identifies a shell command's type; it does not establish how often you use it.

```text
% print -r -- $ZSH_THEME
robbyrussell
% print -r -- $PROMPT
[theme prompt, rather than work> ]
% whence -w gst x
gst: alias
x: alias
```

The theme is selected and the two plugin commands are available. The prompt alone does not prove that the custom file ran: a typo or wrong custom directory could produce the same symptom. To test the load-order mechanism, use a fresh directory and the installed OMZ tree as a source. This isolates the shown cache and completion dump and disables updates, but global startup files or inherited settings can still affect the test:

```zsh
if probe=$(mktemp -d); then
mkdir -p "$probe/custom" "$probe/config" "$probe/cache"
printf '%s\n' 'print -r -- CUSTOM_LOADED' 'PROMPT="work> "' > "$probe/custom/probe.zsh"
cat > "$probe/config/.zshrc" <<'EOF'
ZSH_THEME=robbyrussell
plugins=(git extract)
zstyle ":omz:update" mode disabled
source "$ZSH/oh-my-zsh.sh"
print -r -- "FINAL_PROMPT=$PROMPT"
EOF
HOME="$probe" ZDOTDIR="$probe/config" ZSH_CUSTOM="$probe/custom" \
  ZSH_CACHE_DIR="$probe/cache" ZSH_COMPDUMP="$probe/config/.zcompdump" \
  ZSH="$ZSH" zsh -i -c exit
else
  print -u2 -- "Could not create a probe directory"
fi
```

The hypothetical output includes `CUSTOM_LOADED` and then a `FINAL_PROMPT=` value from the theme, rather than `work> `. The marker establishes that the probe file ran and that the later theme replaced its prompt; it does not establish that the original file loaded. In the scenario, the reader separately checks the effective `ZSH_CUSTOM` path and verifies the original file was sourced before concluding it was overwritten. They remove the redundant assignment and keep the theme. If they instead wanted `work> `, they could set `PROMPT` **after** sourcing OMZ in `.zshrc`; they should choose one prompt owner deliberately. The probe uses the installed OMZ version; inspect the temporary files before discarding the directory, and do not substitute your live custom directory for it.

Next they inspect usage and costs. In this scenario they recall using `gst` daily and `x` occasionally, but have never used the sudo widget. They retain `git` and `extract`, remove `sudo`, and restart the shell: changing the array in a running shell does not unload an already defined widget. They check `whence -w x` in the new shell. For a reproducible extraction check, create an archive containing a known file in a temporary directory, run `x` there, and compare the extracted file with its input. For example, in an interactive shell with `extract` enabled:

```{=latex}
\clearpage
```

```zsh
if [[ -n "$probe" && -d "$probe" ]]; then
mkdir -p "$probe/input" "$probe/output"
print -r -- sample > "$probe/input/item.txt"
tar -C "$probe/input" -cf "$probe/sample.tar" item.txt
(cd "$probe/output" && x "$probe/sample.tar")
cmp "$probe/input/item.txt" "$probe/output/item.txt"
print -r -- "cmp exit status: $?"
else
  print -u2 -- "Create the probe directory first"
fi
```

A zero exit status from `cmp` confirms identical bytes for this fixture; the result is illustrative and does not validate other archive formats. They do not add `fzf`: the executable and shell bindings would need separate setup, and no current task calls for them. Readers needing fuzzy selection can follow the fzf section and check their bindings.

They compare `time zsh -i -c exit` several times before and after the change under similar conditions. Suppose both sets vary around 0.2 seconds: that is no evidence of a meaningful speed improvement, and the decision to remove sudo rests on use, not a speed claim. Timing includes shell startup and shutdown and varies with machine and cache state. Likewise, 100,000 shared history entries are a deliberate retention choice here, not an OMZ requirement; the reader keeps it after considering storage and privacy.

### Result and Verification

The resulting relevant configuration is:

```zsh
export ZSH="$HOME/.oh-my-zsh"
ZSH_THEME="robbyrussell"
plugins=(git extract)
HISTSIZE=100000
SAVEHIST=100000
setopt SHARE_HISTORY
source "$ZSH/oh-my-zsh.sh"
```

The redundant `custom/prompt.zsh` assignment is removed. After restarting, the reader checks the prompt, `whence -w gst x`, and archive extraction again. They also check their editing-mode bindings with `bindkey` if they rely on widgets; a removed plugin may leave a binding from another source. These checks establish behaviour in that fresh shell, not that every command or future update will behave identically. Keep a copy of your original configuration before editing, change one thing at a time, and compare fresh shells if a result differs from this scenario.

### Self-Audit Checklist

Use this checklist against your own shell every few months:

1. Does every enabled plugin remove regular friction, or is it leftover experimentation?

2. Is startup still responsive (`time zsh -i -c exit`) after a plugin or theme change?

3. Would optional tools such as `fzf`, `zsh-autosuggestions`, `zsh-syntax-highlighting`, or `z` address a need you actually have?

4. Is your prompt giving useful state (branch, dirty state, exit code) without visual noise?

5. Are aliases/functions in `custom/` so updates do not overwrite your work?

6. Is executable search path order intentional, with no duplicate manager shims?

7. Do key bindings match your editing mode (`emacs` or `vi`) without surprises?

8. Are all critical custom files actually sourced (not just present on disk)?

9. Do duplicated settings (like SSH key lifetimes) match across aliases, plugins, and helper scripts?

10. Are tool completions generated once instead of re-generated on every shell startup?

Several "no" answers can identify configuration areas worth reviewing; the checklist is a prompt for investigation, not a score or diagnosis.

---

## Troubleshooting Common Problems

### Shell Startup Feels Slow

Measure first:

```zsh
time zsh -i -c exit
```

Then isolate cause by temporarily removing half the plugin list, re-measuring, and repeating (binary search). Typical culprits are plugin initializers that shell out to external tools at startup.

### Prompt Changes Are Not Taking Effect

Check order:

1. Is `ZSH_THEME` set before sourcing OMZ?
2. Is the theme overwriting a `PROMPT` assignment in `custom/`, which loads before the theme? Does anything sourced after OMZ in `.zshrc` change it again?
3. If using p10k, is `~/.p10k.zsh` being sourced as expected?

Because theme loading happens late in OMZ startup, prompt variables changed earlier can be overwritten.

### Completions Feel Broken or Inconsistent

Quick checks:

1. Confirm the relevant plugin is in `plugins=(...)`.
2. Start a clean shell and test again.
3. Update OMZ (`omz update`) if the installed completion files may be out of date.

If completion for one command is still missing, inspect that plugin's `.plugin.zsh` file and verify the completion function is actually loaded.

### A Plugin Causes Weird Behaviour

Changing `plugins` in an already-running shell does not unload the functions, aliases or widgets that were sourced earlier. Start a fresh shell with a separate home and configuration directory instead. In an existing OMZ shell, first identify the installation path and create a disposable directory:

```zsh
if [[ -n "$ZSH" && -f "$ZSH/oh-my-zsh.sh" ]] && test_dir=$(mktemp -d); then
  omz_dir=$ZSH
  mkdir -p "$test_dir/custom"
  cat > "$test_dir/.zshrc" <<'EOF'
zstyle ':omz:update' mode disabled
plugins=(git)
source "$ZSH/oh-my-zsh.sh"
EOF
  HOME="$test_dir" ZDOTDIR="$test_dir" ZSH="$omz_dir" \
    ZSH_CUSTOM="$test_dir/custom" HISTFILE="$test_dir/.zsh_history" zsh -i
else
  print -u2 "Check ZSH and temporary-directory creation before continuing."
fi
```

The test shell reads this temporary `.zshrc`, keeps its history under the temporary home, and starts with an empty custom directory; it does not edit your normal `.zshrc`. Global Zsh startup files and inherited environment variables can still affect it, so it is a diagnostic comparison, not a security sandbox. If the problem disappears, exit the test shell and edit only `"$test_dir/.zshrc"` to add candidates in small groups. Reuse the same directory for each fresh shell; do not rerun the creation block:

```zsh
HOME="$test_dir" ZDOTDIR="$test_dir" ZSH="$omz_dir" \
  ZSH_CUSTOM="$test_dir/custom" HISTFILE="$test_dir/.zsh_history" zsh -i
```

Custom plugins and custom settings are deliberately excluded unless you explicitly provide them in the temporary directory; a difference could therefore come from those settings rather than a bundled plugin. Do not copy sensitive credentials or personal history into the test.

When finished, exit the test shell, inspect the path and contents of `test_dir`, and remove only that disposable directory. Restore or change your real configuration deliberately after identifying the cause.

---

## When OMZ Is Not Enough

OMZ is one way to organise Zsh configuration. Whether it suits you depends on the features, startup behaviour, and maintenance model you want.

**Startup speed.** OMZ initialises its configuration, completions, plugins, and theme when a shell starts. The time depends on the machine, configuration, cache state, and plugins, so measure your own interactive startup (for example, with `time zsh -i -c exit`) before changing frameworks. Other plugin managers offer different loading and configuration models; compare them using the same workload rather than assuming they will be faster.

**Configuration control.** OMZ supplies defaults for completion, history, and key bindings. If you want to manage those pieces yourself, a minimal Zsh configuration or another plugin manager may offer a better fit, at the cost of more setup and maintenance.

**Alternatives worth comparing.** Prezto is another Zsh configuration framework. Fish has its own interactive features and scripting syntax, so Bash and Zsh scripts do not transfer unchanged. Nushell uses structured data in its pipeline model rather than treating command output only as text. Compare the features and migration cost against your own use; these differences do not establish a universal ranking.

If you want a preconfigured Zsh setup, OMZ with a deliberately chosen plugin list is one option. A theme such as p10k adds its own maintenance trade-offs, described above.

---

## Quick Reference: What to Do Next

In order of impact:

1. **Install `zsh-syntax-highlighting`** — see the install command above and source it once after the other line-editor customisations.

2. **Add `z`** to your plugins list (no install needed, it's bundled). Use it for a week.

3. **Try `Ctrl+T` and `Alt+C`** after installing `fzf` and enabling its shell key bindings; availability depends on your setup and editing mode.

4. **Try `Esc Esc` and `x`** if the `sudo` and `extract` plugins respectively are enabled. Check the sudo binding for your editing mode.

5. **Consider p10k** if you want a richer prompt with git state detail.

6. **Read `omz plugin list`** — there may be completions for tools you use daily that you didn't know OMZ ships.

---

## Further Reading

- **[Oh My Zsh plugin documentation](https://github.com/ohmyzsh/ohmyzsh/wiki/Plugins)** — browse bundled plugin descriptions, then inspect the linked README or source for the installed version because behaviour can change.
- **[Oh My Zsh customisation guide](https://github.com/ohmyzsh/ohmyzsh/wiki/Customization)** — explains custom plugins, themes, and override files.
- **[Zsh manual: Expansion](https://zsh.sourceforge.io/Doc/Release/Expansion.html), [Options](https://zsh.sourceforge.io/Doc/Release/Options.html), [Line Editor](https://zsh.sourceforge.io/Doc/Release/Zsh-Line-Editor.html), and [Completion System](https://zsh.sourceforge.io/Doc/Release/Completion-System.html)** — consult the sections on parameter expansion, filename generation, history options, widgets, and command completion; local installations also provide `man zsh`.
- **[zsh-autosuggestions](https://github.com/zsh-users/zsh-autosuggestions)** — documents the suggestion strategies, widgets, and key-binding arrays used in this primer.
- **[zsh-syntax-highlighting installation](https://github.com/zsh-users/zsh-syntax-highlighting/blob/master/INSTALL.md)** — documents installation and load-order requirements.
- **[fzf shell integration](https://github.com/junegunn/fzf#key-bindings-for-command-line)** — documents its default command-line key bindings and their installation.
- **[Oh My Zsh `z` plugin](https://github.com/ohmyzsh/ohmyzsh/tree/master/plugins/z)** — documents the bundled directory-jumping plugin and its matching behaviour.
- **[Oh My Zsh `command-not-found` plugin](https://github.com/ohmyzsh/ohmyzsh/tree/master/plugins/command-not-found)** — lists supported platform handlers and setup details.
- **[Powerlevel10k README](https://github.com/romkatv/powerlevel10k#powerlevel10k)** — read its support notice and feature documentation before adopting it; its current support status is summarised above.
- **[zoxide documentation](https://github.com/ajeetdsouza/zoxide)** — explains its Zsh initialisation and directory-jumping options.
- **[Zsh mailing list](https://www.zsh.org/mla/)** — a place for questions about Zsh itself; check the shell and framework versions when applying advice.
