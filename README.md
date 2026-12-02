<div align="center">
  <img src="./assets/profile-banner.svg?v=7" alt="Sobuj Miah — Independent Software & AI Systems Engineer" width="100%" />
</div>

# Sobuj Miah

**Independent Software & AI Systems Engineer**  
On-Device AI · Android · ARM64 Linux · Native Tooling · Software Systems

I am a self-taught software and technology builder based in Dhaka, Bangladesh. I design and build practical software systems across on-device AI, Android, ARM64 Linux, native development tools, and automation. My primary engineering environment is an Android phone running Termux and PRoot Debian, supported by GitHub Actions for repeatable remote builds. I also work on web and custom software, device support, and digital workflows for practical business needs.

My work is evidence-led: I distinguish what is implemented, tested on real hardware, experimental, and still planned.

<div align="center">
  <img src="./assets/profile-capabilities.svg?v=3" alt="Capabilities across software engineering, web and digital services, device support, and digital operations" width="100%" />
</div>

## Core Engineering

- **On-device AI** — local LLM inference, model/runtime evaluation, Bangla-first AI workflows, and consent-aware Android automation.
- **Android & ARM64 Linux** — native Android toolchains, no-root Linux environments, device-level debugging, and graphics/GPU qualification.
- **Software systems** — Android applications, document and creative tools, business software, and automation.
- **Build & release engineering** — source-based builds, Git/GitHub workflows, CI, reproducible artifacts, checksums, testing, and technical documentation.

## Practical Technology Services

Alongside independent engineering, I provide practical technology and digital support:

