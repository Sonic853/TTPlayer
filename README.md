# Thousand Tunes Player

[中文](README_chs.md) | [English](README.md)

<img width="713" height="569" alt="image" src="https://github.com/user-attachments/assets/a14ee585-7f05-4000-bac7-3a3bf81d7d79" />

This is a clean, buildable rewrite around the recovered behaviour and file/ABI
boundaries. It intentionally does not compile Ghidra pseudo-C directly.
The current address-by-address status for AddIn, native outputs, PCM, fades,
media library, tags, CD/VCD, URL, associations, settings and startup is in
[`MAJOR_FEATURE_RECOVERY.md`](docs/MAJOR_FEATURE_RECOVERY.md).
Build instructions and recovery documentation are collected in [docs/](docs/).

For a new standalone audio decoder plugin, start with the
[audio plugin development guide](docs/AUDIO_PLUGIN_DEVELOPMENT_GUIDE.md).
The [format probe implementation report](docs/AUDIO_FORMAT_PROBE_IMPLEMENTATION_20261020.md)
describes optional detection interfaces, extension correction and compatibility tests.

The player no longer requires sidecar helper EXEs. File metadata/cover/tag jobs,
DSP discovery/configuration and output-device discovery/details are embedded
private modes of the player EXE, with process isolation retained. The original
EXE-local DLLs, AddIns and skins are still required. Build `ttplayer_rebuild` to
build the player only; a full developer build also produces test/probe tools
which do not need to be distributed. See [EMBEDDED_WORKERS.md](docs/EMBEDDED_WORKERS.md)
and [PORTABLE_FILE_PROPERTIES.md](docs/PORTABLE_FILE_PROPERTIES.md).

Current milestone (0.1):

- [System Media Transport Controls](docs/SMTC.md) on Windows 10/11:
  track metadata, embedded artwork, playback status and timeline, with play, pause,
  stop, previous, next and seek commands routed to the existing player;

- native Unicode `wWinMain` reconstructed at the original `004C0E8F` boundary:
  EXE-local `ttpcomm.dll` loading without version pinning, single-instance event/mapping and
  `WM_COPYDATA` forwarding, TLS/OLE/resource/sound/CoolSB lifecycle, followed
  by a separate application-session message loop;
- exact `<DEFAULT_SKIN>` ZIP read at runtime from the loaded `ttpres.dll` with
  the recovered `FindResourceW`/`LoadResource`/`LockResource` path, plus the
  original file-backed branch for external `.skn` packages, tolerant GBK/UTF-8
  `Skin.xml` parsing, bitmap state strips, color-key window regions and
  XML-positioned controls;
- 6.1.2 mixed BMP/PNG skins: GDI+ per-pixel alpha, four-state buttons,
  hover transitions, playback thumb pulses and PNG playlist toolbars;
  see [SKIN_PNG_RECOVERY.md](docs/SKIN_PNG_RECOVERY.md) for evidence and limits;
- file picker/drag-and-drop, playlist selection, previous/play-pause/next/stop,
  volume/balance control, playback status, and command-line audio/playlist opening;
- Windows-native taskbar thumbnail previous/play-pause/next controls with live
  playback state, without restoring the minimized player; this requested modern
  extension is documented in [TASKBAR_PLAYBACK.md](docs/TASKBAR_PLAYBACK.md);
- main-window `WM_CONTEXTMENU` behaviour rebuilt from `CPlayerWnd`: original
  `ttpres.dll` menu hierarchy/text, dynamic current-playlist and installed-skin
  submenus, transparency levels, playback-mode checks and command dispatch;
- original-program-verified default, Let's Vista and TT2012 main-window
  rendering: exact dimensions/styles, four-state bitmap slicing, package icon,
  stopped-state LED/text and live right-click skin replacement;
- original-style bounded output pipeline with selected waveOut, DirectSound,
  native KS and ASIO backends; the recovered x86 reader/decoder/buffer adapter
  is validated with APE, TAK, VQF and the supplied FLAC. AddIn, Media
  Foundation URL/WAV/MPEG, native AIFF/AIFC/AU, exact CUE and raw CD-DA feed
  one ReplayGain/EQ/Surround/Winamp-DSP/SSRC/output-bit/dither chain with the
  recovered play/pause/seek/stop/end fade state machine;
- UTF-8 M3U8 playlist load/save and sequential/repeat/shuffle navigation;
- recovered playlist catalogue HWND/custom-draw contract: hidden
  `TreeCtrl(0x2800)`, visible `ListCtrl(0x2801/0x2802)`, active-list versus
  focused-selection state, selected image/gradient/focus frame and original
  enter/leave behaviour for toolbar and close controls;
