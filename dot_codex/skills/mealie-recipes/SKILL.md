---
name: mealie-recipes
description: Add or import recipes into the user's Mealie library, including a recipe picture and verification. Use for Mealie recipe creation and import requests.
---

# Mealie recipes

Every recipe added to this user's Mealie library must have a picture. Prefer the source recipe's food photo. Verify the saved recipe has an image before reporting completion. If a picture cannot be attached, explicitly report the incomplete result.

Use the connected Mealie MCP tools when they support the requested operation. Check for an existing recipe before creating one. Preserve the source URL and verify the saved name, ingredients, instructions, servings, and timing against the source.

For ordinary webpages, try URL import. If it fails, read the webpage and create the recipe from its ingredients and instructions. Do not abandon a suitable recipe just because scraping failed.

When the user requests Mealie's “Add with AI,” use its AI importer rather than calling manual creation an AI import. The currently connected MCP exposes ordinary URL import but no dedicated AI import tool. If necessary, inspect the installed server's OpenAPI schema and use the authenticated API. The tested endpoint is `POST /api/recipes/create/ai`, with multipart `url` or `content` fields. If URL fetching fails, provide extracted recipe text as `content`. Verify the result and restore the source URL if the AI importer omitted it. Recheck tool capabilities and server schema if they change.

If Mealie cannot fetch the photo URL, download the source photo and upload it with `upload_recipe_image_file`. Budget Bytes returned HTTP 400 through Mealie and HTTP 403 on direct image downloads during testing; its original photo was successfully retrieved through the WordPress image CDN at `https://i0.wp.com/www.budgetbytes.com/<original-image-path>`. Use this fallback when relevant, without assuming it is always needed or available.

Creation may save the recipe before failing at a later stage such as image attachment. If an error includes `created_slug`, inspect that recipe and resume the failed step; do not create a duplicate. After a timeout or ambiguous response, check the library before retrying a creation request.

Use existing credentials without printing them. The local MCP launcher's location can be found in Codex's MCP configuration; inspect its credential lookup when direct API access is needed. Do not change Mealie's AI provider configuration merely to perform an import test.
