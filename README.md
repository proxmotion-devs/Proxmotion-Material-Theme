# Material for Proxmotion

A Material Design 3 inspired admin theme for Proxmotion Theme API 1.x.
Built with the panel’s Vue components and Lucide icons. No extra runtime
dependencies or font requests.

- Light and dark surfaces, rounded navigation and tonal controls
- Responsive dashboard with links to server status filters
- Authentication card with the original language switcher and passkey flow

## Install

Use a Proxmotion source checkout with Theme API 1.x, PHP, Composer and npm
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

## Release packages

Download the .proxtheme file from [Releases](https://github.com/proxmotion-devs/Proxmotion-Material-Theme/releases).
It is a ZIP archive containing a single material directory. Compare its SHA-256
with the release notes. In a clean panel checkout, use the following commands
instead of the git clone step above, then build both themes as documented.

```sh
sha256sum material-1.0.0.proxtheme
unzip material-1.0.0.proxtheme -d themes
```

The package contains source code. Theme API 1.0 requires a frontend rebuild.

### Maintainers

Pull requests and main pushes validate and package the theme. To publish,
commit the new numeric version in theme.json, then tag the matching commit
and push the tag (for example, v1.0.0). Only matching tags publish a release.
Run `python3 .github/package.py v1.0.0` locally with Python 3.10+ to test packaging.

If a tag push did not trigger Actions, push a recovery branch from main
with `git push origin main:refs/heads/release/v1.0.0`. The workflow checks
out the existing tag for packaging. It does not replace existing releases.
