# CINEMAN / iPMAN TV — Initial Project Evidence Snapshot

Inspection date: 2026-12-29
Repository: https://github.com/remRADAR/cineman
Branch inspected: main
Commit inspected: baa76e10c6a9f65b0793ce107eb2536b60a700b5
Purpose: Initial evidence snapshot for the project-core-intelligence skill. Revalidate before implementation.

## Repository identity

- GitHub repository: remRADAR/cineman
- Default branch: main
- Description: “The real iPMan Network”
- Root README product name: iPMAN TV
- Root Gradle project name: Nuvio
- Android namespace: com.nuvio.android
- Android application ID: com.ipman.tv
- Android distribution flavours: full and playstore
- Repository is Kotlin-led, with a separate web workspace.

These names differ. Treat them as historical or platform-specific identifiers until source and history establish intended canonical naming. Do not mass-rename.

## Observed stack and modules

- Kotlin and Gradle Kotlin DSL.
- Compose Multiplatform project structure.
- Android application and Android TV integration.
- Shared module: :composeApp.
- Provider service module: :provider-service.
- Conditional modules: :androidApp, :desktopSentry, :baselineprofile.
- Non-Windows conditional vendored project: :composeMediaPlayer.
- Root version catalog: gradle/libs.versions.toml.
- Web workspace: Vite + React 18 + TypeScript + Vitest + Playwright.
- Web dependencies include hls.js.
- Git submodules observed: MPVKit and vendor/quickjs-kt.
- Web files include CinemaOS, CinemaPlayback, Player, PlaylistImport, catalogue, M3U parsing, playback recovery, provider adapters, regional routing and stream routing.
- Web public assets include iPMAN branding, icons, fonts, channel snapshot and local HLS E2E fixtures.

## Observed workflows

The following workflow files existed at the inspected commit:
- .github/workflows/android-validation.yml
- .github/workflows/android-tv-restream-validation.yml
- .github/workflows/cinemaos-desktop-release.yml
- .github/workflows/livetv-native-validation.yml
- .github/workflows/native-provider-service.yml
- .github/workflows/web-build.yml

Read each current file and inspect its latest run before relying on its status.

## Product intent from README

The README describes a unified entertainment application combining on-demand movies/series with Live TV, shared navigation and playback infrastructure, M3U/M3U8 playlist support, channel discovery, favourites, recently watched channels, profile-aware organization, Android TV/mobile/desktop experiences and D-pad-oriented navigation.

README statements are product intent, not proof that each capability is complete or operational.

## Recent history observed

Recent commits included a merge for Live TV playback recovery, provider adapters and regional routing (PR #14); a branding correction restoring horizontal side bars and removing unwanted diagonal arc lines; a web HLS playback correction preferring hls.js where Media Source Extensions are available, with native HLS fallback; and earlier iPMAN TV production-readiness and native-provider integration merges.

Inspect full commit diffs, PRs and current tests before concluding these systems are complete.

## Historical CI report

docs/IPMAN_CI_REPAIR_EXECUTION_REPORT.md records an earlier run where web checks, Android build/unit tests and focused Live TV tests passed on a historical commit. It also records unresolved desktop tests, slow hosted emulator startup and the absence of Shield/Freebuff integration in that environment.

This report is historical. It is not current CI evidence.

## Architecture preservation contract

docs/routecore/CINEMA-INTEGRATION.md describes preservation requirements for the Cinema implementation, including catalogue/provider handling, ExoPlayer/libmpv lifecycle, audio/subtitle selection, history, playback-position persistence, UI/navigation, remote-control behaviour and design tokens. Verify the current implementation and the canonical ROUTECORE architecture referenced by that document.

## Immediate investigation gaps

1. Confirm actual project origin/upstream lineage using Git history, submodule metadata, licences and package history.
2. Map all source sets and major feature packages in :composeApp.
3. Map :provider-service API, runtime and deployment.
4. Map Android manifests, TV feature declarations, deep links, permissions and instrumentation tests.
5. Verify native player engine availability and submodule checkout/build integrity.
6. Inspect each workflow and current CI run; distinguish compilation from emulator/runtime tests.
7. Build the actual route graph and trace Cinema/Live TV playback handoff.
8. Inventory canonical branding and other protected assets.
9. Verify current deployment URLs, environment configuration and release/rollback process.
10. Reproduce and classify known failures before changing code.

## Primary sources

- https://github.com/remRADAR/cineman
- https://github.com/remRADAR/cineman/blob/main/README.md
- https://github.com/remRADAR/cineman/blob/main/settings.gradle.kts
- https://github.com/remRADAR/cineman/blob/main/androidApp/build.gradle.kts
- https://github.com/remRADAR/cineman/blob/main/web/package.json
- https://github.com/remRADAR/cineman/blob/main/docs/IPMAN_CI_REPAIR_EXECUTION_REPORT.md
- https://github.com/remRADAR/cineman/blob/main/docs/routecore/CINEMA-INTEGRATION.md
