<div align="center">

<img src="./assets/profile-hero-glitch-aurora.svg" width="100%" alt="Sobuj Miah — glitch and aurora animated engineering identity"/>

<a href="#engineering-identity">◈ ENGINEERING IDENTITY</a> &nbsp; · &nbsp;
<a href="#projects-in-development">⌘ PROJECTS</a> &nbsp; · &nbsp;
<a href="#toolchain-compute">⚙ TOOLCHAIN</a> &nbsp; · &nbsp;
<a href="#engineering-method">⌁ METHOD</a> &nbsp; · &nbsp;
<a href="#activity-contributions">▦ ACTIVITY</a> &nbsp; · &nbsp;
<a href="#contact-collaboration">✉ CONTACT</a>

</div>

<a id="engineering-identity"></a>
<div align="center">
<img src="./assets/section-identity-v3.svg" width="100%" alt="Engineering identity — Android systems, local AI and ARM64 computing"/>
</div>

I’m an **Independent Software & AI Systems Engineer** building practical systems across **Android, local AI and ARM64 computing**.

My engineering focus is to make software useful under real constraints: **privacy-first design, offline capability, least-privilege access and evidence-backed reliability**.

<div align="center">

<a href="https://developer.android.com/"><img src="./icon-android.svg" width="88" height="88" alt="Android systems"/></a>
<a href="https://github.com/ggml-org/llama.cpp"><img src="./icon-llama.svg" width="88" height="88" alt="Local AI"/></a>
<a href="https://www.arm.com/architecture"><img src="./icon-linux.svg" width="88" height="88" alt="ARM64 and Linux computing"/></a>

</div>

**Engineering principles**

- **Privacy-first:** user data and capabilities stay within explicit boundaries.
- **Offline-capable:** core workflows should remain useful without constant connectivity.
- **Least privilege:** permissions are scoped, visible and user-controlled.
- **Evidence-led:** implementation, automated tests, CI and device validation are reported separately.

---

<a id="project-notes"></a>
<div align="center">

**PROJECT NOTES**

</div>

I work on a small set of connected engineering initiatives. Each has a distinct purpose, defined scope and explicit boundary between implemented, in-progress and planned capabilities.

<a id="projects-in-development"></a>
<div align="center">
<img src="./assets/section-projects-v3.svg" width="100%" alt="Projects in development — focused products and clear engineering scope"/>
</div>

<details>
<summary><strong>🟢 TERNUX</strong> — ARM64 Linux workspace on Android</summary>

A no-root Linux desktop and development workspace combining native Termux with managed PRoot environments.

- Debian and other Linux userlands; Xfce via Termux:X11.
- CLI, GTK/TUI utilities and local browser control.
- Turnip/Zink, VirGL and software-rendering paths vary by device.

**Boundary:** PRoot is a user-space environment, not a security boundary. Graphics support is device/configuration dependent.

