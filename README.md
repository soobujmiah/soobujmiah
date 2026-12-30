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

<div align="center">

## A little about my work

</div>

I’m an independent software and AI systems engineer focused on building useful, dependable technology. I work across product design, application architecture, native development, local inference and the tooling that connects them.

I’m especially interested in **on-device intelligence**, **privacy-first computing**, and making capable software work well on real devices—not just in a demo.

<div align="center">

| Product engineering | Systems exploration | Practical delivery |
|:---:|:---:|:---:|
| From idea to usable app | Runtime, hardware and Linux | Test, measure and improve |

</div>

<div align="center">

## Selected work

*Independent systems. Different purposes. One practical engineering mindset.*

</div>

<img src="./assets/work-01-ternux.svg" width="100%" alt="01 TERNUX — ARM64 Linux workstation"/>

**ARM64 Linux workstation · First project**

<p align="justify">A no-root Linux desktop and development workspace for ARM64 Android, combining native Termux with managed PRoot environments.</p>

- Debian, Ubuntu, Kali Linux and Alpine environments
- Xfce desktop through Termux:X11
- CLI, GTK manager, TUI and loopback browser control center
- Zink/Turnip, VirGL and software-rendering paths, depending on device support

<details>
<summary><strong>Explore Ternux architecture and boundaries</strong></summary>

PRoot provides a user-space environment; it is not a security boundary. Graphics and desktop capabilities vary by device and configuration.

