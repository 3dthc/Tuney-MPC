# Tuney

[![Support me on Ko-fi](https://img.shields.io/badge/Support%20me%20on-Ko--fi-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/3dthc)

Real-time vocal pitch correction for Akai MPC OS standalone devices, as a native VST2 audio effect built with
[mpc-vst-plugins](https://github.com/sd88me/mpc-vst-plugins).

![Tuney](docs/tuney.png)

## What it does
- **Corrects pitch as you sing:**
  - Key and Scale (Chromatic, Major, Minor, Harmonic Minor, Major and Minor Pentatonic).
  - A **User** scale: tap the piano keys to choose exactly which notes it may land on.
- **Shows what you sing:**
  - The pitch dial gives the note and how many cents off it is.
  - Input and output level meters beside the dial, and a GRAPH page with the sung and tuned pitch over the last 8 seconds.
  - The sung key lights on the one-octave piano, and its exact key and octave show on the four-octave range strip.
- **Shapes how it sounds:**
  - **Retune** (how hard notes are held), **Transition** (instant steps to slow slides between notes) and **Amount**.
  - **Vibrato** (keep or flatten it) and **Humanize** (long notes relax, short ones still snap).
- **Voice** range (Soprano, Alto, Tenor, Baritone) sets what it listens for and the latency (about 12 to 25 ms).
- **Reference pitch:** Freq (A4 in Hz) and Cents, for tracks not tuned to 440.
- Presets from hard tune to subtle in MPC's own preset menu, four colour themes, Q-Link pages and bypass. Pitch detection
  and correction keep the voice's formants and are light on CPU.

## Install
Download `Tuney-<version>-mpc-armv7.zip` from [Releases](../../releases). The zip's `INSTALL.md` has the requirements and steps.
The scripted install runs `install.sh` as root on the device, so it is for modded units. Gen1 devices (MPC Live/One/X/Key
61/Force); tested on an MPC Live II.

## On a computer (MPC Desktop, Logic Pro, DAWs)

Each release also has Tuney for a computer, with the same sound and touchscreen skin. A project saved on the MPC opens in MPC Desktop (controller mode) with the plugin in place.

### Installing on macOS (Audio Unit and VST3)
**Which zip?**
- **Logic Pro / GarageBand:** `<Name>-<version>-macos-au.zip` (the **Audio Unit**)
- **MPC Desktop / other VST3 hosts:** `<Name>-<version>-macos-vst3.zip` (the **VST3**)

Both work on **Apple Silicon and Intel** Macs. Download one or both.

**1. Leave the zip(s) in your Downloads folder.** Unzipped or not, both are fine.

**2. Open Terminal** (Applications › Utilities › Terminal), **paste this and press Return.** It installs the plugins and clears macOS's *"can't be verified"* block. No password needed.
```
curl -fsSL https://raw.githubusercontent.com/3dthc/mpc-vst-plugins/desktop-vst3-openmpc/tools/install_mac_vst3.sh | bash
```

**3. Check the Audio Unit:** paste this and press Return. **Every plugin should say `PASS`.**
```
curl -fsSL https://raw.githubusercontent.com/3dthc/mpc-vst-plugins/desktop-vst3-openmpc/tools/install_mac_vst3.sh | bash -s -- --check
```

**4. Restart Logic Pro** (it looks for new Audio Units when it starts), **or rescan plugins in MPC Desktop.**

### Installing on Windows
**64-bit.** `-windows-vst3.zip` is a single `.vst3` file; copy it into `C:\Program Files\Common Files\VST3`. Then rescan plugins in MPC Desktop or your DAW.

## Build
Needs a checkout of [mpc-vst-plugins](https://github.com/sd88me/mpc-vst-plugins) next to this one, and Docker.
```bash
MV=../mpc-vst-plugins
$MV/tools/test_port.sh vst/vst.json && $MV/tools/build_port.sh vst/vst.json
```
Engine tests and the on-device checklist are in [TESTING.md](TESTING.md). Release zips are built by GitHub Actions
(**Actions → Release → Run workflow**), which makes a draft release. The skin artwork is pre-drawn (`tools/make_skin_art.py` redraws it).

## License
MIT, see [LICENSE](LICENSE). The pitch detection (YIN) and correction (TD-PSOLA) are original code. The fonts used to draw
the skin come from mpc-vst-plugins (Titillium Web, SIL Open Font License).
