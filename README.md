# Material for Proxmotion

A Material Design 3 inspired admin theme for Proxmotion Theme API 1.x.
Built with the panel’s Vue components and Lucide icons. No extra runtime
dependencies or font requests.

- Light and dark surfaces, rounded navigation and tonal controls
- Responsive dashboard with links to server status filters
- Authentication card with the original language switcher and passkey flow

## Install from the panel

Material 1.0.2 targets **Proxmotion 1.0.9-beta.3** (Theme API 1.2).
Download the matching signed `material-1.0.2.proxtheme` and `SHA256SUMS`
from [Releases](https://github.com/proxmotion-devs/Proxmotion-Material-Theme/releases).
Check the download with `sha256sum --check SHA256SUMS`. The GitHub source
ZIP and the original 1.0.0 archive contain uncompiled sources.

In **Settings → Appearance**, upload the file, review the publisher, confirm installation,
then choose **Activate**. Use **Restore default** before uninstalling.
A signed package also works with the extension `.zip`.
Use a panel installation without an operator-deployed Material build.

Proxmotion 1.0.9-beta.3 includes Material's public key.
If you use Material 1.0.1 with Proxmotion 1.0.6-beta.7, verify [material.pub](material.pub)
against an independently verified copy before adding it as the `material` key
in the JSON object in `PANEL_THEME_KEYS`. Refresh the panel configuration
cache after editing that setting.

## Build from source (development)

Use a Proxmotion 1.0.9-beta.3 source checkout, PHP, Composer and npm
dependencies installed. Run these commands from the panel directory in a
POSIX shell.

```sh
git clone https://github.com/proxmotion-devs/Proxmotion-Material-Theme.git themes/material
PANEL_THEME=default npm run build
PANEL_THEME=material npm run build
```

Deploy the entire public/build directory. Set `PANEL_THEME=material` in
the panel environment and run `php artisan config:cache`. Building default
again clears custom builds, so always build Material last.

For development run `PANEL_THEME=material npm run dev`. On PowerShell set
`$env:PANEL_THEME = 'material'` before running npm commands.

## Upgrades and rollback

Rebuild against every panel release. Check the dashboard screen contract
and run `npm run types:check` and `PANEL_THEME=material npm test`.
To revert, set `PANEL_THEME=default`, refresh the configuration cache
and restart any running Vite development server.

## License

AGPL-3.0. The dashboard adapts the Proxmotion default theme.

## Maintainers

The workflow builds against the pinned panel commit. For each new panel
release update the pin, release notes and compatibility instructions, and
increment the numeric version in theme.json. Test in a clean build checkout
with the theme sources under `panel/themes/material`.

A `codex/material-candidate-vX.Y.Z` branch builds an official signed
workflow artifact for testing. Publishing the release requires its version
tag.

```sh
(cd /path/to/panel && THEME_PACKAGE=1 PANEL_THEME=material npm run build)
python3 .github/package.py /path/to/panel
(cd dist && sha256sum --check SHA256SUMS)
```

Use a fresh dist directory. Without a tag the script generates a one-time
test key. Pull requests and main pushes never publish these packages.
For releases set the Actions secret `MATERIAL_SIGNING_KEY` (base64 Ed25519
64-byte secret key) and variable `MATERIAL_PUBLIC_KEY` (matching base64
32-byte public key). Keep signing credentials outside the repository.
Protect release tags and recovery branches. Push a matching tag such as
`v1.0.1`. To retry an existing tag push `release/v1.0.1` from main. The
workflow checks out that tag, verifies the package with the panel's installer
and publishes the archive and checksums. Never reuse a released version.
