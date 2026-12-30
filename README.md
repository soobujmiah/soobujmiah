<div align="center">

<img src="./assets/profile-banner.svg?v=12" alt="Sobuj Miah — Independent Software and AI Systems Engineer" width="100%" />

<p>
<a href="https://github.com/soobujmiah"><img src="https://img.shields.io/badge/GitHub-soobujmiah-10251a?style=flat-square&logo=github&logoColor=86efac" alt="GitHub"/></a>
<a href="https://linkedin.com/in/soobujmiah"><img src="https://img.shields.io/badge/LinkedIn-Professional-10251a?style=flat-square&logo=linkedin&logoColor=86efac" alt="LinkedIn"/></a>
<a href="https://huggingface.co/soobujmiah"><img src="https://img.shields.io/badge/Hugging_Face-AI_Research-10251a?style=flat-square&logo=huggingface&logoColor=86efac" alt="Hugging Face"/></a>
<a href="https://soobujmiah.github.io"><img src="https://img.shields.io/badge/Portfolio-Explore-10251a?style=flat-square&logo=githubpages&logoColor=86efac" alt="Portfolio"/></a>
</p>

**Independent Software & AI Systems Engineer**  
On-device AI · Android · ARM64 Linux · Native Tooling · Applied Software

</div>

---

I design and build practical software systems across native Android, ARM64 Linux, local AI and business operations. My work spans application architecture, device-level experimentation, native toolchains and evidence-led delivery.

**Engineering standard:** distinguish implemented source from tested behavior, CI evidence from physical-device validation, and working capabilities from experiments or roadmap items.

## Engineering domains

<img src="./assets/profile-capabilities.svg?v=12" alt="Four engineering domains: on-device intelligence, Android and ARM64 systems, software delivery, and practical digital services." width="100%" />

## Selected systems

Independent products with distinct technical boundaries. DroidNux is the primary engineering focus; Songjog is the next product priority, followed by Ternux and LAI.

### 01 / DroidNux — Native Android Computing

