<div align="center">

<img src="./assets/profile-banner.svg?v=11" alt="Sobuj Miah — Independent Software and AI Systems Engineer" width="100%" />

</div>

<h1 align="center">Sobuj Miah</h1>

<p align="center">
  <strong>Independent Software &amp; AI Systems Engineer</strong><br/>
  On-device AI · Android · ARM64 Linux · Native Tooling · Practical Software
</p>

<p align="center">
  <a href="https://github.com/soobujmiah"><img src="https://img.shields.io/badge/GitHub-soobujmiah-10251a?style=flat-square&logo=github&logoColor=86efac" alt="GitHub profile"/></a>
  <a href="https://linkedin.com/in/soobujmiah"><img src="https://img.shields.io/badge/LinkedIn-Connect-10251a?style=flat-square&logo=linkedin&logoColor=86efac" alt="LinkedIn"/></a>
  <a href="https://huggingface.co/soobujmiah"><img src="https://img.shields.io/badge/Hugging_Face-Research-10251a?style=flat-square&logo=huggingface&logoColor=86efac" alt="Hugging Face"/></a>
</p>

I am a self-taught software and technology engineer based in Dhaka, Bangladesh. I design and develop practical systems across Android, ARM64 Linux, local AI, automation and business software. My work combines hands-on device research with application engineering, native tooling and reliable software delivery.

**Engineering claims should be verifiable.** I separate implemented features from experiments and planned work, and distinguish CI build evidence from validation on physical hardware.

---

## Engineering at a glance

<img src="./assets/profile-capabilities.svg?v=11" alt="Engineering capabilities: on-device AI, Android and ARM64 systems, software delivery, and practical digital services" width="100%"/>

| Domain | Focus |
|---|---|
| **On-device AI** | Local LLM inference, model/runtime evaluation, Bangla-first AI workflows and controlled automation |
| **Android & ARM64 Linux** | Native Android applications, Termux-based Linux environments, device diagnostics, graphics and accelerator qualification |
| **Software engineering** | Kotlin, Dart/Flutter, C/C++, Python and Bash; application architecture, data workflows and system integration |
| **Build & verification** | Git-based development, GitHub Actions, automated tests, reproducible artifacts, diagnostics and technical documentation |

## Selected projects

Five independent products form the core of my current engineering work: a Linux workstation environment on Android, an ARM64 Android development toolchain, a native Android computing platform, a private local-AI runtime, and business operations software.

