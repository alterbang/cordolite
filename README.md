<h1 align="center">Cordolite</h1>

<p align="center">
  <b>A home screen bar for rooted LG webOS TVs, with cut corners.</b><br>
  A fork of <a href="https://github.com/msavox/cordolo">Cordolo</a> by msavox, itself a fork of <a href="https://github.com/rawinek/webos-homebar">Homebar</a> by rawin.
</p>

![Cordolite's Home row in the Volt theme over a film scene: the focus moves along the apps, the inputs and the shortcuts, and at each move the ring snaps on, the chevrons light up and a line shoots over the name](docs/screenshots/cordolite-home.gif)

Cordolite is a home screen for rooted LG webOS TVs. Press HOME and a bar comes
up at the bottom of the screen, over whatever is playing: your favourite apps,
the TV's inputs, all your apps and a System page. The picture stays where it
is. Press HOME again, or BACK, and it is gone.

It is a smaller [Cordolo](https://github.com/msavox/cordolo), which is
[Homebar](https://github.com/rawinek/webos-homebar) 0.20.3 with a look of its own
and a few additions. The race, its sounds and the screensaver are gone, and the text
is in the TV's own font: installed, it takes some 0.6 MB instead of 40. The documentation is in
[docs](docs/README.md).

## What it adds to Homebar

<table>
  <tr>
    <td width="50%"><img src="docs/screenshots/cordolite-ice.jpg" alt="The Home row in the Ice theme, cyan on deep blue"></td>
    <td width="50%"><img src="docs/screenshots/cordolite-flare.jpg" alt="The Home row in the Flare theme, orange on a light base"></td>
  </tr>
  <tr>
    <td><b>Cut themes.</b> Volt, Ice and Flare: tiles, inputs, shortcuts, the clock, the weather and the key hints have two corners cut at 45°, and the focus ring and the app icons follow the shape. Volt is the theme a new install starts with; Homebar's nine themes are still there.</td>
    <td><b>Motion.</b> In a cut theme, each move of the focus snaps the ring onto the tile, lights a row of chevrons and shoots a line over the name, next to a counter such as 02 / 11. Three short lines run round the edge of the screen while the bar is open. <i>Animations</i> off stops all of it.</td>
  </tr>
  <tr>
    <td colspan="2"><img src="docs/screenshots/cordolite-place-results.jpg" alt="The weather place typed on the TV: a grid of letters and the places found"></td>
  </tr>
  <tr>
    <td colspan="2"><b>The weather place, typed on the TV.</b> OK on <i>Weather place</i> opens a grid of letters, for the arrows or the pointer; <i>Search</i> lists the places found. The phone and its code still work.</td>
  </tr>
</table>

- **ScummVM games as apps** (overlay and System HOME): each game in ScummVM's
  list is a tile of its own, with its icon, and opens straight into the game.
- **Quick panel**: ▲ on the Home row for the sleep timer, the sound output, the
  picture mode, the panel light and *Dark screen*, without leaving what is on.
- **Live inputs** (*Inputs → Light on inputs that are on*): a small light on
  each input whose device is on, as far as the TV can tell. Behind a receiver,
  the input is named after the device in use rather than the receiver.
- **Dark screen**: the whole screen black over any app, with the sound still on.
  On the *System* page, and on the Home row if switched on in *Shortcuts*.
- **Same height on the Home row** (*Look*): apps, TV, inputs and shortcuts as
  tall as *Tile size* says; an input can be wider than a tile, never taller.
- **Weather on the left** (*Top bar*): the weather in its own box in the top
  left corner, with the place's name.

The animation and the screenshots are drawn on a computer from the panel's own
code, with placeholder app icons; the scene behind the bar is a drawing too.

## State of this fork

- Cordolo was developed on an LG B4 with webOS 11.2, in the System HOME method. The
  other methods and webOS versions are Homebar's code and are not tested again here.
- The app id (`org.rawin.launcher`) and the folders on the TV keep Homebar's
  names, so Cordolite installs over Homebar or Cordolo and keeps the favourites
  and settings. For the same reason they cannot be installed side by side.
- The settings menu and the place picker still have Homebar's straight or
  rounded corners.

## Install

You need a rooted TV with the
[Homebrew Channel](https://github.com/webosbrew/webos-homebrew-channel) and a
root shell (SSH or telnet). Log in to the TV as root, then:

```sh
cd /tmp
curl -fL -o cordolite.tar.gz https://github.com/alterbang/cordolite/releases/latest/download/cordolite.tar.gz
rm -rf cordolite && tar xzf cordolite.tar.gz
sh cordolite/install.sh
```

`sh cordolite/install.sh --probe` shows the webOS found and the method
that fits, and changes nothing. Updating, uninstalling and the launch methods
are in [Install, update, uninstall](docs/install.md); which TVs work, in
[Compatibility](docs/compatibility.md). *Launcher settings → Updates* reads
this repository's releases.

## Build and test

```sh
python3 tools/build.py            # dist/cordolite.tar.gz
python3 tools/render-panel.py --theme cut_volt --out /tmp/shots   # needs PySide6
for t in tests/*.py; do QT_QPA_PLATFORM=offscreen python3 "$t"; done
for t in tests/*.js; do node "$t"; done
```

Two tests fail in Homebar 0.20.3 as well and are not this fork's:
`input-icons-quality.py` and `mode-bridge.py`. More in
[Development](docs/development.md).

## Credits and licence

Cordolite is a fork of [Cordolo](https://github.com/msavox/cordolo) by msavox, built
on Homebar by [rawin](https://github.com/rawinek/webos-homebar); the About page in
the panel says so and keeps rawin's support link.

Cordolite is under the GNU Affero General Public License, version 3: see
[LICENSE](LICENSE). Homebar's own code is MIT, and its notice is kept in
[LICENSE-MIT](LICENSE-MIT); what Cordolo and Cordolite changed and added is AGPL-3.0. The
details are in [NOTICE](NOTICE).

The panel uses the TV's own font, Museo Sans. Inter, in [tools/fonts](tools/fonts), stands
in for it in tests and pictures. The cut themes' titles are in Michroma or Chakra Petch
([ui/fonts](ui/fonts), cut down to Latin). All three are under the SIL Open Font License. Weather and place
names come from [Open-Meteo](https://open-meteo.com).
