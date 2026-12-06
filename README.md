# chezmoi

Personal dotfiles managed with [chezmoi](https://chezmoi.io).

## Bootstrap

Install chezmoi, then run:

```sh
chezmoi init --apply --source ~/dev/chezmoi https://github.com/ahal/chezmoi
```

You will be prompted for a few options:

- **Enable Mozilla configuration** — use Mozilla email, signing key, and related tools
- **Immich URL** — set the server URL, or leave empty to disable the Immich skill
- **Mealie URL** — set the server URL, or leave empty to disable Mealie
- **Enable Watchman** — enable Watchman filesystem monitor integration

After answering, chezmoi will apply all dotfiles to your home directory.

## Mealie in Codex

When OpenAI is selected and `mealie_url` is nonempty, chezmoi installs the
Mealie MCP launcher, registers it in Codex, and installs the `mealie-recipes`
skill. Recipes added through this skill must include a picture. Other MCP
entries and Codex state are preserved.

The launcher uses uvx and retrieves the Mealie API token from the desktop
Secret Service keyring. The token is never stored in this repository. On a
new machine, set `mealie_url` under `[data]` in
`~/.config/chezmoi/chezmoi.toml`, then store a token from Mealie using the
hidden prompt:

```sh
mealie_url="$(chezmoi execute-template '{{ get . "mealie_url" }}')"
read -rsp 'Mealie API token: ' mealie_token; echo
printf '%s' "$mealie_token" | secret-tool store --label='Codex Mealie MCP' \
  application codex-mealie-mcp server "$mealie_url"
unset mealie_token mealie_url
```

A running, unlocked Secret Service keyring and network access to Mealie are
required. Restart the Codex session after applying the configuration.
