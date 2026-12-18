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
