# chezmoi 

Personal dotfiles managed with [chezmoi](https://chezmoi.io).

## Bootstrap

Install chezmoi, then run:

```sh
chezmoi init --apply --source ~/dev/chezmoi https://github.com/ahal/chezmoi
```

You will be prompted for a few options:

- **Enable Mozilla configuration** — use Mozilla email, signing key, and related tools
- **Enable Watchman** — enable Watchman filesystem monitor integration

After answering, chezmoi will apply all dotfiles to your home directory.

## Mealie in Codex

When OpenAI is selected and `enable_mozilla` is false, chezmoi installs the
Mealie MCP launcher, registers it in Codex, and installs the `mealie-recipes`
skill. Recipes added through this skill must include a picture. Other MCP
entries and Codex state are preserved.

The launcher uses uvx and retrieves the Mealie API token from the desktop
Secret Service keyring. The token is never stored in this repository. On a
new machine, store a token from Mealie using the hidden prompt:

```sh
read -rsp 'Mealie API token: ' mealie_token; echo
printf '%s' "$mealie_token" | secret-tool store --label='Codex Mealie MCP' \
  application codex-mealie-mcp server http://192.168.88.201:9925
unset mealie_token
```

A running, unlocked Secret Service keyring and network access to Mealie are
required. Restart the Codex session after applying the configuration.
