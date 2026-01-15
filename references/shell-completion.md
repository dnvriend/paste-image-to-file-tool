# Shell Completion

The CLI provides native shell completion for bash, zsh, and fish shells.

## Supported Shells

| Shell | Version Requirement | Status |
|-------|-------------------|--------|
| **Bash** | >= 4.4 | Supported |
| **Zsh** | Any recent version | Supported |
| **Fish** | >= 3.0 | Supported |
| **PowerShell** | Any version | Not Supported |

## Quick Setup (Temporary)

```bash
# Bash - active for current session only
eval "$(paste-image-to-file-tool completion generate bash)"

# Zsh - active for current session only
eval "$(paste-image-to-file-tool completion generate zsh)"

# Fish - active for current session only
paste-image-to-file-tool completion generate fish | source
```

## Permanent Setup

```bash
# Bash - add to ~/.bashrc
echo 'eval "$(paste-image-to-file-tool completion generate bash)"' >> ~/.bashrc
source ~/.bashrc

# Zsh - add to ~/.zshrc
echo 'eval "$(paste-image-to-file-tool completion generate zsh)"' >> ~/.zshrc
source ~/.zshrc

# Fish - save to completions directory
mkdir -p ~/.config/fish/completions
paste-image-to-file-tool completion generate fish > ~/.config/fish/completions/paste-image-to-file-tool.fish
```

## File-based Installation (Better Performance)

For better shell startup performance, generate completion scripts to files:

```bash
# Bash
paste-image-to-file-tool completion generate bash > ~/.paste-image-to-file-tool-complete.bash
echo 'source ~/.paste-image-to-file-tool-complete.bash' >> ~/.bashrc

# Zsh
paste-image-to-file-tool completion generate zsh > ~/.paste-image-to-file-tool-complete.zsh
echo 'source ~/.paste-image-to-file-tool-complete.zsh' >> ~/.zshrc

# Fish (automatic loading from completions directory)
mkdir -p ~/.config/fish/completions
paste-image-to-file-tool completion generate fish > ~/.config/fish/completions/paste-image-to-file-tool.fish
```

## Usage

Once installed, completion works automatically:

```bash
# Tab completion for commands
paste-image-to-file-tool <TAB>
# Shows: completion

# Tab completion for options
paste-image-to-file-tool --<TAB>
# Shows: --verbose --version --help

# Tab completion for shell types
paste-image-to-file-tool completion generate <TAB>
# Shows: bash zsh fish
```

## Getting Help

```bash
# View completion installation instructions
paste-image-to-file-tool completion --help
```