**Project links:** [Repository](https://github.com/soobujmiah/ternux) · [Implementation status](https://github.com/soobujmiah/ternux/blob/main/docs/project/IMPLEMENTATION-STATUS.md) · [Benchmarks](https://github.com/soobujmiah/ternux/blob/main/docs/BENCHMARKS.md)

</details>

---

<img src="./assets/work-02-droidnux.svg" width="100%" alt="02 DROIDNUX — Native Android computing"/>

**Native Android computing · Second project**

<p align="justify">An offline-first Android environment for personal computing and local AI, built within the standard Android app sandbox.</p>

- Kotlin and Jetpack Compose application
- Native terminal/PTY and app-private workspace
- Scoped storage and permission-aware file access
- CPU local-LLM inference, embeddings and controlled agent foundations
- Vulkan compute experiments; GPU/NPU acceleration is not presented as generally supported

<details>
<summary><strong>Explore DroidNux architecture and evidence</strong></summary>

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

---

<img src="./assets/work-03-songjog.svg" width="100%" alt="03 SONGJOG — Bengali-first business operations"/>

**Business operations · Third project**

<p align="justify">A Bengali-first Android product for shops, services and institutions, starting with an Owner Edition designed around everyday business operations.</p>

- Daily business workflows and record keeping
- Customer and transaction information
- Auditable corrections and practical owner controls
- Workflows adaptable to different business types

<details>
<summary><strong>Explore Songjog product scope</strong></summary>

Foundation and Phase 1 are in progress. Connected multi-role, education, commerce and backend capabilities are planned—not represented as shipped.

**Project links:** [Repository](https://github.com/soobujmiah/songjog) · [Implementation plan](https://github.com/soobujmiah/songjog/blob/main/docs/implementation/MASTER_IMPLEMENTATION_PLAN.md) · [Issues](https://github.com/soobujmiah/songjog/issues)

</details>

---

<img src="./assets/work-04-lai.svg" width="100%" alt="04 LAI — Local AI and automation runtime"/>

**Local AI and automation runtime · Fourth project**

<p align="justify">A privacy-focused, Bangla-first Android runtime for offline models and user-controlled automation.</p>

- Offline GGUF model workflows
- ARM64 llama.cpp CPU inference
- Typed tool policies and explicit confirmation
- Accessibility and Shizuku-backed Android operations

<details>
<summary><strong>Explore LAI runtime scope</strong></summary>

CPU is the supported inference backend. GPU/NPU acceleration is not claimed. Reply correctness and behavior on newer devices require owner validation.

**Project links:** [Repository](https://github.com/soobujmiah/lai) · [Project state](https://github.com/soobujmiah/lai/blob/main/PROJECT_STATE.md) · [Issues](https://github.com/soobujmiah/lai/issues)

</details>

<div align="center">

### 🧰 Supporting toolchain

<img src="./assets/supporting-adt.svg" width="100%" alt="ADT — ARM64 Android Developer Toolchain"/>

**ADT · Android Developer Toolchain**

</div>

<p align="justify">Native ARM64 Android SDK build-tools and platform-tools for Linux ARM64, including Termux and PRoot Debian. The documented APK build, signing, ADB installation and runtime path has been validated on Redmi Turbo 4 Pro with Android 16 / API 36.</p>

<div align="center">

[Explore ADT repository](https://github.com/soobujmiah/adt) · [Real-device validation](https://github.com/soobujmiah/adt/blob/main/docs/REAL_DEVICE_BUILD_VALIDATION.md)

</div>

---

<div align="center">

## What I do

</div>

| Focus | Work |
|---|---|
| Android engineering | Native Android apps, Kotlin, Jetpack Compose and platform integration |
| Local AI | On-device inference, GGUF, llama.cpp, quantization and runtime evaluation |
| Linux & tooling | ARM64 Linux, Termux, PRoot, build tools and developer environments |
| Product engineering | Requirements, architecture, implementation and iteration |
| Quality & reliability | Repository audits, automated tests, diagnostics and device qualification |
| Web & digital services | Websites, deployment, maintenance and business workflows |

<div align="center">

## Toolbox

</div>

<div align="center">

<div align="center">

**Languages & frameworks**

<img src="https://skillicons.dev/icons?i=kotlin,dart,flutter,cpp,python,bash" alt="Kotlin, Dart, Flutter, C++, Python and Bash" height="48"/>

**Platforms & systems**

<img src="https://skillicons.dev/icons?i=android,linux,debian,git,github,cmake" alt="Android, Linux, Debian, Git, GitHub and CMake" height="48"/>

</div>

Additional areas: Vulkan, Termux, llama.cpp, SQLite, GitHub Actions, native Android tooling and ARM64 runtime diagnostics.

<div align="center">

## How I approach engineering

</div>

<div align="center">

**Understand → Design → Build → Test → Measure → Improve**

</div>

I prefer small, reviewable changes and clear technical boundaries. I distinguish source implementation from automated test results, CI evidence and real-device validation. If something is experimental or unverified, I label it that way.

My default priorities are privacy, offline capability, least privilege, maintainability and practical usefulness.

<div align="center">

## GitHub activity

</div>

<div align="center">

<div align="center">

<img src="https://github-readme-activity-graph.vercel.app/graph?username=soobujmiah&bg_color=071b13&color=9de7b5&line=35d07f&point=eafff0&area=true&area_color=14532d&hide_border=true" width="100%" alt="GitHub contribution activity graph in green"/>

<p><strong>Live contribution calendar</strong></p>

<img src="https://ghchart.rshah.org/35d07f/soobujmiah" width="100%" alt="Live GitHub contribution calendar in emerald green"/>

<p><img src="https://cdn.simpleicons.org/github/9de7b5" width="22" height="22" alt="GitHub"/> &nbsp; <strong>GitHub profile statistics</strong></p>

<img src="https://github-readme-stats.vercel.app/api?username=soobujmiah&show_icons=true&hide_border=true&bg_color=071b13&title_color=9de7b5&text_color=c7e8d1&icon_color=35d07f&ring_color=35d07f" height="165" alt="GitHub profile statistics"/>

</div>

<sub>Activity and statistics are generated by third-party services and may occasionally be unavailable or delayed.</sub>
<div align="center">

## Let’s connect

</div>

If you’re building something practical around Android, local AI, Linux tooling or business software, I’m open to meaningful collaboration.

<div align="center">

[<img src="https://cdn.simpleicons.org/github/9de7b5" width="20" height="20" alt="GitHub"/> GitHub](https://github.com/soobujmiah) &nbsp; · &nbsp; [<img src="https://cdn.simpleicons.org/linkedin/9de7b5" width="20" height="20" alt="LinkedIn"/> LinkedIn](https://linkedin.com/in/soobujmiah) &nbsp; · &nbsp; [<img src="https://cdn.simpleicons.org/x/9de7b5" width="20" height="20" alt="X"/> X](https://x.com/soobujmiah) &nbsp; · &nbsp; [<img src="https://cdn.simpleicons.org/instagram/9de7b5" width="20" height="20" alt="Instagram"/> Instagram](https://instagram.com/soobujmiah)

[<img src="https://cdn.simpleicons.org/threads/9de7b5" width="20" height="20" alt="Threads"/> Threads](https://threads.net/@soobujmiah) &nbsp; · &nbsp; [<img src="https://cdn.simpleicons.org/facebook/9de7b5" width="20" height="20" alt="Facebook"/> Facebook](https://facebook.com/soobujmiah) &nbsp; · &nbsp; [<img src="https://cdn.simpleicons.org/youtube/9de7b5" width="20" height="20" alt="YouTube"/> YouTube](https://youtube.com/@soobujmiah) &nbsp; · &nbsp; [<img src="https://cdn.simpleicons.org/telegram/9de7b5" width="20" height="20" alt="Telegram"/> Telegram](https://t.me/soobujmiah)

[<img src="https://cdn.simpleicons.org/whatsapp/9de7b5" width="20" height="20" alt="WhatsApp"/> WhatsApp](https://wa.me/8801617040846) &nbsp; · &nbsp; [<img src="https://cdn.simpleicons.org/devdotto/9de7b5" width="20" height="20" alt="DEV"/> DEV](https://dev.to/soobujmiah) &nbsp; · &nbsp; [<img src="https://cdn.simpleicons.org/medium/9de7b5" width="20" height="20" alt="Medium"/> Medium](https://medium.com/@soobujmiah) &nbsp; · &nbsp; [<img src="https://cdn.simpleicons.org/hashnode/9de7b5" width="20" height="20" alt="Hashnode"/> Hashnode](https://hashnode.com/@soobujmiah)

[<img src="https://cdn.simpleicons.org/stackoverflow/9de7b5" width="20" height="20" alt="Stack Overflow"/> Stack Overflow](https://stackoverflow.com/users/33137111/soobujmiah) &nbsp; · &nbsp; [<img src="https://cdn.simpleicons.org/huggingface/9de7b5" width="20" height="20" alt="Hugging Face"/> Hugging Face](https://huggingface.co/soobujmiah) &nbsp; · &nbsp; [<img src="https://cdn.simpleicons.org/aboutdotme/9de7b5" width="20" height="20" alt="About.me"/> About.me](https://about.me/soobujmiah) &nbsp; · &nbsp; [<img src="https://cdn.simpleicons.org/peerlist/9de7b5" width="20" height="20" alt="Peerlist"/> Peerlist](https://peerlist.io/soobujmiah)

[<img src="https://cdn.simpleicons.org/wordpress/9de7b5" width="20" height="20" alt="WordPress"/> WordPress](https://soobujmiah.wordpress.com/) &nbsp; · &nbsp; [<img src="https://cdn.simpleicons.org/producthunt/9de7b5" width="20" height="20" alt="Product Hunt"/> Product Hunt](https://www.producthunt.com/@soobujmiah) &nbsp; · &nbsp; [<img src="https://cdn.simpleicons.org/buymeacoffee/9de7b5" width="20" height="20" alt="Buy Me a Coffee"/> Buy Me a Coffee](https://buymeacoffee.com/soobujmiah) &nbsp; · &nbsp; [<img src="https://cdn.simpleicons.org/patreon/9de7b5" width="20" height="20" alt="Patreon"/> Patreon](https://www.patreon.com/soobujmiah)

[<img src="https://cdn.simpleicons.org/gravatar/9de7b5" width="20" height="20" alt="Gravatar"/> Gravatar](https://gravatar.com/soobujmiah)

</div>

**Also:** [Portfolio](https://soobujmiah.github.io) · [Email](mailto:soobujmiah@gmail.com) · [Phone / WhatsApp](tel:+8801617040846)

<sub>CURIOUS BY NATURE. PRACTICAL BY DESIGN.</sub>

</div>