| Project | What it is | Key capabilities and engineering focus |
|---|---|---|
| **[Ternux](https://github.com/soobujmiah/ternux)** · [![CI](https://github.com/soobujmiah/ternux/actions/workflows/ci.yml/badge.svg)](https://github.com/soobujmiah/ternux/actions/workflows/ci.yml) | **A no-root Linux desktop and development workspace for ARM64 Android.** Ternux keeps Android as the host while providing managed Linux desktop environments through Termux and PRoot. | Debian, Ubuntu, Kali Linux and Alpine profiles; Xfce desktop through Termux:X11; guest audio and Android integration; Zink/Turnip, VirGL and software-rendering routes; optional development and creative workloads; shared command-line, GTK, terminal and loopback browser management interfaces. |
| **[ADT](https://github.com/soobujmiah/adt)** · [![Release](https://img.shields.io/badge/release-v37.0.0-22c55e?style=flat-square)](https://github.com/soobujmiah/adt/releases) | **A native ARM64 Android development toolchain for Linux.** ADT adapts official AOSP tooling for aarch64/glibc hosts, including Termux + PRoot Debian. | Native ARM64 SDK build-tools and platform-tools; ADB/fastboot; APK packaging, alignment and signing; offline-installable versioned artifacts; CLI setup and diagnostics; documented physical-device Flutter/Gradle APK build, install and runtime validation. ADT owns the Android toolchain layer; Ternux owns the Linux desktop/workspace layer. |
| **[Droidnux](https://github.com/soobujmiah/droidnux)** · [![CI](https://github.com/soobujmiah/droidnux/actions/workflows/android-ci.yml/badge.svg)](https://github.com/soobujmiah/droidnux/actions/workflows/android-ci.yml) | **A native, offline-first Android computing and local-AI platform.** It is designed to provide workstation-style capabilities inside the regular Android app sandbox—not as a replacement operating system. | Kotlin and Jetpack Compose interface; native terminal and PTY; app-private workspace and scoped file access; CPU-based local LLM inference; neural embeddings and policy-controlled agent foundations; Vulkan compute experiments, diagnostics and hardware qualification. No root, Termux, PRoot or broad storage permission is required. |
| **[Lai](https://github.com/soobujmiah/lai)** · [![CI](https://github.com/soobujmiah/lai/actions/workflows/android_build.yml/badge.svg)](https://github.com/soobujmiah/lai/actions/workflows/android_build.yml) | **A Bangla-first, privacy-focused local AI assistant and consent-driven Android automation runtime.** Inference and personal data are designed to remain on the device. | Local GGUF model management and ARM64 `llama.cpp` CPU inference; streaming chat and performance metrics; offline model import and verified downloads; Accessibility-based screen interaction; Shizuku-backed privileged operations; typed tool policies, explicit confirmation and a private hash-chained audit trail. GPU/NPU inference is not claimed as a supported backend until qualification is complete. |
| **[Songjog](https://github.com/soobujmiah/songjog)** · [![CI](https://github.com/soobujmiah/songjog/actions/workflows/flutter-ci.yml/badge.svg)](https://github.com/soobujmiah/songjog/actions/workflows/flutter-ci.yml) | **A Bangla-first business and institution operations application**, beginning with the needs of shops and service businesses. | Owner Edition focus: fast daily business entry, local records, financial workflows, auditable corrections, customer-facing documents and private cost/margin handling; adaptive workflows for different business types. The broader multi-role ecosystem remains under phased development. |

## Current engineering status

I report project maturity by evidence, not by roadmap ambition.

- **Ternux — active development:** the v3.5.0-era source snapshot passed its CI build and focused regression, manager, UI, documentation and site checks. The project includes managed Linux guests, desktop and graphics routes, multiple management interfaces, backup and maintenance workflows. Hardware and renderer support remain device-dependent; see the [implementation status](https://github.com/soobujmiah/ternux/blob/main/docs/project/IMPLEMENTATION-STATUS.md) and [benchmarks](https://github.com/soobujmiah/ternux/blob/main/docs/BENCHMARKS.md).
- **ADT — v37.0.0 released; device evidence documented:** native ARM64 build-tools and platform-tools are available as versioned releases. A documented physical-device test completed a Flutter/Gradle APK build, ADB installation, ARM64 ABI selection and runtime check on Android 16 through Termux + PRoot Debian. This evidence is specific to the documented environment, not a universal compatibility claim. See the [toolchain repository](https://github.com/soobujmiah/adt), [release](https://github.com/soobujmiah/adt/releases/tag/v37.0.0) and [real-device validation](https://github.com/soobujmiah/adt/blob/main/docs/REAL_DEVICE_BUILD_VALIDATION.md).
- **Droidnux — native platform milestones:** the 0.4.3-m4 evidence set records hardware-verified native foundations, terminal/PTY, Vulkan compute primitives and CPU local-AI/embedding work on the reference Android device. The 0.5.0-m4 UI and diagnostics milestone was documented as awaiting its CI and device acceptance checks in the repository snapshot. Linux distributions, desktop hosting, broad automation and GPU/NPU inference are not presented as completed features.
- **Lai — v1.1.0 release, device gate remains:** v1.1.0 was tagged after CI verification, including SDK 37 migration, diagnostic GPU probes, additional tests and SBOM generation. That release has no new device evidence yet. CPU inference remains the supported backend; GPU probes are diagnostic and do not establish GPU inference support. Current CPU reply correctness still requires owner device validation.
- **Songjog — foundation in progress:** the Owner Edition and its core business workflows are the initial delivery focus. The master implementation plan places the project in Phase 1 and explicitly treats connected multi-role, education, commerce and backend capabilities as later phases. CI and device/release evidence must be checked against the current phase tracker before describing those capabilities as shipped.

For implementation details, limitations and the latest evidence, use each project's own documentation and release history. Roadmap items are not counted as delivered functionality.

## How I build

My engineering workflow is Android-centered and source-controlled. I use native Termux tooling, project-specific build systems, Git/GitHub and GitHub Actions. CI is used for repeatable builds, automated checks and artifact generation; physical-device acceptance is treated as a separate verification step where hardware behavior matters.

**Typical engineering cycle:** Specify → Audit → Design → Implement → Build → Test → Measure → Diagnose → Document.

For device-facing releases, build artifacts and diagnostics are kept traceable so that implementation decisions can be based on observed behavior rather than assumptions.

## Engineering principles

- **Evidence before claims** — identify what is implemented, CI-verified, device-validated, experimental or planned.
- **Privacy by design** — prefer local processing, scoped permissions and explicit data boundaries.
- **Least privilege** — avoid unnecessary root access, broad storage permissions and unrestricted command execution.
- **Fail closed** — keep unstable or unsupported hardware paths disabled rather than silently falling back or overstating support.
- **Device-aware engineering** — qualify hardware-dependent behavior on the actual target device.
- **Reproducibility** — keep source, build inputs, tests, checksums and artifacts traceable.
- **Consent and auditability** — require clear user approval for consequential automation and retain bounded audit evidence.
- **Offline resilience** — preserve useful workflows when network access is unavailable.

## Technology stack

<p align="center">
  <strong>Languages &amp; frameworks</strong><br/>
  <img src="https://img.shields.io/badge/Kotlin-10251a?style=for-the-badge&logo=kotlin&logoColor=86efac" alt="Kotlin"/>
  <img src="https://img.shields.io/badge/Dart-10251a?style=for-the-badge&logo=dart&logoColor=86efac" alt="Dart"/>
  <img src="https://img.shields.io/badge/Flutter-10251a?style=for-the-badge&logo=flutter&logoColor=86efac" alt="Flutter"/>
  <img src="https://img.shields.io/badge/C%2B%2B-10251a?style=for-the-badge&logo=cplusplus&logoColor=86efac" alt="C++"/>
  <img src="https://img.shields.io/badge/Python-10251a?style=for-the-badge&logo=python&logoColor=86efac" alt="Python"/>
  <img src="https://img.shields.io/badge/Bash-10251a?style=for-the-badge&logo=gnubash&logoColor=86efac" alt="Bash"/>
  <br/><br/>
  <strong>Platforms &amp; systems</strong><br/>
  <img src="https://img.shields.io/badge/Android-10251a?style=for-the-badge&logo=android&logoColor=86efac" alt="Android"/>
  <img src="https://img.shields.io/badge/Linux-10251a?style=for-the-badge&logo=linux&logoColor=86efac" alt="Linux"/>
  <img src="https://img.shields.io/badge/Termux-10251a?style=for-the-badge&logo=gnubash&logoColor=86efac" alt="Termux"/>
  <img src="https://img.shields.io/badge/Debian-10251a?style=for-the-badge&logo=debian&logoColor=86efac" alt="Debian"/>
  <img src="https://img.shields.io/badge/Vulkan-10251a?style=for-the-badge&logo=vulkan&logoColor=86efac" alt="Vulkan"/>
  <img src="https://img.shields.io/badge/SQLite-10251a?style=for-the-badge&logo=sqlite&logoColor=86efac" alt="SQLite"/>
  <br/><br/>
  <strong>Build, AI &amp; delivery</strong><br/>
  <img src="https://img.shields.io/badge/CMake-10251a?style=for-the-badge&logo=cmake&logoColor=86efac" alt="CMake"/>
  <img src="https://img.shields.io/badge/Ninja-10251a?style=for-the-badge&logo=ninja&logoColor=86efac" alt="Ninja"/>
  <img src="https://img.shields.io/badge/Git-10251a?style=for-the-badge&logo=git&logoColor=86efac" alt="Git"/>
  <img src="https://img.shields.io/badge/GitHub_Actions-10251a?style=for-the-badge&logo=githubactions&logoColor=86efac" alt="GitHub Actions"/>
  <img src="https://img.shields.io/badge/GGUF-10251a?style=for-the-badge&logo=huggingface&logoColor=86efac" alt="GGUF"/>
  <img src="https://img.shields.io/badge/llama.cpp-10251a?style=for-the-badge&logo=cplusplus&logoColor=86efac" alt="llama.cpp"/>
</p>

## Practical technology services

Alongside independent engineering, I provide practical technology and digital support:

- **Development:** [Website development](https://soobujmiah.github.io/services/web-development/) · [Custom software](https://soobujmiah.github.io/services/software-development/)
- **Device support:** [Computer support](https://soobujmiah.github.io/services/computer-support/) · [Android support](https://soobujmiah.github.io/services/android-support/)
- **Business & creative:** [Business technology](https://soobujmiah.github.io/services/business-technology/) · [Graphics design](https://soobujmiah.github.io/services/graphics-design/)
- **Digital operations:** [Office administration](https://soobujmiah.github.io/services/office-administration/) · [Data entry and data work](https://soobujmiah.github.io/services/data-entry/)

Browse the [complete services catalogue](https://soobujmiah.github.io/services/).

## Connect

<p align="center">
  <a href="https://github.com/soobujmiah"><img src="https://img.shields.io/badge/GitHub-Profile-10251a?style=for-the-badge&logo=github&logoColor=86efac" alt="GitHub"/></a>
  <a href="https://linkedin.com/in/soobujmiah"><img src="https://img.shields.io/badge/LinkedIn-Professional-10251a?style=for-the-badge&logo=linkedin&logoColor=86efac" alt="LinkedIn"/></a>
  <a href="https://peerlist.io/soobujmiah"><img src="https://img.shields.io/badge/Peerlist-Community-10251a?style=for-the-badge&logo=peerlist&logoColor=86efac" alt="Peerlist"/></a>
  <a href="https://huggingface.co/soobujmiah"><img src="https://img.shields.io/badge/Hugging_Face-AI-10251a?style=for-the-badge&logo=huggingface&logoColor=86efac" alt="Hugging Face"/></a>
  <br/>
  <a href="https://dev.to/soobujmiah"><img src="https://img.shields.io/badge/DEV.to-Writing-10251a?style=flat-square&logo=devdotto&logoColor=86efac" alt="DEV.to"/></a>
  <a href="https://medium.com/@soobujmiah"><img src="https://img.shields.io/badge/Medium-Articles-10251a?style=flat-square&logo=medium&logoColor=86efac" alt="Medium"/></a>
  <a href="https://youtube.com/@soobujmiah"><img src="https://img.shields.io/badge/YouTube-Video-10251a?style=flat-square&logo=youtube&logoColor=86efac" alt="YouTube"/></a>
  <a href="https://t.me/soobujmiah"><img src="https://img.shields.io/badge/Telegram-Contact-10251a?style=flat-square&logo=telegram&logoColor=86efac" alt="Telegram"/></a>
  <a href="https://x.com/soobujmiah"><img src="https://img.shields.io/badge/X-Social-10251a?style=flat-square&logo=x&logoColor=86efac" alt="X"/></a>
</p>

---

<p align="center">
  <sub>For the bilingual overview, service details and broader project documentation, visit <a href="https://soobujmiah.github.io">soobujmiah.github.io</a>.</sub>
</p>
