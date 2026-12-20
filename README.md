<p align="center"><img src="docs/lg/icon.png" width="96" height="96" alt="LEZOQ IPTV"></p>

<h1 align="center">LEZOQ IPTV</h1>
<p align="center"><b>Your IPTV. On the big screen.</b><br>
A free IPTV player for Samsung, LG, Android TV, Fire TV and Windows. No ads, nothing to sign up for.<br>
<a href="https://lezoq.com">lezoq.com</a> · <a href="https://github.com/improsina-oss/Lezoq/releases/latest">Download</a> · <a href="https://ko-fi.com/lezoq">Support on Ko-fi</a></p>

![The LEZOQ IPTV home screen](docs/screens/home.jpg)

> **⚠️ LEZOQ IPTV is only a media player.** It does **not** provide, host, sell or include any channels, movies,
> series or playlists, and it is not affiliated with any IPTV provider. You sign in with the IPTV subscription you
> already have the right to watch. See the [Disclaimer](#disclaimer).

## Contents
- [Install it](#install): [Fire TV](#fire-tv) · [Android TV](#android-tv--google-tv) · [Samsung](#samsung) · [LG](#lg) · [Windows](#windows-pc)
- [Add your subscription](#add-your-subscription)
- [What it can do](#what-it-can-do)
- [Using the remote](#using-the-remote)
- [Problems and questions](#problems-and-questions)
- [Disclaimer](#disclaimer) · [License](#license)

## Install

| Your device | How hard? | Time |
|---|---|---|
| **Amazon Fire TV** (Stick, Cube, Fire TV smart TVs) | Easy | about 5 minutes |
| **Android TV / Google TV** (Chromecast, Shield, Sony, TCL, Hisense…) | Easy | about 5 minutes |
| **Samsung** (2018 and newer) | Medium | needs a phone or computer once |
| **LG** (webOS 6 and newer, 2021+) | Harder | needs a computer once |
| **Windows PC** (Windows 10 and 11) | Easy | about 2 minutes |

### Fire TV
1. On the Fire TV, open **Find**, search for **Downloader** and install it (free).
2. Go to **Settings → My Fire TV → Developer options → Install unknown apps** and turn it on for **Downloader**.
   - No *Developer options*? Go to **Settings → My Fire TV → About**, click your device's name **7 times**, then go back.
3. Open **Downloader**, type the code **`7548488`** and press **Go**
   (or type the address [`improsina-oss.github.io/Lezoq/apk`](https://improsina-oss.github.io/Lezoq/apk/)).
4. The newest version downloads by itself. Choose **Install**, then **Open**.

> Some of the newest Fire TV devices run **Vega OS** and can't install apps from outside Amazon's store.

### Android TV / Google TV
1. Install **Downloader** from Google Play on the TV.
2. Allow it to install apps: **Settings → Apps → Security & restrictions → Unknown sources → Downloader**.
3. Open Downloader, type **`7548488`** and press **Go**. Choose **Install**, then **Open**.

You can also download the `.apk` from the [latest release](https://github.com/improsina-oss/Lezoq/releases/latest)
on a computer, copy it to a USB stick and open it on the TV with a file manager.

### Samsung
Samsung TVs only accept apps from outside their store when the app is made for *your* TV. The free tool
**Apps2Samsung** does that for you.

1. **On the TV:** open **Apps**, press **1 2 3 4 5** on the remote, switch **Developer mode** on and type the address
   of the phone or computer you'll use in **Host PC IP**. Turn the TV off and on.
2. **On your phone or computer** (same Wi-Fi as the TV): get
   [Apps2Samsung](https://github.com/Apps2Samsung/Apps2Samsung/releases/latest), find **LEZOQ IPTV** and choose
   **Install**. The first time it asks you to sign in with a free Samsung account.

### LG
LG only allows outside apps through its **Developer Mode** app plus the free **Homebrew Channel**. You set this up once
with a computer on the same Wi-Fi; after that, installing and updating happens on the TV.

1. **Developer Mode:** create a free account at [webostv.developer.lge.com](https://webostv.developer.lge.com).
   On the TV install **Developer Mode** from the LG Content Store, sign in, turn **Dev Mode Status** on (the TV
   restarts), then turn **Key Server** on and note the TV's IP address and passphrase.
2. **Homebrew Channel:** on the computer install
   [webOS Dev Manager](https://github.com/webosbrew/dev-manager-desktop/releases/latest), choose **Add device**, type
   the IP address and passphrase, then install **Homebrew Channel** from its **Apps** tab.
3. **LEZOQ IPTV:** on the TV open **Homebrew Channel → Settings → Add repository** and enter
   ```
   https://improsina-oss.github.io/Lezoq/lg/apps.json
   ```
   Then find **LEZOQ IPTV** in the list and choose **Install**. New versions show up there by themselves.

> **Developer Mode runs out.** The Developer Mode app shows the time left as *Remain Session*. Press **Extend**
> before it ends, or the TV removes the apps installed this way.

Prefer the file? Install [`LezoqIPTV-lg-webos.ipk`](https://github.com/improsina-oss/Lezoq/releases/latest/download/LezoqIPTV-lg-webos.ipk) from the latest release with webOS Dev Manager.

### Windows PC
1. Download `LezoqIPTV-windows.zip` from the [latest release](https://github.com/improsina-oss/Lezoq/releases/latest).
2. Right-click it → **Extract All…** and keep the folder.
3. Open **`LezoqIPTV.exe`**. If Windows says it protected your PC, click **More info → Run anyway**.

## Add your subscription
1. Open **LEZOQ IPTV** and choose **Add IPTV playlist**.
2. Type what your IPTV provider gave you: a name you like, the **server address** (e.g. `http://example.com:8080`),
   **username** and **password**.
3. Save. Channels, movies and series load, and your subscription's expiry date shows at the top.

**Easier: use your phone.** The window also shows a **QR code**. Scan it, type the login on your phone (or paste your
M3U link) and press **Send**: it appears on the TV, sent encrypted with a key only your TV has.

## What it can do
| | |
|---|---|
| ![Live TV](docs/screens/live-tv.jpg) | ![Movie details](docs/screens/movie-details.jpg) |
| **Live TV** with a TV guide (now and next), favourites, and channel up/down while you watch. | **Movies and series** with posters, ratings, plots, *My List* and *Continue watching*. |
| ![Movies](docs/screens/movies.jpg) | ![Series details](docs/screens/series-details.jpg) |
| **Search** across channels, movies and series. | **Seasons and episodes**, with the next episode playing by itself. |

- **Continue where you stopped**: movies and episodes remember your spot.
- **Audio language and subtitles**, picture size and a **sleep timer** in the player.
- **Parental lock** for adult categories with a PIN (starting PIN **0000**, change it in Settings), and an option to hide 18+ content.
- **Persian and English**: the app follows your TV's language; Persian reads right-to-left.
- **YouTube channels** you add yourself.
- **Older TVs too**: Samsung from 2018 (Tizen 4) on.

## Using the remote
The arrows move around, **OK** selects and **Back** goes back.

| To… | Samsung / LG | Fire TV | Other Android TV |
|---|---|---|---|
| Add to / remove from **My List** | 🟡 Yellow | **☰** Menu | **Hold OK** |
| Remove from **Continue watching** | 🔴 Red | **☰** Menu | **Hold OK** |
| Change channel while watching | **CH ▲▼** or **▲▼** | **▲▼** | **▲▼** |
| Channel list while watching | **◀** | **◀** | **◀** |
| Audio, subtitles, picture size, sleep timer | **▲** while watching | same | same |

## Problems and questions
**A live channel freezes or won't play.** Go to **Settings → Live TV stream type** and switch between *MPEG-TS* and
*HLS*. If it still won't play, the channel may be down at your provider.

**It says my login is wrong or expired.** Check the server address, username and password with your provider. Only
your provider can fix a subscription problem.

**"Too many connections".** Your subscription allows a limited number of screens at once. Stop watching elsewhere.

**Samsung: Apps2Samsung can't find my TV.** Phone/computer and TV must be on the same Wi-Fi. Check the phone's or
computer's address again, put it in **Developer Mode → Host PC IP**, and restart the TV.

**LG: the app disappeared after a few weeks.** Developer Mode ran out. Turn **Dev Mode Status** on again, reinstall
Homebrew Channel and LEZOQ IPTV, and press **Extend** next time.

**I forgot my parental PIN.** The starting PIN is **0000**. If you changed it, reinstall the app (on Android you can
clear the app's data instead). You'll need to add your subscription again.

**Does it cost anything? Does it include channels?** The app is free and includes no channels.

Still stuck? Email **[hello@lezoq.com](mailto:hello@lezoq.com)** or [open an issue](https://github.com/improsina-oss/Lezoq/issues) with your TV model and what happens.

## Keep it free
The app has no ads and costs nothing. If it earned a place on your TV, you can help keep it going on
**[Ko-fi](https://ko-fi.com/lezoq)**.

## Disclaimer
- **LEZOQ IPTV is only a media player.** It does not provide, host, sell or include any channels, movies, series,
  playlists or other content, and it is not affiliated with, endorsed by or connected to any IPTV provider.
- It does **not** provide hacked, pirated, cracked or otherwise illegal content, and it **must not** be used to
  access such content.
- **Use it only with content and subscriptions you have the legal right to use.** You alone are responsible for the
  content you access with it. The author (**LEZOQ**) is not responsible for any misuse.

This notice is not legal advice.

## License
**Free for personal use**: see [LICENSE](LICENSE). You may use it, install it for your family and share it **for
free**. Selling it, charging for access, using it for paid IPTV or reseller services, or publishing it on an app
store needs written permission first: **[hello@lezoq.com](mailto:hello@lezoq.com)**.

This repository holds the releases, the install pages and the LG app list. The app's source code is not published here.
