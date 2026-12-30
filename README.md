<div align="center">

<img src="./assets/field-manual-hero.svg" width="100%" alt="Sobuj Miah — Engineering Field Manual: Android, ARM64 Linux, Local AI and Product Engineering"/>

[FIELD NOTES](#engineering-focus) &nbsp;·&nbsp; [SYSTEMS](#selected-systems) &nbsp;·&nbsp; [METHOD](#engineering-method) &nbsp;·&nbsp; [CONTACT](#contact)

</div>

> **Independent software & AI systems engineer.** I design and build practical software across native Android, on-device AI, ARM64 Linux and digital products—with a bias toward systems that can be inspected, tested and used in the real world.

---

## Engineering focus

| Domain | What I work on |
|:--|:--|
| **Device software** | Native Android, Kotlin, Jetpack Compose, platform integration and app-private runtimes |
| **Local intelligence** | GGUF models, llama.cpp, quantization, inference performance and controlled agent tooling |
| **ARM64 systems** | Termux, Linux userlands, developer toolchains, graphics paths and device qualification |
| **Product engineering** | Requirements, architecture, implementation, workflow design and iterative delivery |
| **Reliability** | Repository audits, automated tests, diagnostics, security boundaries and evidence-based validation |

**Operating principles:** privacy-first · offline-capable · least privilege · explicit permissions · measurable claims.

## Selected systems

*Four independent efforts across device computing, local intelligence and practical software.*

### 01 / TERNUX
**ARM64 Linux workstation for Android**

A no-root Linux desktop and development workspace for ARM64 Android, combining native Termux with managed PRoot environments.

- Debian, Ubuntu, Kali Linux and Alpine userlands
- Xfce desktop through Termux:X11
- CLI, GTK manager, TUI and loopback browser control center
- Zink/Turnip, VirGL and software-rendering paths, depending on device support

<details>
<summary>Architecture notes and project evidence</summary>

PRoot provides a user-space environment; it is not a security boundary. Graphics and desktop capabilities vary by device and configuration.

[Repository](https://github.com/soobujmiah/ternux) · [Implementation status](https://github.com/soobujmiah/ternux/blob/main/docs/project/IMPLEMENTATION-STATUS.md) · [Benchmarks](https://github.com/soobujmiah/ternux/blob/main/docs/BENCHMARKS.md)

</details>

### 02 / DROIDNUX
**Native Android computing and local AI**

An offline-first Android environment for personal computing and local AI, built within the standard Android app sandbox.

- Kotlin and Jetpack Compose application
- Native terminal/PTY and app-private workspace
- Scoped storage and permission-aware file access
- CPU local-LLM inference, embeddings and controlled agent foundations
- Vulkan compute experiments; GPU/NPU acceleration is not presented as generally supported

<details>
<summary>Feature catalog and validation boundaries</summary>

| Feature catalog state | Items |
|:--|--:|
| Verified | 39 |
| In progress | 4 |
| Implemented, not yet verified | 18 |
| Not started | 150 |
| **Total** | **211** |

These counts describe the scoped feature catalog; they do not qualify every recent change. Xeno design-system source has merged with CI passing, while emulator/physical-device visual acceptance and X7 owner acceptance remain open. M1 security and reliability validation is not complete.

[Repository](https://github.com/soobujmiah/droidnux) · [Roadmap](https://github.com/soobujmiah/droidnux/blob/main/docs/ROADMAP.md) · [Device evidence](https://github.com/soobujmiah/droidnux/blob/main/docs/testing/DEVICE_EVIDENCE_AND_TEST_REPORTS.md) · [Issues](https://github.com/soobujmiah/droidnux/issues)

</details>

### 03 / SONGJOG
**Bengali-first business operations**

A Bengali-first Android product for shops, services and institutions, starting with an Owner Edition designed around everyday business operations.

- Daily business workflows and record keeping
- Customer and transaction information
- Auditable corrections and practical owner controls
- Workflows adaptable to different business types

<details>
<summary>Product scope</summary>

Foundation and Phase 1 are in progress. Connected multi-role, education, commerce and backend capabilities are planned—not represented as shipped.

[Repository](https://github.com/soobujmiah/songjog) · [Implementation plan](https://github.com/soobujmiah/songjog/blob/main/docs/implementation/MASTER_IMPLEMENTATION_PLAN.md) · [Issues](https://github.com/soobujmiah/songjog/issues)

</details>

### 04 / LAI
**Local AI and automation runtime**

A privacy-focused, Bangla-first Android runtime for offline models and user-controlled automation.

- Offline GGUF model workflows
- ARM64 llama.cpp CPU inference
- Typed tool policies and explicit confirmation
- Accessibility and Shizuku-backed Android operations

<details>
<summary>Runtime scope</summary>

CPU is the supported inference backend. GPU/NPU acceleration is not claimed. Reply correctness and behavior on newer devices require owner validation.

[Repository](https://github.com/soobujmiah/lai) · [Project state](https://github.com/soobujmiah/lai/blob/main/PROJECT_STATE.md) · [Issues](https://github.com/soobujmiah/lai/issues)

</details>

---

## Supporting toolchain / ADT

**Android Developer Toolchain** — Native ARM64 Android SDK build-tools and platform-tools for Linux ARM64, including Termux and PRoot Debian.

The documented APK build, signing, ADB installation and runtime path has been validated on Redmi Turbo 4 Pro with Android 16 / API 36.

[ADT repository](https://github.com/soobujmiah/adt) · [Real-device build validation](https://github.com/soobujmiah/adt/blob/main/docs/REAL_DEVICE_BUILD_VALIDATION.md)

## Engineering method

<div align="center">

**DISCOVER → MODEL → IMPLEMENT → TEST → MEASURE → REFINE**

</div>

I prefer small, reviewable changes and explicit technical boundaries. I distinguish source implementation from automated test results, CI evidence and real-device validation. Experimental or unverified capabilities are labelled as such.

### Toolbox

<div align="center">

**Languages & frameworks**

<img src="https://skillicons.dev/icons?i=kotlin,dart,flutter,cpp,python,bash" alt="Kotlin, Dart, Flutter, C++, Python and Bash" height="42"/>

**Platforms & systems**

<img src="https://skillicons.dev/icons?i=android,linux,debian,git,github,sqlite" alt="Android, Linux, Debian, Git, GitHub and SQLite" height="42"/>

</div>

Additional areas: Vulkan, Termux, llama.cpp, GitHub Actions, native Android tooling and ARM64 runtime diagnostics.

---

## Activity / public signals

<div align="center">

<img src="https://github-readme-activity-graph.vercel.app/graph?username=soobujmiah&bg_color=111a18&color=d5ded7&line=f08a4b&point=f3f0e8&area=true&area_color=26332d&hide_border=true" width="100%" alt="GitHub contribution activity graph"/>

<img src="https://ghchart.rshah.org/f08a4b/soobujmiah" width="100%" alt="GitHub contribution calendar"/>

</div>

<sub>Activity graphics are generated by third-party services and may be delayed or unavailable. They are signals of public activity, not a measure of engineering quality.</sub>

## Contact

For practical collaboration around Android, local AI, Linux tooling or business software:

<div align="center">

<a href="https://github.com/soobujmiah"><img src="https://cdn.simpleicons.org/github/d5ded7" width="28" height="28" alt="GitHub"/></a> &nbsp;
<a href="https://linkedin.com/in/soobujmiah"><img src="https://cdn.simpleicons.org/linkedin/d5ded7" width="28" height="28" alt="LinkedIn"/></a> &nbsp;
<a href="https://x.com/soobujmiah"><img src="https://cdn.simpleicons.org/x/d5ded7" width="28" height="28" alt="X"/></a> &nbsp;
<a href="https://instagram.com/soobujmiah"><img src="https://cdn.simpleicons.org/instagram/d5ded7" width="28" height="28" alt="Instagram"/></a> &nbsp;
<a href="https://threads.net/@soobujmiah"><img src="https://cdn.simpleicons.org/threads/d5ded7" width="28" height="28" alt="Threads"/></a> &nbsp;
<a href="https://facebook.com/soobujmiah"><img src="https://cdn.simpleicons.org/facebook/d5ded7" width="28" height="28" alt="Facebook"/></a> &nbsp;
<a href="https://youtube.com/@soobujmiah"><img src="https://cdn.simpleicons.org/youtube/d5ded7" width="28" height="28" alt="YouTube"/></a> &nbsp;
<a href="https://t.me/soobujmiah"><img src="https://cdn.simpleicons.org/telegram/d5ded7" width="28" height="28" alt="Telegram"/></a> &nbsp;
<a href="https://wa.me/8801617040846"><img src="https://cdn.simpleicons.org/whatsapp/d5ded7" width="28" height="28" alt="WhatsApp"/></a> &nbsp;
<a href="https://dev.to/soobujmiah"><img src="https://cdn.simpleicons.org/devdotto/d5ded7" width="28" height="28" alt="DEV"/></a> &nbsp;
<a href="https://medium.com/@soobujmiah"><img src="https://cdn.simpleicons.org/medium/d5ded7" width="28" height="28" alt="Medium"/></a> &nbsp;
<a href="https://hashnode.com/@soobujmiah"><img src="https://cdn.simpleicons.org/hashnode/d5ded7" width="28" height="28" alt="Hashnode"/></a> &nbsp;
<a href="https://stackoverflow.com/users/33137111/soobujmiah"><img src="https://cdn.simpleicons.org/stackoverflow/d5ded7" width="28" height="28" alt="Stack Overflow"/></a> &nbsp;
<a href="https://huggingface.co/soobujmiah"><img src="https://cdn.simpleicons.org/huggingface/d5ded7" width="28" height="28" alt="Hugging Face"/></a> &nbsp;
<a href="https://about.me/soobujmiah"><img src="https://cdn.simpleicons.org/aboutdotme/d5ded7" width="28" height="28" alt="About.me"/></a> &nbsp;
<a href="https://peerlist.io/soobujmiah"><img src="https://cdn.simpleicons.org/peerlist/d5ded7" width="28" height="28" alt="Peerlist"/></a> &nbsp;
<a href="https://soobujmiah.wordpress.com/"><img src="https://cdn.simpleicons.org/wordpress/d5ded7" width="28" height="28" alt="WordPress"/></a> &nbsp;
<a href="https://www.producthunt.com/@soobujmiah"><img src="https://cdn.simpleicons.org/producthunt/d5ded7" width="28" height="28" alt="Product Hunt"/></a> &nbsp;
<a href="https://buymeacoffee.com/soobujmiah"><img src="https://cdn.simpleicons.org/buymeacoffee/d5ded7" width="28" height="28" alt="Buy Me a Coffee"/></a> &nbsp;
<a href="https://www.patreon.com/soobujmiah"><img src="https://cdn.simpleicons.org/patreon/d5ded7" width="28" height="28" alt="Patreon"/></a> &nbsp;
<a href="https://gravatar.com/soobujmiah"><img src="https://cdn.simpleicons.org/gravatar/d5ded7" width="28" height="28" alt="Gravatar"/></a>

**[Portfolio](https://soobujmiah.github.io)** · [Email](mailto:soobujmiah@gmail.com) · [WhatsApp](https://wa.me/8801617040846)

</div>

---

<sub>FIELD MANUAL 001 / CURIOUS BY NATURE. PRACTICAL BY DESIGN.</sub>
