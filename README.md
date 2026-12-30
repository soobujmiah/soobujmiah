<div align="center">

<img src="./assets/neural-link-hero.svg" width="100%" alt="Neural Link — Sobuj Miah, independent software and AI systems engineer"/>

<a href="#identity-core">IDENTITY</a> &nbsp; ◈ &nbsp;
<a href="#project-nodes">PROJECT NODES</a> &nbsp; ◈ &nbsp;
<a href="#toolchain-signals">TOOLCHAIN</a> &nbsp; ◈ &nbsp;
<a href="#build-protocol">METHOD</a> &nbsp; ◈ &nbsp;
<a href="#open-channel">CONTACT</a>

</div>

<div align="center">

**ANDROID SYSTEMS** &nbsp; ◈ &nbsp; **LOCAL AI** &nbsp; ◈ &nbsp; **ARM64 COMPUTING**

</div>

<img src="./assets/neural-section-focus.svg" width="100%" alt="Identity and engineering focus"/>

## Identity / Core

I’m an independent software and AI systems engineer working across **Android software, local AI, ARM64 computing and practical product systems**. I move between architecture, implementation, device-level experiments and real workflows.

My focus is not technology for a polished demo. I care about systems that remain useful under real constraints: explicit permissions, inspectable behavior, reproducible checks and honest capability boundaries.

<div align="center">

| CORE PRINCIPLE | ENGINEERING SIGNAL |
|:---:|:---|
| Privacy-first | Data and capabilities stay within clear boundaries |
| Offline-capable | Useful workflows should not depend on constant connectivity |
| Least privilege | Access is explicit, scoped and user-controlled |
| Evidence-led | Implementation, tests and device validation are distinct |

</div>

**Current engineering surfaces:** Android application architecture · local inference · Linux userlands · ARM64 toolchains · system diagnostics · Bengali-first product workflows.

<img src="./assets/neural-section-projects.svg" width="100%" alt="Project nodes"/>

## Project Nodes

Four independent products and engineering systems, each solving a distinct problem.

<img src="./assets/neural-link-network.svg" width="100%" alt="Animated neural network connecting Ternux, DroidNux, Songjog and LAI"/>

### 01 / TERNUX
**ARM64 Linux workstation for Android**

A no-root Linux desktop and development workspace for ARM64 Android, combining native Termux with managed PRoot environments.

- **Userlands:** Debian, Ubuntu, Kali Linux and Alpine
- **Desktop:** Xfce through Termux:X11
- **Interfaces:** CLI, GTK manager, TUI and loopback browser control center
- **Graphics:** Zink/Turnip, VirGL and software-rendering paths, depending on device support

*Boundary:* PRoot provides a user-space environment; it is not a security boundary. Graphics and desktop capabilities vary by device and configuration.