[Repository](https://github.com/soobujmiah/ternux) · [Implementation status](https://github.com/soobujmiah/ternux/blob/main/docs/project/IMPLEMENTATION-STATUS.md) · [Benchmarks](https://github.com/soobujmiah/ternux/blob/main/docs/BENCHMARKS.md)

</details>

<details>
<summary><strong>🔷 DROIDNUX</strong> — Native Android computing and local AI</summary>

An offline-first Android environment for personal computing and local inference, within the standard Android app sandbox.

- Kotlin / Jetpack Compose, native terminal and app-private workspace.
- Scoped storage and permission-aware file access.
- CPU local-LLM inference; Vulkan compute is experimental.

**Feature catalog:** 39 verified · 4 in progress · 18 implemented but unverified · 150 not started (211 total).

Xeno design-system source has merged with CI passing. Emulator/physical-device visual acceptance, X7 owner acceptance and M1 security/reliability validation remain open.

[Repository](https://github.com/soobujmiah/droidnux) · [Roadmap](https://github.com/soobujmiah/droidnux/blob/main/docs/ROADMAP.md) · [Device evidence](https://github.com/soobujmiah/droidnux/blob/main/docs/testing/DEVICE_EVIDENCE_AND_TEST_REPORTS.md) · [Issues](https://github.com/soobujmiah/droidnux/issues)

</details>

<details>
<summary><strong>🟠 SONGJOG</strong> — Bengali-first business operations</summary>

An Android product for shops, services and institutions, beginning with an Owner Edition.

- Everyday business records and customer/transaction information.
- Practical owner controls and auditable corrections.
- Workflows designed for local business operations.

**Status boundary:** Foundation and Phase 1 are in progress. Multi-role, education, commerce and connected backend capabilities are planned.

[Repository](https://github.com/soobujmiah/songjog) · [Implementation plan](https://github.com/soobujmiah/songjog/blob/main/docs/implementation/MASTER_IMPLEMENTATION_PLAN.md) · [Issues](https://github.com/soobujmiah/songjog/issues)

</details>

<details>
<summary><strong>🟣 LAI</strong> — Local AI and automation runtime</summary>

A privacy-focused, Bangla-first Android runtime for offline models and user-controlled automation.

- GGUF model workflows and ARM64 llama.cpp CPU inference.
- Typed tool policies and explicit action confirmation.
- Accessibility and Shizuku-backed Android operations.

**Runtime boundary:** CPU is the supported inference backend. GPU/NPU acceleration is not claimed; newer-device behavior requires owner validation.

[Repository](https://github.com/soobujmiah/lai) · [Project state](https://github.com/soobujmiah/lai/blob/main/PROJECT_STATE.md) · [Issues](https://github.com/soobujmiah/lai/issues)

</details>

<details>
<summary><strong>⚙ ADT</strong> — Android Developer Toolchain</summary>

Native ARM64 Android SDK build-tools and platform-tools for Linux ARM64, including Termux and PRoot Debian.

The documented APK build, signing, ADB installation and runtime path has been validated on Redmi Turbo 4 Pro / Android 16 / API 36.

[Repository](https://github.com/soobujmiah/adt) · [Real-device build validation](https://github.com/soobujmiah/adt/blob/main/docs/REAL_DEVICE_BUILD_VALIDATION.md)

</details>

---

<a id="toolchain-compute"></a>
<div align="center">
<img src="./assets/section-toolchain-v3.svg" width="100%" alt="Toolchain and compute — languages, platforms and runtime technologies"/>
</div>

<div align="center">

**LANGUAGES & FRAMEWORKS**

<a href="https://kotlinlang.org/"><img src="./icon-kotlin.svg" width="76" alt="Kotlin"/></a>
<a href="https://dart.dev/"><img src="./icon-dart.svg" width="76" alt="Dart"/></a>
<a href="https://flutter.dev/"><img src="./icon-flutter.svg" width="76" alt="Flutter"/></a>
<a href="https://isocpp.org/"><img src="./icon-cpp.svg" width="76" alt="C++"/></a>
<a href="https://www.python.org/"><img src="./icon-python.svg" width="76" alt="Python"/></a>

**PLATFORMS & SYSTEMS**

<a href="https://developer.android.com/"><img src="./icon-android.svg" width="76" alt="Android"/></a>
<a href="https://www.linux.org/"><img src="./icon-linux.svg" width="76" alt="Linux"/></a>
<a href="https://www.arm.com/"><img src="./assets/icon-arm64.svg" width="76" alt="ARM64 computing"/></a>
<a href="https://github.com/termux/termux-app"><img src="./icon-termux.svg" width="76" alt="Termux"/></a>

**COMPUTE & AI TOOLING**

<a href="https://www.vulkan.org/"><img src="./icon-vulkan.svg" width="76" alt="Vulkan"/></a>
<a href="https://github.com/ggml-org/llama.cpp"><img src="./icon-llama.svg" width="76" alt="llama.cpp"/></a>
<a href="https://github.com/ggml-org/ggml"><img src="./icon-gguf.svg" width="76" alt="GGUF and GGML"/></a>
<a href="https://github.com/features/actions"><img src="./icon-actions.svg" width="76" alt="GitHub Actions"/></a>

</div>

---

<a id="engineering-method"></a>
<div align="center">
<img src="./assets/section-method-v3.svg" width="100%" alt="Engineering method — discover, design, build and verify"/>
</div>

<div align="center">

**01 — DISCOVER**  
Understand requirements, constraints and failure modes.

↓  

**02 — DESIGN**  
Define architecture, interfaces, security boundaries and acceptance criteria.

↓  

**03 — BUILD**  
Implement focused, reviewable changes.

↓  

**04 — VERIFY**  
Run tests, inspect CI evidence and validate on target devices where required.

</div>

I distinguish **implemented**, **tested**, **CI-passed** and **device-verified** states. Experimental capabilities are labelled honestly; security-sensitive actions remain explicit and permission-scoped.

---

<a id="activity-contributions"></a>
<div align="center">
<img src="./assets/section-activity-v3.svg" width="100%" alt="Activity and contributions — public development history"/>
</div>

<div align="center">

**CONTRIBUTION HISTORY**

<img src="https://github-readme-activity-graph.vercel.app/graph?username=soobujmiah&bg_color=081219&color=9bcfc0&line=42dfba&point=eafff8&area=true&area_color=123b36&hide_border=true" width="100%" alt="GitHub contribution activity graph"/>

**CONTRIBUTION CALENDAR**

<img src="https://ghchart.rshah.org/42dfba/soobujmiah" width="100%" alt="GitHub contribution calendar"/>

</div>

<sub>These are live third-party activity visualizations, subject to provider refresh and availability. They reflect public contribution history, not engineering quality. GitHub README cannot run JavaScript over these remote images; their data stays live, but cell-level animation is not controllable here.</sub>

---

<a id="contact-collaboration"></a>
<div align="center">
<img src="./assets/section-contact-v3.svg" width="100%" alt="Contact and collaboration — professional network and direct channels"/>

For collaboration around **Android systems, local AI, ARM64 tooling and practical software**:

<a href="https://github.com/soobujmiah"><img src="https://cdn.simpleicons.org/github/d5fff4" width="30" height="30" alt="GitHub"/></a> &nbsp;
<a href="https://linkedin.com/in/soobujmiah"><img src="./assets/icon-linkedin.svg" width="32" height="32" alt="LinkedIn"/></a> &nbsp;
<a href="https://x.com/soobujmiah"><img src="https://cdn.simpleicons.org/x/d5fff4" width="30" height="30" alt="X"/></a> &nbsp;
<a href="https://instagram.com/soobujmiah"><img src="https://cdn.simpleicons.org/instagram/d5fff4" width="30" height="30" alt="Instagram"/></a> &nbsp;
<a href="https://threads.net/@soobujmiah"><img src="https://cdn.simpleicons.org/threads/d5fff4" width="30" height="30" alt="Threads"/></a> &nbsp;
<a href="https://facebook.com/soobujmiah"><img src="https://cdn.simpleicons.org/facebook/d5fff4" width="30" height="30" alt="Facebook"/></a> &nbsp;
<a href="https://youtube.com/@soobujmiah"><img src="https://cdn.simpleicons.org/youtube/d5fff4" width="30" height="30" alt="YouTube"/></a> &nbsp;
<a href="https://t.me/soobujmiah"><img src="https://cdn.simpleicons.org/telegram/d5fff4" width="30" height="30" alt="Telegram"/></a> &nbsp;
<a href="https://wa.me/8801617040846"><img src="https://cdn.simpleicons.org/whatsapp/d5fff4" width="30" height="30" alt="WhatsApp"/></a> &nbsp;
<a href="https://dev.to/soobujmiah"><img src="https://cdn.simpleicons.org/devdotto/d5fff4" width="30" height="30" alt="DEV"/></a> &nbsp;
<a href="https://medium.com/@soobujmiah"><img src="https://cdn.simpleicons.org/medium/d5fff4" width="30" height="30" alt="Medium"/></a> &nbsp;
<a href="https://hashnode.com/@soobujmiah"><img src="https://cdn.simpleicons.org/hashnode/d5fff4" width="30" height="30" alt="Hashnode"/></a> &nbsp;
<a href="https://stackoverflow.com/users/33137111/soobujmiah"><img src="https://cdn.simpleicons.org/stackoverflow/d5fff4" width="30" height="30" alt="Stack Overflow"/></a> &nbsp;
<a href="https://huggingface.co/soobujmiah"><img src="https://cdn.simpleicons.org/huggingface/d5fff4" width="30" height="30" alt="Hugging Face"/></a> &nbsp;
<a href="https://about.me/soobujmiah"><img src="https://cdn.simpleicons.org/aboutdotme/d5fff4" width="30" height="30" alt="About.me"/></a> &nbsp;
<a href="https://peerlist.io/soobujmiah"><img src="https://cdn.simpleicons.org/peerlist/d5fff4" width="30" height="30" alt="Peerlist"/></a> &nbsp;
<a href="https://soobujmiah.wordpress.com/"><img src="https://cdn.simpleicons.org/wordpress/d5fff4" width="30" height="30" alt="WordPress"/></a> &nbsp;
<a href="https://www.producthunt.com/@soobujmiah"><img src="https://cdn.simpleicons.org/producthunt/d5fff4" width="30" height="30" alt="Product Hunt"/></a> &nbsp;
<a href="https://buymeacoffee.com/soobujmiah"><img src="https://cdn.simpleicons.org/buymeacoffee/d5fff4" width="30" height="30" alt="Buy Me a Coffee"/></a> &nbsp;
<a href="https://www.patreon.com/soobujmiah"><img src="https://cdn.simpleicons.org/patreon/d5fff4" width="30" height="30" alt="Patreon"/></a> &nbsp;
<a href="https://gravatar.com/soobujmiah"><img src="https://cdn.simpleicons.org/gravatar/d5fff4" width="30" height="30" alt="Gravatar"/></a>

**[Portfolio](https://soobujmiah.github.io)** · [Email](mailto:soobujmiah@gmail.com) · [WhatsApp](https://wa.me/8801617040846)

</div>

<div align="center">

<sub>SOFTWARE SYSTEMS · DEVICE ENGINEERING · LOCAL INTELLIGENCE</sub>

</div>