[![DroidNux CI](https://github.com/soobujmiah/droidnux/actions/workflows/android-ci.yml/badge.svg)](https://github.com/soobujmiah/droidnux/actions/workflows/android-ci.yml) [Repository](https://github.com/soobujmiah/droidnux) · [Roadmap](https://github.com/soobujmiah/droidnux/blob/main/docs/ROADMAP.md) · [Device evidence](https://github.com/soobujmiah/droidnux/blob/main/docs/testing/DEVICE_EVIDENCE_AND_TEST_REPORTS.md)

An offline-first Android personal-computing and local-AI platform inside the standard app sandbox—not a replacement operating system.

- Kotlin/Jetpack Compose, native terminal/PTY, app-private workspace and scoped file access.
- CPU local-LLM inference, embeddings, policy-controlled agent foundations and Vulkan compute experiments.
- Feature catalog: **211 IDs — 39 verified, 4 in progress, 18 implemented-unverified, 150 not started.** Counts represent scoped evidence, not qualification of the latest patch.
- Xeno design-system source merged with CI passing; emulator/physical-device visual acceptance and X7 owner acceptance remain open. M1 security/reliability validation is not complete.

### 02 / Songjog — Business Operations

[![Songjog CI](https://github.com/soobujmiah/songjog/actions/workflows/flutter-ci.yml/badge.svg)](https://github.com/soobujmiah/songjog/actions/workflows/flutter-ci.yml) [Repository](https://github.com/soobujmiah/songjog) · [Implementation plan](https://github.com/soobujmiah/songjog/blob/main/docs/implementation/MASTER_IMPLEMENTATION_PLAN.md)

A Bengali-first Android business and institution operations product, beginning with the Owner Edition for shops and service businesses.

- Fast daily entry, local financial records, customer documents and auditable corrections.
- Private cost/margin handling and adaptive workflows by business type.
- Foundation and Phase 1 work are in progress. Connected multi-role, education, commerce and backend capabilities remain planned—not shipped.

### 03 / Ternux — ARM64 Linux Workstation

[![Ternux CI](https://github.com/soobujmiah/ternux/actions/workflows/ci.yml/badge.svg)](https://github.com/soobujmiah/ternux/actions/workflows/ci.yml) [Repository](https://github.com/soobujmiah/ternux) · [Implementation status](https://github.com/soobujmiah/ternux/blob/main/docs/project/IMPLEMENTATION-STATUS.md) · [Benchmarks](https://github.com/soobujmiah/ternux/blob/main/docs/BENCHMARKS.md)

A no-root Linux desktop and development workspace for ARM64 Android, using native Termux with managed PRoot guests.

- Four maintained desktop profiles: Debian, Ubuntu, Kali Linux and Alpine; Xfce through Termux:X11.
- CLI, GTK manager, terminal UI and loopback browser control center share a typed operation catalog.
- Zink/Turnip, VirGL and software-rendering routes are device-dependent. PRoot is a user-space environment, not a security boundary; not every feature is qualified on every device.

### 04 / LAI — Local AI & Automation Runtime

[![LAI CI](https://github.com/soobujmiah/lai/actions/workflows/android_build.yml/badge.svg)](https://github.com/soobujmiah/lai/actions/workflows/android_build.yml) [Repository](https://github.com/soobujmiah/lai) · [Project state](https://github.com/soobujmiah/lai/blob/main/PROJECT_STATE.md)

A privacy-focused, Bangla-first Android local-AI runtime with consent-driven automation.

- Offline GGUF model workflows and ARM64 llama.cpp CPU inference.
- Typed tool policies, explicit confirmation, Accessibility integration and Shizuku-backed operations.
- CPU is the supported inference backend. GPU/NPU acceleration is not claimed; current reply correctness and newer device behavior require owner validation.

### Supporting infrastructure / ADT

[![ADT release](https://img.shields.io/badge/ADT-release_v37.0.0-22c55e?style=flat-square)](https://github.com/soobujmiah/adt/releases) [Repository](https://github.com/soobujmiah/adt) · [Real-device validation](https://github.com/soobujmiah/adt/blob/main/docs/REAL_DEVICE_BUILD_VALIDATION.md)

Native ARM64 Android SDK build-tools and platform-tools for Linux ARM64, including Termux + PRoot Debian. The documented APK build, signing, ADB installation and runtime path was validated on a Redmi Turbo 4 Pro running Android 16/API 36. This is environment-specific evidence, not a universal compatibility claim.

<img src="./assets/project-ecosystem.svg?v=12" alt="Project ecosystem: DroidNux, Songjog, Ternux and LAI are independent products; ADT provides supporting ARM64 Android development infrastructure." width="100%" />

## Engineering workflow

`Specify → Audit → Design → Implement → Build → Test → Measure → Diagnose → Document`

Source-controlled workflows, automated tests and reproducible build evidence are standard. Hardware-dependent behavior receives a separate device-validation gate; CI success alone is not proof of physical-device behavior.

## Engineering principles

- **Evidence over claims** — precise implementation, CI, device and experimental status.
- **Privacy and local control** — offline-first workflows, scoped access and explicit data boundaries.
- **Least privilege** — no unnecessary root, broad storage access or unrestricted command execution.
- **Fail closed** — unsupported or unqualified paths remain unavailable rather than being presented as working.
- **Reproducibility** — traceable source, build inputs, tests, diagnostics and artifacts.
- **User consent** — consequential automation requires explicit authorization and auditable execution.

## Technology

<p align="center">
<strong>Languages &amp; application</strong><br/>
<img src="https://img.shields.io/badge/Kotlin-10251a?style=flat-square&logo=kotlin&logoColor=86efac" alt="Kotlin"/>
<img src="https://img.shields.io/badge/Dart-10251a?style=flat-square&logo=dart&logoColor=86efac" alt="Dart"/>
<img src="https://img.shields.io/badge/Flutter-10251a?style=flat-square&logo=flutter&logoColor=86efac" alt="Flutter"/>
<img src="https://img.shields.io/badge/C%2B%2B-10251a?style=flat-square&logo=cplusplus&logoColor=86efac" alt="C++"/>
<img src="https://img.shields.io/badge/Python-10251a?style=flat-square&logo=python&logoColor=86efac" alt="Python"/>
<img src="https://img.shields.io/badge/Bash-10251a?style=flat-square&logo=gnubash&logoColor=86efac" alt="Bash"/>
<br/><br/>
<strong>Platforms &amp; runtime</strong><br/>
<img src="https://img.shields.io/badge/Android-10251a?style=flat-square&logo=android&logoColor=86efac" alt="Android"/>
<img src="https://img.shields.io/badge/Linux-10251a?style=flat-square&logo=linux&logoColor=86efac" alt="Linux"/>
<img src="https://img.shields.io/badge/Termux-10251a?style=flat-square&logo=gnubash&logoColor=86efac" alt="Termux"/>
<img src="https://img.shields.io/badge/Debian-10251a?style=flat-square&logo=debian&logoColor=86efac" alt="Debian"/>
<img src="https://img.shields.io/badge/Vulkan-10251a?style=flat-square&logo=vulkan&logoColor=86efac" alt="Vulkan"/>
<img src="https://img.shields.io/badge/llama.cpp-10251a?style=flat-square&logo=cplusplus&logoColor=86efac" alt="llama.cpp"/>
<br/><br/>
<strong>Build &amp; delivery</strong><br/>
<img src="https://img.shields.io/badge/Git-10251a?style=flat-square&logo=git&logoColor=86efac" alt="Git"/>
<img src="https://img.shields.io/badge/GitHub_Actions-10251a?style=flat-square&logo=githubactions&logoColor=86efac" alt="GitHub Actions"/>
<img src="https://img.shields.io/badge/CMake-10251a?style=flat-square&logo=cmake&logoColor=86efac" alt="CMake"/>
<img src="https://img.shields.io/badge/SQLite-10251a?style=flat-square&logo=sqlite&logoColor=86efac" alt="SQLite"/>
</p>

## Services

[Software development](https://soobujmiah.github.io/services/software-development/) · [Web development](https://soobujmiah.github.io/services/web-development/) · [Android support](https://soobujmiah.github.io/services/android-support/) · [Computer support](https://soobujmiah.github.io/services/computer-support/) · [Business technology](https://soobujmiah.github.io/services/business-technology/) · [All services](https://soobujmiah.github.io/services/)

## Connect

[Portfolio](https://soobujmiah.github.io) · [LinkedIn](https://linkedin.com/in/soobujmiah) · [GitHub](https://github.com/soobujmiah) · [Hugging Face](https://huggingface.co/soobujmiah) · [Peerlist](https://peerlist.io/soobujmiah) · [DEV](https://dev.to/soobujmiah) · [Medium](https://medium.com/@soobujmiah) · [YouTube](https://youtube.com/@soobujmiah) · [Telegram](https://t.me/soobujmiah) · [X](https://x.com/soobujmiah)

---

<div align="center"><sub>Independent engineering · Privacy-first systems · Evidence-led delivery</sub></div>
