<div align="center">

<img src="./assets/profile-hero-v5.svg" width="100%" alt="Sobuj Miah — Software and AI Systems Engineer"/>

<p>
<a href="#selected-work">Selected work</a> &nbsp; / &nbsp;
<a href="#what-i-do">What I do</a> &nbsp; / &nbsp;
<a href="#toolbox">Toolbox</a> &nbsp; / &nbsp;
<a href="#lets-connect">Connect</a>
</p>

### I build software that brings useful ideas to life.

Native Android, local AI, ARM64 Linux and practical tools for everyday work.

</div>

---

## A little about my work

I’m an independent software and AI systems engineer focused on building useful, dependable technology. I work across product design, application architecture, native development, local inference and the tooling that connects them.

I’m especially interested in **on-device intelligence**, **privacy-first computing**, and making capable software work well on real devices—not just in a demo.

<div align="center">

| Product engineering | Systems exploration | Practical delivery |
|:---:|:---:|:---:|
| From idea to usable app | Runtime, hardware and Linux | Test, measure and improve |

</div>

## Selected work

The projects below are separate systems with different goals. This is the current focus order.

### <span style="color:#9b8cff">01</span> DroidNux
**Native Android computing · Primary project**

An offline-first Android environment for personal computing and local AI, built within the standard Android app sandbox.

- Kotlin and Jetpack Compose application
- Native terminal/PTY and app-private workspace
- Scoped storage and permission-aware file access
- CPU local-LLM inference, embeddings and controlled agent foundations
- Vulkan compute experiments; GPU/NPU acceleration is not presented as generally supported

<details>
<summary><strong>Project notes and evidence</strong></summary>

| Feature catalog state | Items |
|---|---:|
| Verified | 39 |
| In progress | 4 |
| Implemented, not yet verified | 18 |
| Not started | 150 |
| **Total** | **211** |

These counts describe the scoped feature catalog; they do not qualify every recent change. Xeno design-system source has merged with CI passing, while emulator/physical-device visual acceptance and X7 owner acceptance remain open. M1 security and reliability validation is not complete.