- [Website development](https://soobujmiah.github.io/services/web-development/)
- [Custom software development](https://soobujmiah.github.io/services/software-development/)
- [Computer support](https://soobujmiah.github.io/services/computer-support/) · [Android support](https://soobujmiah.github.io/services/android-support/)
- [Business technology](https://soobujmiah.github.io/services/business-technology/) · [Graphics design](https://soobujmiah.github.io/services/graphics-design/)
- [Office administration](https://soobujmiah.github.io/services/office-administration/) · [Data entry and data work](https://soobujmiah.github.io/services/data-entry/)

See the complete [Services catalogue](https://soobujmiah.github.io/services/).

## Featured Projects

<!-- PROFILE_PROJECTS:BEGIN -->
| Project | What it is | Engineering evidence |
|---|---|---|
| [Ternux](https://github.com/soobujmiah/ternux) <br> ![Ternux CI](https://github.com/soobujmiah/ternux/actions/workflows/ci.yml/badge.svg) | No-root Debian/Xfce Linux desktop on an Android phone | Zink/Turnip Vulkan and VirGL GPU routes; modular Bash installer with doctor/repair/benchmark tooling; glmark2 score 140 (OpenGL 4.6 via Zink) measured on device, with device evidence that separates measured results from untested claims |
| [ADT](https://github.com/soobujmiah/adt) <br> ![ADT CI](https://github.com/soobujmiah/adt/actions/workflows/build.yml/badge.svg) | Native ARM64 Android development toolchain | Builds Android SDK build-tools/platform-tools from AOSP source for Linux ARM64/glibc (not only Android/Bionic); ships SHA-256-verified offline release artifacts; validates the full pipeline on real hardware — native source → APK → sign → install → JNI load → run · [v37.0.0](https://github.com/soobujmiah/adt/releases) |
| [LAI](https://github.com/soobujmiah/lai) <br> ![LAI CI](https://github.com/soobujmiah/lai/actions/workflows/android_build.yml/badge.svg) | Bangla-first local AI + consent-driven Android automation runtime | Real arm64 llama.cpp CPU inference (GGUF, streaming, KV-prefix reuse) with device-measured throughput and TTFT; Shizuku/Accessibility consent boundaries with a hash-chained audit trail; symbolized root-cause diagnosis of an Adreno Vulkan driver crash (`vkCmdBindPipeline` SIGSEGV) that shaped a fail-closed CPU-default architecture · [v0.9.7](https://github.com/soobujmiah/lai/releases) |
| [GGEN](https://github.com/soobujmiah/ggen) <br> ![GGEN core CI](https://github.com/soobujmiah/ggen/actions/workflows/core.yml/badge.svg) | Android-first creative & document studio (Flutter/Dart) | Pure-Dart core with 143 unit tests and a Flutter shell with 353 widget/controller tests; deterministic text-layout engine with a proven conservation invariant; transactional file persistence with SHA-256 receipts |
| [Songjog](https://github.com/soobujmiah/songjog) <br> ![Songjog CI](https://github.com/soobujmiah/songjog/actions/workflows/flutter-ci.yml/badge.svg) | Bangla-first business & institution operations app | Owner Edition: fast daily entry, local SQLite records, auditable corrections instead of destructive deletes; 94 tests green on CI; export/diagnostics validated on the physical reference device |
<!-- PROFILE_PROJECTS:END -->

## Research & Verification

I keep capability claims tied to evidence and clearly label their maturity:

- **Hardware-validated** — ARM64 `llama.cpp` CPU inference with measured throughput/TTFT; AOSP toolchain builds for ARM64 glibc with verified artifacts; Android Vulkan desktop rendering through Zink/Turnip with a measured glmark2 result; Bangla text shaping and layout invariants under test.
- **Diagnosed and gated** — an Adreno Vulkan crash in LAI's GPU inference path was root-caused with symbols. The unstable path remains fail-closed rather than being presented as production-ready.
- **Experimental / under qualification** — GPU LLM inference on Adreno Vulkan and Qualcomm Hexagon/QNN NPU paths. These remain qualification work, not shipped capabilities.

## Engineering Principles

- **Evidence before claims** — distinguish implemented, measured, experimental, and planned work.
- **Fail closed** — keep unsupported or unstable hardware paths gated.
- **Phone-first engineering** — design the development loop around an Android device, with remote infrastructure for heavier builds.
- **Reproducibility** — keep source, build inputs, checksums, tests, and release artifacts traceable.
- **Consent and auditability** — make privileged Android automation explicit, bounded, and logged.
- **Offline resilience** — keep important workflows and artifacts useful without a permanent network dependency.

## Project Ecosystem

<div align="center">
  <img src="./assets/project-ecosystem.svg?v=7" alt="Engineering ecosystem showing the Ternux workspace, development workbench, and distinct project workflows" width="100%" />
</div>

**Ternux** is my primary Termux/PRoot development workspace. The workbench combines **ADT and ADB**, **Git and GitHub CLI**, language-specific toolchains, **GitHub Actions**, diagnostics, and AI-assisted implementation, review, and research. **LAI**, **GGEN**, and **Songjog** remain distinct projects, each using tools and workflows suited to its purpose.

## Tools & Technologies

<div align="center">

[![Kotlin](https://img.shields.io/badge/Kotlin-07150D?style=for-the-badge&logo=kotlin&logoColor=4ade80)](https://kotlinlang.org/) [![Dart](https://img.shields.io/badge/Dart-07150D?style=for-the-badge&logo=dart&logoColor=4ade80)](https://dart.dev/) [![Flutter](https://img.shields.io/badge/Flutter-07150D?style=for-the-badge&logo=flutter&logoColor=4ade80)](https://flutter.dev/)<br>
[![C%2B%2B](https://img.shields.io/badge/C%2B%2B-07150D?style=for-the-badge&logo=cplusplus&logoColor=4ade80)](https://isocpp.org/) [![Bash](https://img.shields.io/badge/Bash-07150D?style=for-the-badge&logo=gnubash&logoColor=4ade80)](https://www.gnu.org/software/bash/) [![Python](https://img.shields.io/badge/Python-07150D?style=for-the-badge&logo=python&logoColor=4ade80)](https://www.python.org/)<br>
[![CMake](https://img.shields.io/badge/CMake-07150D?style=for-the-badge&logo=cmake&logoColor=4ade80)](https://cmake.org/) [![Ninja](https://img.shields.io/badge/Ninja-07150D?style=for-the-badge&logo=ninja&logoColor=4ade80)](https://ninja-build.org/) [![Clang](https://img.shields.io/badge/Clang-07150D?style=for-the-badge&logo=llvm&logoColor=4ade80)](https://clang.llvm.org/)<br>
[![SQLite](https://img.shields.io/badge/SQLite-07150D?style=for-the-badge&logo=sqlite&logoColor=4ade80)](https://sqlite.org/) [![GGUF](https://img.shields.io/badge/GGUF-07150D?style=for-the-badge&logo=huggingface&logoColor=4ade80)](https://github.com/ggerganov/llama.cpp) [![llama.cpp](https://img.shields.io/badge/llama.cpp-07150D?style=for-the-badge&logo=cplusplus&logoColor=4ade80)](https://github.com/ggerganov/llama.cpp)<br>
[![Vulkan](https://img.shields.io/badge/Vulkan-07150D?style=for-the-badge&logo=vulkan&logoColor=4ade80)](https://www.vulkan.org/) [![Turnip%20%2F%20Zink](https://img.shields.io/badge/Turnip%20%2F%20Zink-07150D?style=for-the-badge&logo=vulkan&logoColor=4ade80)](https://docs.mesa3d.org/drivers/freedreno.html) [![VirGL](https://img.shields.io/badge/VirGL-07150D?style=for-the-badge&logo=opengl&logoColor=4ade80)](https://virgil3d.github.io/)<br>
[![Linux](https://img.shields.io/badge/Linux-07150D?style=for-the-badge&logo=linux&logoColor=4ade80)](https://www.linux.org/) [![Debian](https://img.shields.io/badge/Debian-07150D?style=for-the-badge&logo=debian&logoColor=4ade80)](https://www.debian.org/) [![Android](https://img.shields.io/badge/Android-07150D?style=for-the-badge&logo=android&logoColor=4ade80)](https://developer.android.com/)<br>
[![AOSP](https://img.shields.io/badge/AOSP-07150D?style=for-the-badge&logo=android&logoColor=4ade80)](https://source.android.com/) [![GitHub%20Actions](https://img.shields.io/badge/GitHub%20Actions-07150D?style=for-the-badge&logo=githubactions&logoColor=4ade80)](https://github.com/features/actions) [![Git](https://img.shields.io/badge/Git-07150D?style=for-the-badge&logo=git&logoColor=4ade80)](https://git-scm.com/)<br>
[![Termux](https://img.shields.io/badge/Termux-07150D?style=for-the-badge&logo=gnubash&logoColor=4ade80)](https://termux.dev/) [![PRoot%20Debian](https://img.shields.io/badge/PRoot%20Debian-07150D?style=for-the-badge&logo=debian&logoColor=4ade80)](https://github.com/termux/proot-distro) [![Shizuku%20%2F%20Accessibility](https://img.shields.io/badge/Shizuku%20%2F%20Accessibility-07150D?style=for-the-badge&logo=android&logoColor=4ade80)](https://shizuku.rikka.app/)

</div>

## How I Work

My main development environment is **Termux + PRoot Debian on Android**. I use Git and GitHub CLI for source control, project-specific toolchains for implementation, AI-assisted workflows for research and review, and GitHub Actions for repeatable builds. Device-focused changes are installed and exercised on physical hardware, then investigated, corrected, rebuilt, and retested.

## Current Focus

Qualifying GPU and NPU acceleration paths (Adreno Vulkan and Hexagon/QNN) against real hardware, improving reproducible build and release workflows, and continuing development of [Songjog](https://github.com/soobujmiah/songjog).

## Find Me Online

<div align="center">

**Engineering & professional profiles**  
<a href="https://github.com/soobujmiah"><img src="https://img.shields.io/badge/GitHub-07150D?style=for-the-badge&labelColor=07150D&color=07150D&logo=github&logoColor=4ade80" alt="GitHub"></a>&nbsp;<a href="https://soobujmiah.github.io"><img src="https://img.shields.io/badge/Portfolio-07150D?style=for-the-badge&labelColor=07150D&color=07150D&logo=googlechrome&logoColor=4ade80" alt="Portfolio"></a>&nbsp;<a href="https://linkedin.com/in/soobujmiah"><img src="https://img.shields.io/badge/LinkedIn-07150D?style=for-the-badge&labelColor=07150D&color=07150D&logo=linkedin&logoColor=4ade80" alt="LinkedIn"></a>&nbsp;<a href="https://peerlist.io/soobujmiah"><img src="https://img.shields.io/badge/Peerlist-07150D?style=for-the-badge&labelColor=07150D&color=07150D&logo=peerlist&logoColor=4ade80" alt="Peerlist"></a>

**Developer communities & publishing**  
<a href="https://dev.to/soobujmiah"><img src="https://img.shields.io/badge/DEV.to-07150D?style=for-the-badge&labelColor=07150D&color=07150D&logo=devdotto&logoColor=4ade80" alt="DEV.to"></a>&nbsp;<a href="https://hashnode.com/@soobujmiah"><img src="https://img.shields.io/badge/Hashnode-07150D?style=for-the-badge&labelColor=07150D&color=07150D&logo=hashnode&logoColor=4ade80" alt="Hashnode"></a>&nbsp;<a href="https://medium.com/@soobujmiah"><img src="https://img.shields.io/badge/Medium-07150D?style=for-the-badge&labelColor=07150D&color=07150D&logo=medium&logoColor=4ade80" alt="Medium"></a>&nbsp;<a href="https://huggingface.co/soobujmiah"><img src="https://img.shields.io/badge/Hugging%20Face-07150D?style=for-the-badge&labelColor=07150D&color=07150D&logo=huggingface&logoColor=4ade80" alt="Hugging Face"></a>&nbsp;<a href="https://producthunt.com/@soobujmiah"><img src="https://img.shields.io/badge/Product%20Hunt-07150D?style=for-the-badge&labelColor=07150D&color=07150D&logo=producthunt&logoColor=4ade80" alt="Product Hunt"></a>

**Social & contact channels**  
<a href="https://facebook.com/soobujmiah"><img src="https://img.shields.io/badge/Facebook-07150D?style=for-the-badge&labelColor=07150D&color=07150D&logo=facebook&logoColor=4ade80" alt="Facebook"></a>&nbsp;<a href="https://youtube.com/@soobujmiah"><img src="https://img.shields.io/badge/YouTube-07150D?style=for-the-badge&labelColor=07150D&color=07150D&logo=youtube&logoColor=4ade80" alt="YouTube"></a>&nbsp;<a href="https://t.me/soobujmiah"><img src="https://img.shields.io/badge/Telegram-07150D?style=for-the-badge&labelColor=07150D&color=07150D&logo=telegram&logoColor=4ade80" alt="Telegram"></a>&nbsp;<a href="https://wa.me/soobujmiah"><img src="https://img.shields.io/badge/WhatsApp-07150D?style=for-the-badge&labelColor=07150D&color=07150D&logo=whatsapp&logoColor=4ade80" alt="WhatsApp"></a><br>
<a href="https://x.com/soobujmiah"><img src="https://img.shields.io/badge/X-07150D?style=for-the-badge&labelColor=07150D&color=07150D&logo=x&logoColor=4ade80" alt="X"></a>&nbsp;<a href="https://instagram.com/soobujmiah"><img src="https://img.shields.io/badge/Instagram-07150D?style=for-the-badge&labelColor=07150D&color=07150D&logo=instagram&logoColor=4ade80" alt="Instagram"></a>&nbsp;<a href="https://threads.net/@soobujmiah"><img src="https://img.shields.io/badge/Threads-07150D?style=for-the-badge&labelColor=07150D&color=07150D&logo=threads&logoColor=4ade80" alt="Threads"></a>&nbsp;<a href="https://about.me/soobujmiah"><img src="https://img.shields.io/badge/About.me-07150D?style=for-the-badge&labelColor=07150D&color=07150D&logo=aboutdotme&logoColor=4ade80" alt="About.me"></a>

</div>

---

For a deeper bilingual overview (বাংলা / English), including evidence-graded project claims and verification notes, visit **[soobujmiah.github.io](https://soobujmiah.github.io)**.