- recovered normal/mini `TTPlayer_LyricWnd`: package `lyric_window`/`Lyric.xml`
  layout, independent mode geometry/visibility/top-most, mini solid-frame and
  horizontal-resize contract, fixed and nine-slice normal popup, original child HWND/command set,
  resource-backed menu/tooltips, UTF-8/UTF-16/ANSI local LRC loading,
  association/reload/copy, TOM-backed RichEdit editor with protected live tag
  coloring, resource toolbar and focus-scoped Ctrl+X/C/V/Z/Y accelerators,
  timed multi-row paint, smooth motion, captured row dragging, arrow seek and
  500 ms lyric-timeline wheel adjustment; runtime parity evidence is in
  [LYRIC_WINDOW_RECOVERY.md](docs/LYRIC_WINDOW_RECOVERY.md);
- recovered full-screen state machine: the existing `VisualCtrl` and
  `LyricCtrl` are detached/reparented with their original style transitions;
  opaque lyrics, desktop-transparent lyrics, split and overlay combined
  layouts use the independent `*FS` settings and native resource 143/145/390
  context menus. See [FULLSCREEN_RECOVERY.md](docs/FULLSCREEN_RECOVERY.md) and the reproducible
  `tools/windows_sandbox/` comparison harness;
- recovered x86 `ttpGetSoundAddIn` adapter: the four real reader, decoder,
  encoder and lyric-search-provider categories, retained module/factory/session
  lifetimes, `IStream`, complete extensible formats, six-slot PCM buffers,
  read/EOF/seek/reset and executable encoder Configure/Open/Start/Write/Finalize;
  the file picker and converter expose a format only after its creator succeeds;
- optional independent `ttp_mkv` Reader for MKV/MKA audio, including lossless PCM,
  AAC/MPEG/AC3, Opus/Vorbis, FLAC/ALAC, E-AC3 and DTS-HD/Express. The backend stays
  in the plugin, not the EXE; see [implementation and limits](docs/MATROSKA_AUDIO_20261112.md).
- recovered reader metadata and thumbnail read/write slots, isolated file-info
  transactions, built-in MP3 ID3v1/ID3v2/APEv2 preservation, ReplayGain,
  one-based CUE sub-tracks, CDA conversion/grabbing source, URL dialog/source,
  and EXE-local monitored `Music.library`; detailed evidence is in
  [AUDIO_RECOVERY.md](docs/AUDIO_RECOVERY.md) and [MAJOR_FEATURE_RECOVERY.md](docs/MAJOR_FEATURE_RECOVERY.md);
- recovered `CSkinParser_ParseEqualizerWindow` layout and the independent
  `WS_POPUP/WS_EX_TOOLWINDOW` equalizer: enable/profile/reset/close buttons,
  balance, surround, preamp, ten EQ bands, presets, profile files, capture
  drag/track-click/hover/Esc/arrow input, native-size clipped slider fills,
  owner-drawn profile menu, window snapping, skin switching and runtime ordinal
  103/104 DSP refresh; real `SkinButton`/`SkinSlider` child HWNDs restore the
  original per-control capture path. Live slider tracking temporarily writes
  the resource-backed balance/surround/EQ value into the main skin `status`
  field and restores playback status on release. Resource-backed hover text now
  follows the original split registration: main/equalizer callback tools, the playlist's
  native eight-tool companion, and its shared explicit-string hover tools,
  with the recovered pre-translate `MSG` relay and no duplicate tooltip
  subclass/periodic-update path;
  evidence is in [EQUALIZER_RECOVERY.md](docs/EQUALIZER_RECOVERY.md);
- `TTPlayerRebuild.xml` settings with one-time legacy `TTPlayer.xml` import; runtime consumers for player, playback,
  device, conversion, media-library, history, hotkey, visual, lyric and desktop-
  lyric settings; `/reg` and `/unreg` use safe per-user association transactions;
- `.skn` ZIP central-directory inspection and compatibility validation.
- recovered resource-only `ttpres.dll` targets for both the application root
  and `AddIn`, preserving every original resource payload and language ID.

## Build

Manual GitHub Actions builds are available through **Actions → Manual Windows
Build → Run workflow** after the workflow reaches the default branch. The
workflow produces an x86 player EXE without bundling original DLLs or private
configuration. See [BUILDING.md](docs/BUILDING.md) for inputs, artifacts and clean
checkout builds.

One universal x86 Release build supports Windows XP SP3 / Windows 7 / Windows 10 / Windows 11.
The existing `TTPlayerRebuild-<version>.zip` / `TTPlayerRebuild.exe` remain available.
An additional `TTPlayer-<version>.zip` contains `TTPlayer.exe`; choose either package.
Both keep `TTPUpdater.exe`, `TTPlayerRebuild.xml` and `TTPlayerRebuild.rll`.
The updater retains the initiating executable name. All builds use VC-LTL 5.3.1 and YY-Thunks 1.2.2;
features are selected at runtime. The player EXE does not require the modern VC++ redistributable;
original add-ins can still require their own VC++ 2012 x86 runtime.
See [unified build changes and system feature matrix](docs/UNIFIED_WINDOWS_BUILD.md).

