# kimostore-index

The app list for the Kimo OS Store. Every app is two files at the root of this repo:

| File | What it is |
|---|---|
| `<id>.meta` | App info (format below). The file name is the app's id: lowercase letters, numbers and `-`, for example `radio-garden.meta`. |
| `<id>.png` | 512×512 square icon. The TV shrinks it and saves it, so the icon still shows with no Wi-Fi. |

Kimo OS reads this repo through the GitHub API (`/repos/<owner>/kimostore-index/contents/`), so new apps show up as soon as you push. No build step and no list file to keep in sync.

## .meta format

```ini
[KIMO]
Name="App Name"
Version="1.0.0"
Developer="KimoAnon"
Description="One short line shown in the Store"
Category="Games"
Type="web"
Url="https://example.com"
```

| Key | Required | Notes |
|---|---|---|
| `Name` | yes | Up to 40 characters. |
| `Version` | yes | Bump it to push an update; TVs that have the app installed get an **Update** button. |
| `Developer` | yes | |
| `Description` | no | One line, up to 80 characters. |
| `Category` | no | `Streaming`, `Music`, `Games`, `Tools`, or anything new (it becomes a new Store tab). Default `Tools`. |
| `Type` | no | `web` (default) or `package`. |
| `Url` | web apps | The `https://` page the kiosk opens. |
| `Download` | packages | The `https://` link to the `.kpk` file. |
| `Sha256` | packages | SHA-256 of the `.kpk`. The TV refuses the download if it doesn't match. |
| `Wifi` | no | `yes`/`no`. Default: `yes` for web apps, `no` for packages. |
| `Featured` | no | `yes` puts it on the Featured tab. |
| `Unlisted` | no | `yes` hides the app from the Store but keeps it in the index: TVs that already have it keep it (and still get updates), nobody new can install it. Remove the line to bring it back. Needs Kimo OS 0.3.4 or newer. |
| `TV` | no | `yes` makes the browser present itself as a smart TV (`… SMART-TV; Tizen 4.0` added to the user agent) while this app is open. Needed for TV-style sites such as `youtube.com/tv`, which otherwise redirect to the desktop site. |

Lines starting with `;` or `#` are comments. Keys are case-insensitive. Only `https://` links are accepted.

## The two kinds of app

**Web app (`Type="web"`).** It's just a website: Netflix, YouTube, Twitch, Radio Garden. "Installing" only saves the .meta and the icon; opening it loads `Url` full screen in the Chromium kiosk. This works today, and it's the right choice for any streaming service.

**Package (`Type="package"`).** An offline app you build yourself, such as a game or a tool. It's an HTML/JS app zipped up as a `.kpk`:

```
chess.kpk  (a normal .zip renamed)
├── index.html      ← entry point, opened in the kiosk
├── app.js / style.css / assets/...
└── (optional) app.meta  ← same format, the TV ignores it if this repo's copy differs
```

Rules for packages:
- Everything is local: no network unless `Wifi="yes"`.
- Use the Gamepad API or plain arrow keys, Enter and Escape. Kimo's input mapper already turns controller buttons into those keys.
- Keep it light. The target is a 2010 dual-core Pentium (P6100) with 2 GB of RAM and first-gen Intel HD graphics. WebGL 2 works in software, but simple canvas or DOM games run best.
- The TV unpacks it to `/var/lib/kimo/apps/<id>/www/`, serves it at `http://127.0.0.1:7700/apps/<id>/`, and keeps the `.kpk` in `/var/lib/kimo/pkg/` so it can be reinstalled offline.
- `Sha256=` is required: the TV refuses a package without one, or one that doesn't match.

## Where to host the download (`Download=`)

**Small packages (under ~1 MB)** can live in this repo's `packages/` folder, like `packages/puzzle-box.kpk` (its source is in `packages/puzzle-box/`). The link is `https://raw.githubusercontent.com/deep-v2/kimostore-index/main/packages/<file>.kpk`. The Store ignores everything in `packages/`; only `.meta` files at the root are apps.

**Bigger packages** get their own repo and a **GitHub Release**, so this repo stays small and the TV loads it fast:

1. Make a repo, for example `deep-v2/kimo-chess`, with the app's source.
2. Zip the app folder, rename it to `chess.kpk`, and get its hash:
   - Windows: `certutil -hashfile chess.kpk SHA256`
   - Linux/macOS: `sha256sum chess.kpk`
3. Create a release tagged `v1.0.0` and attach `chess.kpk`.
4. The download link is always:
   `https://github.com/<owner>/<repo>/releases/download/<tag>/<file>`
5. Put that link in `Download=`, the hash in `Sha256=`, and the same version in `Version=`.

To update: make a new release (`v1.1.0`), then change `Download`, `Sha256` and `Version` here. TVs see the update the next time they open the Store.

## Pointing a TV at this repo

The prototype defaults to `deep-v2/kimostore-index`. Change it in **Settings › System › Store index** (type `owner/repo`).

Note: anyone who can push to this repo decides what every TV opens. Turn on branch protection, and only merge apps you've checked.
