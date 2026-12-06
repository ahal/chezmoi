---
name: immich
description: Search, view, and organize photos and albums in the user's Immich server through its REST API. Use for requests involving the user's Immich photo library.
---

# Immich

Use the direct API helper bundled with this skill. It reads the server URL
rendered from chezmoi's `immich_url` and retrieves the API key internally from
GNOME Keyring (`application=codex-immich`, `server=<configured URL>`). Do not
print the key, put it in command arguments, or retrieve broader credentials
when the dedicated account cannot access something.

```sh
python3 ~/.codex/skills/immich/scripts/immich.py GET '/albums?shared=true'
python3 ~/.codex/skills/immich/scripts/immich.py GET '/albums/ALBUM_ID'
```

The helper accepts an HTTP method and an API-relative path, with optional
`--data '{"key":"value"}'` or `--data @body.json` for JSON requests. Use
`--output /tmp/immich-preview.jpg` for image responses, then inspect the image
with the available image-viewing tool. Do not print binary responses.

The intended credential belongs to a dedicated regular user with only selected
albums shared with it. Album sharing controls the accessible photos; API key
permissions control available operations. Treat HTTP 401/403 as an access
boundary, not a reason to try the owner's account or local library files.

Start with albums shared with the account; the default album listing may omit
shared albums. Read the selected album's assets before retrieving individual
photos. Global search may not include shared assets on every Immich version;
an empty search does not prove that a shared album is empty.

Use https://api.immich.app/ for endpoint documentation and check compatibility
with the installed version (`GET /server/version`, if permitted). The current
documentation may describe a newer major version. Verify request schemas for
searches, image retrieval, and mutations rather than guessing them. The helper
adds `/api` automatically and refuses redirects to avoid forwarding credentials.

Retrieve previews for visual inspection unless originals are needed. Keep
downloads and metadata limited to the user's task. Access to a photo does not
authorize publishing it or creating public share links. Confirm destructive or
bulk changes unless already explicitly authorized. After a mutation, read back
the affected resource; after an ambiguous failure, inspect state before retrying.