For a player with all codec add-ins preinstalled, extract `TTPlayerWithCodec-<version>.zip`
or `TTPlayerRebuildWithCodec-<version>.zip`, according to the EXE name you prefer.
Release runs also provide `CodecAddIn-Rebuild-<version>.zip` (standalone codec add-ins)
and `ExtraAddIn-<version>.zip` (Winamp skins, MAKI, and translations), downloaded
from each component's latest stable GitHub release. Both GitHub and Gitee receive
the same bundles. Close the player, merge `AddIn`, and place `i18n` beside the EXE.
See [release add-in bundles](docs/ADDIN_RELEASE_BUNDLES.md) for contents and verification.

Build the complete local recovery workspace from a Visual Studio developer shell:

```powershell
cmake -S rebuild -B rebuild/build -A Win32
cmake --build rebuild/build --config Release
# Local tests require a separate -DBUILD_TESTING=ON configuration.
```

Runtime files are resolved beside the executable, independently of the working
directory. Run the reconstructed player UI:

```powershell
.\rebuild\build\Release\TTPlayerRebuild.exe
```

A supported audio or playlist path may also be passed directly. The program first renders the
original 327x141 default player skin; the native dark window is retained only
as a safe fallback when a skin package cannot be loaded.

The main configuration is `TTPlayerRebuild.xml` beside the EXE. If it is absent,
the old EXE-local `TTPlayer.xml` is imported once without modifying that file.
Skin menus and options scan both `Skin/` and `Skin/new/`; PNG packages may be
placed in the latter. Per-package profiles remain next to their `.skn` files
(`Skin/new/Example.skn.xml`), and the saved selector retains `new\Example.skn`.

Recovered resource DLLs are written to:

```text
rebuild/build/resources/root/ttpres.dll
rebuild/build/resources/AddIn/ttpres.dll
```

The Win32 target is deliberate: all legacy add-ins and `ttpcomm.dll` are x86.

## UI source layout

`PlayerWindow` remains one coordinator class so its HWND ownership, message
ordering and reconstructed private state stay ABI-neutral, while each native
window now has a conventional implementation unit:

- `src/ui/player_window.cpp`: main player, skin switching, shared menu support,
  persistence and playback coordination;
- `src/ui/player_window_lyrics.cpp`: `TTPlayer_LyricWnd` and `LyricCtrl`;
- `src/ui/player_window_playlist.cpp`: `TTPlayer_PlayListWnd`, list controls and
  their tooltip/edit handling;
- `src/ui/player_window_equalizer.cpp`: `TTPlayer_EqualizerWnd`, `SkinButton`
  and `SkinSlider`;
- `src/ui/player_window_visual.cpp`: `VisualCtrl`, PCM-driven dream/spectrum/
  scope renderers, reader-owned album covers and the full-screen state machine;
- `src/ui/player_window_visual_options.cpp`: resource dialog 253, visual
  settings/profile commands and their immediate renderer refresh path;
- `src/ui/player_window_internal.h`: private command IDs and shared drawing,
  menu and geometry declarations; it is not part of the public API.

The split is structural only: window class names, control IDs, resource IDs,
message dispatch order and recovered method bodies are unchanged.

## Compatibility policy

- New modules expose typed C++ interfaces.
- Legacy DLLs remain behind the x86 sound-library adapter; private object and
  buffer vtables never escape the plugin/audio boundary.
- `.skn`, M3U8/LRC, and selected `TTPlayer.xml` settings are preserved first.
- Private metadata and processing slots stay behind guarded x86 adapters; a
  format or processor is exposed only after its creator and initialization
  actually succeed.
- Accepted album-art payloads use WIC first and call `OleLoadPicture` only
  when WIC decoding fails; reader selection and legacy MIME admission remain
  unchanged. Cover frames are composed off-screen and transferred atomically;
  the parent skin painter excludes the live `VisualCtrl`, preventing its
  250-ms UI refresh from exposing a background-only frame. Analysis and the
  Windows Sandbox regression are recorded in [COVER_FLICKER_RECOVERY.md](docs/COVER_FLICKER_RECOVERY.md).
- Visualization recovery evidence and the exact command/configuration mapping
  are recorded in [VISUALIZATION_RECOVERY.md](docs/VISUALIZATION_RECOVERY.md).

## Remaining validation/recovery boundaries

1. validate CD-DA, KS and ASIO on compatible physical hardware;
2. extend real-sample validation across TTA/MPC/Real/MOD and unusual
   multichannel/valid-bit layouts;
3. recover the lyric-provider request/result/cancel ABI or replace the retired
   service with an explicitly non-original provider-neutral client;
4. retain explicit boundaries for retired MSN/update/FreeDB/recommendation/
   cache/download services instead of reporting simulated success;
5. the old private WTL command-bar/button/CBT wrapper object layouts and exact
   C++ source cannot be inferred from pseudo-C alone; preserve their observable
   duties through the owned Win32 implementation.
