<div align="center">

<img src="./assets/profile-banner.svg?v=10" alt="Sobuj Miah — Independent Software and AI Systems Engineer" width="100%" />

</div>

<h1 align="center">Sobuj Miah</h1>

<p align="center">
  <strong>Independent Software &amp; AI Systems Engineer</strong><br/>
  On-device AI · Android · ARM64 Linux · Native Tooling · Software Systems
</p>

<p align="center">
  <a href="https://github.com/soobujmiah"><img src="https://img.shields.io/badge/GitHub-soobujmiah-10251a?style=flat-square&logo=github&logoColor=86efac" alt="GitHub profile"/></a>
  <a href="https://linkedin.com/in/soobujmiah"><img src="https://img.shields.io/badge/LinkedIn-Connect-10251a?style=flat-square&logo=linkedin&logoColor=86efac" alt="LinkedIn"/></a>
  <a href="https://huggingface.co/soobujmiah"><img src="https://img.shields.io/badge/Hugging_Face-Research-10251a?style=flat-square&logo=huggingface&logoColor=86efac" alt="Hugging Face"/></a>
</p>

I am a self-taught software and technology builder based in Dhaka, Bangladesh. I design and build practical systems across on-device AI, Android, ARM64 Linux, native development tools, and automation. My work also spans web and custom software, device support, and digital workflows for practical business needs.

**Evidence is part of the engineering.** I distinguish what is implemented, measured on real hardware, experimental, and still under development—rather than presenting every technical possibility as a shipped capability.

---

## Engineering at a glance

<img src="./assets/profile-capabilities.svg?v=10" alt="Four engineering domains: intelligent systems, Android and ARM64, software delivery, and practical digital services" width="100%"/>

| Domain | What I work on |
|---|---|
| **Intelligent systems** | Local LLM inference, model/runtime evaluation, Bangla-first AI workflows, consent-aware Android automation |
| **Android & ARM64** | Native Android toolchains, no-root environments, device-level debugging, graphics and GPU qualification |
| **Software engineering** | Android applications, creative/document tools, business software, automation and system integration |
| **Build & verification** | Source-based builds, CI, reproducible artifacts, checksums, testing and technical documentation |

## Selected projects

I build four independent products that solve distinct, practical engineering problems—from turning Android devices into Linux workstations to bringing private on-device AI and dependable business workflows closer to everyday use. Each project is developed and documented on its own merits, with capability claims tied to implementation status and verifiable evidence.

| Project | Focus | Engineering highlights |
|---|---|---|
| **[Ternux](https://github.com/soobujmiah/ternux)** · [![CI](https://github.com/soobujmiah/ternux/actions/workflows/ci.yml/badge.svg)](https://github.com/soobujmiah/ternux/actions/workflows/ci.yml) | **Linux workstation on Android** — a no-root ARM64 development environment built around native Termux and managed PRoot Linux desktops. | Debian, Ubuntu, Kali and Alpine desktop profiles; Termux:X11 and Xfce; Zink/Turnip, VirGL and software-rendering routes; shared CLI, native GTK manager and terminal/browser control interfaces. |
| **[DroidNux](https://github.com/soobujmiah/droidnux)** · [![CI](https://github.com/soobujmiah/droidnux/actions/workflows/android-ci.yml/badge.svg)](https://github.com/soobujmiah/droidnux/actions/workflows/android-ci.yml) | **Native Android computing platform** — an offline-first, app-sandboxed workstation and local-AI environment, designed to work without root, Termux or PRoot. | Kotlin/Compose application; native terminal and CPU-based local LLM runtime; Vulkan compute qualification; least-privilege permissions, structured diagnostics and hardware-backed validation. |
| **[LAI](https://github.com/soobujmiah/lai)** · [![CI](https://github.com/soobujmiah/lai/actions/workflows/android_build.yml/badge.svg)](https://github.com/soobujmiah/lai/actions/workflows/android_build.yml) | **Bangla-first private AI and Android automation** — a local LLM experience with explicit user consent and controlled device interactions. | On-device ARM64 `llama.cpp` CPU inference; offline GGUF model workflow; Shizuku and Accessibility permission boundaries; typed action policies and hash-chained audit records. GPU/NPU inference remains under qualification and is not presented as a supported capability. |
| **[Songjog (সংযোগ)](https://github.com/soobujmiah/songjog)** · [![CI](https://github.com/soobujmiah/songjog/actions/workflows/flutter-ci.yml/badge.svg)](https://github.com/soobujmiah/songjog/actions/workflows/flutter-ci.yml) | **Bangla-first business and institution operations** — practical daily workflows for shops and service businesses, with room to expand to other institution types. | Fast daily business entry; reliable operational and financial records; auditable corrections; customer-facing documents with private cost and margin data kept separate. |

## Verification & research status

I keep capability claims tied to their actual maturity.

- **Hardware-validated:** ARM64 `llama.cpp` CPU inference with measured throughput and TTFT; AOSP toolchain builds for ARM64 glibc with verified artifacts; Android Vulkan desktop rendering through Zink/Turnip with a measured glmark2 result.
- **Diagnosed and gated:** An Adreno Vulkan crash in LAI's GPU inference path was root-caused with symbols. The unstable path remains fail-closed instead of being described as production-ready.
- **Experimental / under qualification:** GPU LLM inference on Adreno Vulkan and Qualcomm Hexagon/QNN NPU paths. These are qualification efforts, not shipped capabilities.

<img src="./assets/project-ecosystem.svg?v=10" alt="System map connecting the Android development environment, shared engineering toolchain, and independent projects" width="100%"/>

## How I build

My development loop is Android-centered and uses native Termux tooling, project-specific toolchains, Git/GitHub, and GitHub Actions for repeatable builds. Linux environments are used where a project requires them. Device-facing changes are installed and exercised on physical hardware, then investigated, rebuilt, and retested.

**Typical engineering cycle:** Specify → Implement → Build → Test → Measure → Diagnose → Document.

## Engineering principles

- **Evidence before claims** — separate implemented, measured, experimental and planned work.
- **Fail closed** — keep unsupported or unstable hardware paths gated.
- **Device-first validation** — verify device-facing behavior on real hardware.
- **Reproducibility** — make source, build inputs, checksums, tests and artifacts traceable.
- **Consent and auditability** — keep privileged Android automation explicit, bounded and logged.
- **Offline resilience** — preserve useful workflows and artifacts without permanent network access.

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