**Project links:** [Repository](https://github.com/soobujmiah/droidnux) · [Roadmap](https://github.com/soobujmiah/droidnux/blob/main/docs/ROADMAP.md) · [Device evidence](https://github.com/soobujmiah/droidnux/blob/main/docs/testing/DEVICE_EVIDENCE_AND_TEST_REPORTS.md) · [Issues](https://github.com/soobujmiah/droidnux/issues)

</details>

### <span style="color:#55d6c2">02</span> Songjog
**Business operations · Product project**

A Bengali-first Android product for shops, services and institutions, starting with an Owner Edition designed around everyday business operations.

- Daily business workflows and record keeping
- Customer and transaction information
- Auditable corrections and practical owner controls
- Workflows adaptable to different business types

<details>
<summary><strong>Product scope</strong></summary>

Foundation and Phase 1 are in progress. Connected multi-role, education, commerce and backend capabilities are planned—not represented as shipped.

**Project links:** [Repository](https://github.com/soobujmiah/songjog) · [Implementation plan](https://github.com/soobujmiah/songjog/blob/main/docs/implementation/MASTER_IMPLEMENTATION_PLAN.md) · [Issues](https://github.com/soobujmiah/songjog/issues)

</details>

### <span style="color:#69a9ff">03</span> Ternux
**ARM64 Linux workstation · Systems project**

A no-root Linux desktop and development workspace for ARM64 Android, combining native Termux with managed PRoot environments.

- Debian, Ubuntu, Kali Linux and Alpine environments
- Xfce desktop through Termux:X11
- CLI, GTK manager, TUI and loopback browser control center
- Zink/Turnip, VirGL and software-rendering paths, depending on device support

<details>
<summary><strong>Technical boundary</strong></summary>

PRoot provides a user-space environment; it is not a security boundary. Graphics and desktop capabilities vary by device and configuration.

**Project links:** [Repository](https://github.com/soobujmiah/ternux) · [Implementation status](https://github.com/soobujmiah/ternux/blob/main/docs/project/IMPLEMENTATION-STATUS.md) · [Benchmarks](https://github.com/soobujmiah/ternux/blob/main/docs/BENCHMARKS.md)

</details>

### <span style="color:#ff9c85">04</span> LAI
**Local AI and automation runtime**

A privacy-focused, Bangla-first Android runtime for offline models and user-controlled automation.

- Offline GGUF model workflows
- ARM64 llama.cpp CPU inference
- Typed tool policies and explicit confirmation
- Accessibility and Shizuku-backed Android operations

<details>
<summary><strong>Runtime notes</strong></summary>

CPU is the supported inference backend. GPU/NPU acceleration is not claimed. Reply correctness and behavior on newer devices require owner validation.

**Project links:** [Repository](https://github.com/soobujmiah/lai) · [Project state](https://github.com/soobujmiah/lai/blob/main/PROJECT_STATE.md) · [Issues](https://github.com/soobujmiah/lai/issues)

</details>

### <span style="color:#f5c66f">Supporting toolchain</span> ADT

Native ARM64 Android SDK build-tools and platform-tools for Linux ARM64, including Termux and PRoot Debian. The documented APK build, signing, ADB installation and runtime path has been validated on Redmi Turbo 4 Pro with Android 16 / API 36.

[Repository](https://github.com/soobujmiah/adt) · [Real-device validation](https://github.com/soobujmiah/adt/blob/main/docs/REAL_DEVICE_BUILD_VALIDATION.md)

---

## What I do

| Focus | Work |
|---|---|
| Android engineering | Native Android apps, Kotlin, Jetpack Compose and platform integration |
| Local AI | On-device inference, GGUF, llama.cpp, quantization and runtime evaluation |
| Linux & tooling | ARM64 Linux, Termux, PRoot, build tools and developer environments |
| Product engineering | Requirements, architecture, implementation and iteration |
| Quality & reliability | Repository audits, automated tests, diagnostics and device qualification |
| Web & digital services | Websites, deployment, maintenance and business workflows |

## Toolbox

<div align="center">

**Languages & frameworks**

<img src="https://skillicons.dev/icons?i=kotlin,dart,flutter,cpp,python,bash" alt="Kotlin, Dart, Flutter, C++, Python and Bash"/>

**Platforms & engineering tools**

<img src="https://skillicons.dev/icons?i=android,linux,debian,git,github,cmake,sqlite" alt="Android, Linux, Debian, Git, GitHub, CMake and SQLite"/>

</div>

Additional areas: Vulkan, Termux, llama.cpp, GitHub Actions, native Android tooling and ARM64 runtime diagnostics.

## How I approach engineering

<div align="center">

**Understand → Design → Build → Test → Measure → Improve**

</div>

I prefer small, reviewable changes and clear technical boundaries. I distinguish source implementation from automated test results, CI evidence and real-device validation. If something is experimental or unverified, I label it that way.

My default priorities are privacy, offline capability, least privilege, maintainability and practical usefulness.

## GitHub activity

<div align="center">

<img src="https://github-readme-activity-graph.vercel.app/graph?username=soobujmiah&bg_color=0d1424&color=9eadd0&line=55d6c2&point=ff9c85&area=true&hide_border=true" width="100%" alt="GitHub contribution activity graph"/>

</div>

<sub>Activity graph is generated by a third-party service and may occasionally be unavailable or delayed.</sub>

## Let’s connect

If you’re building something practical around Android, local AI, Linux tooling or business software, I’m open to meaningful collaboration.

<div align="center">

<a href="https://soobujmiah.github.io">Portfolio</a> &nbsp;·&nbsp;
<a href="https://linkedin.com/in/soobujmiah">LinkedIn</a> &nbsp;·&nbsp;
<a href="https://huggingface.co/soobujmiah">Hugging Face</a> &nbsp;·&nbsp;
<a href="https://peerlist.io/soobujmiah">Peerlist</a> &nbsp;·&nbsp;
<a href="https://dev.to/soobujmiah">DEV</a> &nbsp;·&nbsp;
<a href="https://medium.com/@soobujmiah">Medium</a> &nbsp;·&nbsp;
<a href="https://youtube.com/@soobujmiah">YouTube</a> &nbsp;·&nbsp;
<a href="https://t.me/soobujmiah">Telegram</a> &nbsp;·&nbsp;
<a href="https://x.com/soobujmiah">X</a>

<br/><br/>

<sub>CURIOUS BY NATURE. PRACTICAL BY DESIGN.</sub>

</div>