[Repository](https://github.com/soobujmiah/ternux) · [Implementation status](https://github.com/soobujmiah/ternux/blob/main/docs/project/IMPLEMENTATION-STATUS.md) · [Benchmarks](https://github.com/soobujmiah/ternux/blob/main/docs/BENCHMARKS.md)

---

### 02 / DROIDNUX
**Native Android computing and local AI**

An offline-first Android environment for personal computing and local AI, built within the standard Android app sandbox.

- **Application:** Kotlin and Jetpack Compose
- **Runtime:** Native terminal/PTY and app-private workspace
- **Security:** Scoped storage and permission-aware file access
- **AI:** CPU local-LLM inference, embeddings and controlled agent foundations
- **Acceleration:** Vulkan compute experiments; GPU/NPU acceleration is not presented as generally supported

**Feature catalog snapshot**

| State | Count |
|:--|--:|
| Verified | 39 |
| In progress | 4 |
| Implemented, not yet verified | 18 |
| Not started | 150 |
| **Total** | **211** |

These counts describe the scoped feature catalog, not qualification of every recent change. Xeno design-system source has merged with CI passing; emulator/physical-device visual acceptance and X7 owner acceptance remain open. M1 security and reliability validation is not complete.

[Repository](https://github.com/soobujmiah/droidnux) · [Roadmap](https://github.com/soobujmiah/droidnux/blob/main/docs/ROADMAP.md) · [Device evidence](https://github.com/soobujmiah/droidnux/blob/main/docs/testing/DEVICE_EVIDENCE_AND_TEST_REPORTS.md) · [Issues](https://github.com/soobujmiah/droidnux/issues)

---

### 03 / SONGJOG
**Bengali-first business operations**

A Bengali-first Android product for shops, services and institutions, starting with an Owner Edition designed around everyday business operations.

- Daily business workflows and record keeping
- Customer and transaction information
- Auditable corrections and practical owner controls
- Workflows adaptable to different business types

*Scope boundary:* Foundation and Phase 1 are in progress. Connected multi-role, education, commerce and backend capabilities are planned—not represented as shipped.

[Repository](https://github.com/soobujmiah/songjog) · [Implementation plan](https://github.com/soobujmiah/songjog/blob/main/docs/implementation/MASTER_IMPLEMENTATION_PLAN.md) · [Issues](https://github.com/soobujmiah/songjog/issues)

---

### 04 / LAI
**Local AI and automation runtime**

A privacy-focused, Bangla-first Android runtime for offline models and user-controlled automation.

- Offline GGUF model workflows
- ARM64 llama.cpp CPU inference
- Typed tool policies and explicit confirmation
- Accessibility and Shizuku-backed Android operations

*Runtime boundary:* CPU is the supported inference backend. GPU/NPU acceleration is not claimed. Reply correctness and behavior on newer devices require owner validation.

[Repository](https://github.com/soobujmiah/lai) · [Project state](https://github.com/soobujmiah/lai/blob/main/PROJECT_STATE.md) · [Issues](https://github.com/soobujmiah/lai/issues)

### Supporting node / ADT

**Android Developer Toolchain** — Native ARM64 Android SDK build-tools and platform-tools for Linux ARM64, including Termux and PRoot Debian.

The documented APK build, signing, ADB installation and runtime path has been validated on Redmi Turbo 4 Pro with Android 16 / API 36.

[ADT repository](https://github.com/soobujmiah/adt) · [Real-device build validation](https://github.com/soobujmiah/adt/blob/main/docs/REAL_DEVICE_BUILD_VALIDATION.md)

<img src="./assets/neural-section-stack.svg" width="100%" alt="Toolchain and engineering signals"/>

## Toolchain / Signals

<div align="center">

**LANGUAGES, FRAMEWORKS, PLATFORMS & COMPUTE**

<img src="./assets/engineering-toolchain.svg" width="100%" alt="Unified visual map of languages, platforms and runtime technologies"/>



**ADDITIONAL COMPUTE & ENGINEERING**

Vulkan · Termux · llama.cpp · GGUF · GitHub Actions · ARM64 · Jetpack Compose

</div>

<img src="./assets/neural-section-method.svg" width="100%" alt="Engineering method"/>

## Build Protocol

<div align="center">

| 01 / DISCOVER | 02 / MODEL | 03 / IMPLEMENT |
|:---:|:---:|:---:|
| Understand constraints | Define architecture | Make focused changes |
| **04 / TEST** | **05 / MEASURE** | **06 / REFINE** |
| Verify behavior | Collect evidence | Improve safely |

</div>

I distinguish source implementation from automated test results, CI evidence and real-device validation. Experimental or unverified capabilities are labelled as such. I prefer small, reviewable changes, explicit permissions and maintainable foundations over claims that cannot be demonstrated.

## Activity / Live Signals

<div align="center">

**Contribution history**

<img src="https://github-readme-activity-graph.vercel.app/graph?username=soobujmiah&bg_color=081219&color=9bcfc0&line=42dfba&point=eafff8&area=true&area_color=123b36&hide_border=true" width="100%" alt="GitHub contribution activity graph"/>

**Animated neural signal**

<img src="./assets/activity-signal.svg" width="100%" alt="Continuously animated neural waveform; decorative visualization, not contribution data"/>

**Contribution calendar**

<img src="https://ghchart.rshah.org/42dfba/soobujmiah" width="100%" alt="GitHub contribution calendar"/>

**Neural activity grid**

<img src="./assets/synaptic-calendar.svg" width="100%" alt="Animated decorative neural grid, not contribution counts"/>

</div>

<sub>Activity graphics are generated by third-party services and may be delayed or unavailable. They are public activity signals, not a measure of engineering quality.</sub>

<img src="./assets/neural-section-contact.svg" width="100%" alt="Contact and collaboration channel"/>

## Open Channel

For practical collaboration around Android, local AI, Linux tooling or business software:

<div align="center">

<a href="https://github.com/soobujmiah"><img src="https://cdn.simpleicons.org/github/d5fff4" width="28" height="28" alt="GitHub"/></a> &nbsp;
<a href="https://linkedin.com/in/soobujmiah"><img src="./assets/icon-linkedin.svg" width="32" height="32" alt="LinkedIn"/></a> &nbsp;
<a href="https://x.com/soobujmiah"><img src="https://cdn.simpleicons.org/x/d5fff4" width="28" height="28" alt="X"/></a> &nbsp;
<a href="https://instagram.com/soobujmiah"><img src="https://cdn.simpleicons.org/instagram/d5fff4" width="28" height="28" alt="Instagram"/></a> &nbsp;
<a href="https://threads.net/@soobujmiah"><img src="https://cdn.simpleicons.org/threads/d5fff4" width="28" height="28" alt="Threads"/></a> &nbsp;
<a href="https://facebook.com/soobujmiah"><img src="https://cdn.simpleicons.org/facebook/d5fff4" width="28" height="28" alt="Facebook"/></a> &nbsp;
<a href="https://youtube.com/@soobujmiah"><img src="https://cdn.simpleicons.org/youtube/d5fff4" width="28" height="28" alt="YouTube"/></a> &nbsp;
<a href="https://t.me/soobujmiah"><img src="https://cdn.simpleicons.org/telegram/d5fff4" width="28" height="28" alt="Telegram"/></a> &nbsp;
<a href="https://wa.me/8801617040846"><img src="https://cdn.simpleicons.org/whatsapp/d5fff4" width="28" height="28" alt="WhatsApp"/></a> &nbsp;
<a href="https://dev.to/soobujmiah"><img src="https://cdn.simpleicons.org/devdotto/d5fff4" width="28" height="28" alt="DEV"/></a> &nbsp;
<a href="https://medium.com/@soobujmiah"><img src="https://cdn.simpleicons.org/medium/d5fff4" width="28" height="28" alt="Medium"/></a> &nbsp;
<a href="https://hashnode.com/@soobujmiah"><img src="https://cdn.simpleicons.org/hashnode/d5fff4" width="28" height="28" alt="Hashnode"/></a> &nbsp;
<a href="https://stackoverflow.com/users/33137111/soobujmiah"><img src="https://cdn.simpleicons.org/stackoverflow/d5fff4" width="28" height="28" alt="Stack Overflow"/></a> &nbsp;
<a href="https://huggingface.co/soobujmiah"><img src="https://cdn.simpleicons.org/huggingface/d5fff4" width="28" height="28" alt="Hugging Face"/></a> &nbsp;
<a href="https://about.me/soobujmiah"><img src="https://cdn.simpleicons.org/aboutdotme/d5fff4" width="28" height="28" alt="About.me"/></a> &nbsp;
<a href="https://peerlist.io/soobujmiah"><img src="https://cdn.simpleicons.org/peerlist/d5fff4" width="28" height="28" alt="Peerlist"/></a> &nbsp;
<a href="https://soobujmiah.wordpress.com/"><img src="https://cdn.simpleicons.org/wordpress/d5fff4" width="28" height="28" alt="WordPress"/></a> &nbsp;
<a href="https://www.producthunt.com/@soobujmiah"><img src="https://cdn.simpleicons.org/producthunt/d5fff4" width="28" height="28" alt="Product Hunt"/></a> &nbsp;
<a href="https://buymeacoffee.com/soobujmiah"><img src="https://cdn.simpleicons.org/buymeacoffee/d5fff4" width="28" height="28" alt="Buy Me a Coffee"/></a> &nbsp;
<a href="https://www.patreon.com/soobujmiah"><img src="https://cdn.simpleicons.org/patreon/d5fff4" width="28" height="28" alt="Patreon"/></a> &nbsp;
<a href="https://gravatar.com/soobujmiah"><img src="https://cdn.simpleicons.org/gravatar/d5fff4" width="28" height="28" alt="Gravatar"/></a>

**[Portfolio](https://soobujmiah.github.io)** · [Email](mailto:soobujmiah@gmail.com) · [WhatsApp](https://wa.me/8801617040846)

</div>

---

<div align="center">

<sub>SOFTWARE SYSTEMS · DEVICE ENGINEERING · LOCAL INTELLIGENCE</sub>

</div>
