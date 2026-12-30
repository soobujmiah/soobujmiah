<div align="center">

<img src="./assets/profile-banner.svg?v=14" alt="Sobuj Miah — Independent Software and AI Systems Engineer" width="100%" />

<p>
<a href="#engineering-focus"><img src="https://img.shields.io/badge/Explore-Engineering-10251a?style=for-the-badge&logo=github&logoColor=86efac" alt="Explore engineering"/></a>
<a href="#project-lab"><img src="https://img.shields.io/badge/Open-Project_Lab-10251a?style=for-the-badge&logo=probot&logoColor=86efac" alt="Open project lab"/></a>
<a href="#engineering-method"><img src="https://img.shields.io/badge/Review-Method-10251a?style=for-the-badge&logo=gitbook&logoColor=86efac" alt="Review engineering method"/></a>
<a href="https://soobujmiah.github.io"><img src="https://img.shields.io/badge/Visit-Portfolio-10251a?style=for-the-badge&logo=githubpages&logoColor=86efac" alt="Visit portfolio"/></a>
</p>

**Independent Software & AI Systems Engineer**

On-device AI · Android · ARM64 Linux · Native Tooling · Applied Software

<sub>Research → Architecture → Implementation → Qualification → Evidence</sub>

</div>

---

## Navigate this profile

| [Engineering focus](#engineering-focus) | [Project lab](#project-lab) | [Systems map](#systems-map) |
|:---:|:---:|:---:|
| [Engineering method](#engineering-method) | [Technology](#technology) | [Services & contact](#services--contact) |

I design and build practical software systems across native Android, ARM64 Linux, local AI and business operations. My work spans application architecture, device-level experimentation, native toolchains and evidence-led delivery.

**Engineering standard:** source implementation, automated test evidence, CI results, physical-device validation and experimental work are reported as distinct states. A feature is not called verified simply because its code exists or its build succeeds.

## Engineering focus

<img src="./assets/profile-capabilities.svg?v=13" alt="Four engineering domains: on-device intelligence, Android and ARM64 systems, software delivery, and practical digital services." width="100%" />

<details>
<summary><strong>01 · On-device intelligence</strong> — local inference, model/runtime evaluation and controlled automation</summary>

- Local LLM inference and offline model workflows.
- Runtime integration, quantization and performance evaluation.
- Bangla-first AI workflows, typed tools and explicit action policies.
- CPU, GPU and NPU paths are described only at the level supported by current evidence.

</details>

<details>
<summary><strong>02 · Android & ARM64 systems</strong> — native apps, Linux environments and device-level engineering</summary>

- Kotlin/Jetpack Compose, Android platform APIs and native integration.
- ARM64 Linux, Termux, PRoot, terminal environments and native toolchains.
- Graphics/runtime experiments, device diagnostics and hardware qualification.
- Scoped storage, least privilege and explicit permission boundaries.

</details>

<details>
<summary><strong>03 · Software engineering</strong> — architecture, integration and reproducible delivery</summary>

- Requirements, architecture, repository audits and implementation planning.
- CI pipelines, automated tests, build systems and release workflows.
- Debugging, performance measurement, security review and technical documentation.
- Evidence-based acceptance gates and regression-aware changes.

</details>

<details>
<summary><strong>04 · Practical digital services</strong> — software for people, institutions and businesses</summary>

- Android and web application development.
- Business workflows, operational tools and digital process improvement.
- Website engineering, deployment and technical support.
- Maintainable systems designed around real operational constraints.

</details>

## Project lab

The project lab is ordered by current engineering and product priority. Each project is an independent system with its own scope, repository and evidence boundary.

<div align="center">

<a href="https://github.com/soobujmiah/droidnux"><img src="https://img.shields.io/badge/01-DroidNux-123522?style=for-the-badge&logo=android&logoColor=86efac" alt="DroidNux"/></a>
<a href="https://github.com/soobujmiah/songjog"><img src="https://img.shields.io/badge/02-Songjog-123522?style=for-the-badge&logo=flutter&logoColor=86efac" alt="Songjog"/></a>
<a href="https://github.com/soobujmiah/ternux"><img src="https://img.shields.io/badge/03-Ternux-123522?style=for-the-badge&logo=linux&logoColor=86efac" alt="Ternux"/></a>
<a href="https://github.com/soobujmiah/lai"><img src="https://img.shields.io/badge/04-LAI-123522?style=for-the-badge&logo=ollama&logoColor=86efac" alt="LAI"/></a>
<a href="https://github.com/soobujmiah/adt"><img src="https://img.shields.io/badge/INFRA-ADT-123522?style=for-the-badge&logo=android&logoColor=86efac" alt="ADT"/></a>

</div>

### 01 / DroidNux — Native Android Computing

[![DroidNux CI](https://github.com/soobujmiah/droidnux/actions/workflows/android-ci.yml/badge.svg)](https://github.com/soobujmiah/droidnux/actions/workflows/android-ci.yml) [Repository](https://github.com/soobujmiah/droidnux) · [Roadmap](https://github.com/soobujmiah/droidnux/blob/main/docs/ROADMAP.md) · [Device evidence](https://github.com/soobujmiah/droidnux/blob/main/docs/testing/DEVICE_EVIDENCE_AND_TEST_REPORTS.md)

An offline-first Android personal-computing and local-AI platform inside the standard app sandbox—not a replacement operating system.

<details>
<summary><strong>Explore architecture, capabilities and current qualification boundary</strong></summary>

**Architecture & capabilities**
- Kotlin/Jetpack Compose, native terminal/PTY, app-private workspace and scoped file access.
- CPU local-LLM inference, embeddings, policy-controlled agent foundations and Vulkan compute experiments.
- Native Android workflows with explicit permission and execution boundaries.

**Evidence snapshot**
- Feature catalog: **211 IDs — 39 verified, 4 in progress, 18 implemented-unverified, 150 not started.**
- Counts represent scoped evidence, not qualification of the latest patch.
- Xeno design-system source merged with CI passing; emulator/physical-device visual acceptance and X7 owner acceptance remain open.
- M1 security/reliability validation is not complete.

**Project links:** [Source](https://github.com/soobujmiah/droidnux) · [Issues](https://github.com/soobujmiah/droidnux/issues) · [Actions](https://github.com/soobujmiah/droidnux/actions) · [Roadmap](https://github.com/soobujmiah/droidnux/blob/main/docs/ROADMAP.md)

</details>

### 02 / Songjog — Business Operations

[![Songjog CI](https://github.com/soobujmiah/songjog/actions/workflows/flutter-ci.yml/badge.svg)](https://github.com/soobujmiah/songjog/actions/workflows/flutter-ci.yml) [Repository](https://github.com/soobujmiah/songjog) · [Implementation plan](https://github.com/soobujmiah/songjog/blob/main/docs/implementation/MASTER_IMPLEMENTATION_PLAN.md)

A Bengali-first Android business and institution operations product, beginning with the Owner Edition for shops and service businesses.

<details>
<summary><strong>Explore product scope and delivery status</strong></summary>

- Fast daily entry, local financial records, customer documents and auditable corrections.
- Private cost/margin handling and adaptive workflows by business type.
- Foundation and Phase 1 work are in progress.
- Connected multi-role, education, commerce and backend capabilities remain planned—not shipped.

**Project links:** [Source](https://github.com/soobujmiah/songjog) · [Issues](https://github.com/soobujmiah/songjog/issues) · [Actions](https://github.com/soobujmiah/songjog/actions) · [Implementation plan](https://github.com/soobujmiah/songjog/blob/main/docs/implementation/MASTER_IMPLEMENTATION_PLAN.md)

</details>

### 03 / Ternux — ARM64 Linux Workstation

[![Ternux CI](https://github.com/soobujmiah/ternux/actions/workflows/ci.yml/badge.svg)](https://github.com/soobujmiah/ternux/actions/workflows/ci.yml) [Repository](https://github.com/soobujmiah/ternux) · [Implementation status](https://github.com/soobujmiah/ternux/blob/main/docs/project/IMPLEMENTATION-STATUS.md) · [Benchmarks](https://github.com/soobujmiah/ternux/blob/main/docs/BENCHMARKS.md)

A no-root Linux desktop and development workspace for ARM64 Android, using native Termux with managed PRoot guests.

<details>
<summary><strong>Explore environments and technical boundaries</strong></summary>

- Four maintained desktop profiles: Debian, Ubuntu, Kali Linux and Alpine; Xfce through Termux:X11.
- CLI, GTK manager, terminal UI and loopback browser control center share a typed operation catalog.
- Zink/Turnip, VirGL and software-rendering routes are device-dependent.
- PRoot is a user-space environment, not a security boundary; not every feature is qualified on every device.

**Project links:** [Source](https://github.com/soobujmiah/ternux) · [Issues](https://github.com/soobujmiah/ternux/issues) · [Actions](https://github.com/soobujmiah/ternux/actions) · [Implementation status](https://github.com/soobujmiah/ternux/blob/main/docs/project/IMPLEMENTATION-STATUS.md)

</details>

### 04 / LAI — Local AI & Automation Runtime

[![LAI CI](https://github.com/soobujmiah/lai/actions/workflows/android_build.yml/badge.svg)](https://github.com/soobujmiah/lai/actions/workflows/android_build.yml) [Repository](https://github.com/soobujmiah/lai) · [Project state](https://github.com/soobujmiah/lai/blob/main/PROJECT_STATE.md)

A privacy-focused, Bangla-first Android local-AI runtime with consent-driven automation.

<details>
<summary><strong>Explore runtime and supported inference scope</strong></summary>

- Offline GGUF model workflows and ARM64 llama.cpp CPU inference.
- Typed tool policies, explicit confirmation, Accessibility integration and Shizuku-backed operations.
- CPU is the supported inference backend.
- GPU/NPU acceleration is not claimed; current reply correctness and newer device behavior require owner validation.

**Project links:** [Source](https://github.com/soobujmiah/lai) · [Issues](https://github.com/soobujmiah/lai/issues) · [Actions](https://github.com/soobujmiah/lai/actions) · [Project state](https://github.com/soobujmiah/lai/blob/main/PROJECT_STATE.md)

</details>

### Supporting infrastructure / ADT

[![ADT release](https://img.shields.io/badge/ADT-release_v37.0.0-22c55e?style=flat-square)](https://github.com/soobujmiah/adt/releases) [Repository](https://github.com/soobujmiah/adt) · [Real-device validation](https://github.com/soobujmiah/adt/blob/main/docs/REAL_DEVICE_BUILD_VALIDATION.md)

Native ARM64 Android SDK build-tools and platform-tools for Linux ARM64, including Termux + PRoot Debian. The documented APK build, signing, ADB installation and runtime path was validated on a Redmi Turbo 4 Pro running Android 16/API 36. This is environment-specific evidence, not a universal compatibility claim.

## Systems map

<img src="./assets/project-ecosystem.svg?v=13" alt="Project ecosystem: DroidNux, Songjog, Ternux and LAI are independent products; ADT provides supporting ARM64 Android development infrastructure." width="100%" />

<details>
<summary><strong>How the systems relate</strong></summary>

- **DroidNux, Songjog, Ternux and LAI** are separate products with independent repositories and release boundaries.
- **ADT** provides supporting ARM64 Android development infrastructure; it is not the entirety of the toolchain.
- Shared engineering practices include architecture review, automated validation, device evidence, diagnostics and documentation.
- A shared workflow does not imply shared runtime dependencies or a single combined application.

</details>

## Engineering method

<blockquote>
<strong>Specify → Audit → Design → Implement → Build → Test → Measure → Diagnose → Document</strong>
</blockquote>

<details>
<summary><strong>Open the delivery and verification gates</strong></summary>

| Gate | Expected evidence |
|---|---|
| Scope | Requirements, constraints, acceptance criteria and explicit non-goals |
| Audit | Existing architecture, dependencies, policies, code paths and known risks |
| Implementation | Reviewable source changes with minimal unnecessary refactoring |
| Build | Reproducible build inputs and successful build output |
| Test | Automated tests, regression checks and recorded failures |
| Device qualification | Hardware/OS-specific behavior verified on the target environment |
| Release | Versioned artifacts, release notes and rollback considerations |
| Documentation | Updated technical records, limitations and remaining work |

CI success is not proof of physical-device behavior. Unsupported or unqualified paths remain clearly labelled.

</details>

## Engineering principles

- **Evidence over claims** — distinguish implementation, CI, device validation and experiments.
- **Privacy and local control** — offline-first workflows, scoped access and explicit data boundaries.
- **Least privilege** — no unnecessary root, broad storage access or unrestricted command execution.
- **Fail closed** — unsupported or unqualified paths remain unavailable rather than being presented as working.
- **Reproducibility** — traceable source, build inputs, tests, diagnostics and artifacts.
- **User consent** — consequential automation requires explicit authorization and auditable execution.

## Technology

<details>
<summary><strong>Languages & application development</strong></summary>

<p>
<img src="https://img.shields.io/badge/Kotlin-10251a?style=for-the-badge&logo=kotlin&logoColor=86efac" alt="Kotlin"/>
<img src="https://img.shields.io/badge/Dart-10251a?style=for-the-badge&logo=dart&logoColor=86efac" alt="Dart"/>
<img src="https://img.shields.io/badge/Flutter-10251a?style=for-the-badge&logo=flutter&logoColor=86efac" alt="Flutter"/>
<img src="https://img.shields.io/badge/C%2B%2B-10251a?style=for-the-badge&logo=cplusplus&logoColor=86efac" alt="C++"/>
<img src="https://img.shields.io/badge/Python-10251a?style=for-the-badge&logo=python&logoColor=86efac" alt="Python"/>
<img src="https://img.shields.io/badge/Bash-10251a?style=for-the-badge&logo=gnubash&logoColor=86efac" alt="Bash"/>
</p>

</details>

<details>
<summary><strong>Platforms, systems & runtimes</strong></summary>

<p>
<img src="https://img.shields.io/badge/Android-10251a?style=for-the-badge&logo=android&logoColor=86efac" alt="Android"/>
<img src="https://img.shields.io/badge/Linux-10251a?style=for-the-badge&logo=linux&logoColor=86efac" alt="Linux"/>
<img src="https://img.shields.io/badge/Termux-10251a?style=for-the-badge&logo=gnubash&logoColor=86efac" alt="Termux"/>
<img src="https://img.shields.io/badge/Debian-10251a?style=for-the-badge&logo=debian&logoColor=86efac" alt="Debian"/>
<img src="https://img.shields.io/badge/Vulkan-10251a?style=for-the-badge&logo=vulkan&logoColor=86efac" alt="Vulkan"/>
<img src="https://img.shields.io/badge/llama.cpp-10251a?style=for-the-badge&logo=cplusplus&logoColor=86efac" alt="llama.cpp"/>
</p>

</details>

<details>
<summary><strong>Build, data & delivery tooling</strong></summary>

<p>
<img src="https://img.shields.io/badge/Git-10251a?style=for-the-badge&logo=git&logoColor=86efac" alt="Git"/>
<img src="https://img.shields.io/badge/GitHub_Actions-10251a?style=for-the-badge&logo=githubactions&logoColor=86efac" alt="GitHub Actions"/>
<img src="https://img.shields.io/badge/CMake-10251a?style=for-the-badge&logo=cmake&logoColor=86efac" alt="CMake"/>
<img src="https://img.shields.io/badge/SQLite-10251a?style=for-the-badge&logo=sqlite&logoColor=86efac" alt="SQLite"/>
</p>

</details>

## Services & contact

**Services:** [Software development](https://soobujmiah.github.io/services/software-development/) · [Web development](https://soobujmiah.github.io/services/web-development/) · [Android support](https://soobujmiah.github.io/services/android-support/) · [Computer support](https://soobujmiah.github.io/services/computer-support/) · [Business technology](https://soobujmiah.github.io/services/business-technology/) · [All services](https://soobujmiah.github.io/services/)

<div align="center">

<a href="https://soobujmiah.github.io"><img src="https://img.shields.io/badge/Portfolio-Explore-10251a?style=for-the-badge&logo=githubpages&logoColor=86efac" alt="Portfolio"/></a>
<a href="https://linkedin.com/in/soobujmiah"><img src="https://img.shields.io/badge/LinkedIn-Connect-10251a?style=for-the-badge&logo=linkedin&logoColor=86efac" alt="LinkedIn"/></a>
<a href="https://huggingface.co/soobujmiah"><img src="https://img.shields.io/badge/Hugging_Face-Research-10251a?style=for-the-badge&logo=huggingface&logoColor=86efac" alt="Hugging Face"/></a>
<a href="https://peerlist.io/soobujmiah"><img src="https://img.shields.io/badge/Peerlist-Profile-10251a?style=for-the-badge&logo=peerlist&logoColor=86efac" alt="Peerlist"/></a>
<a href="https://dev.to/soobujmiah"><img src="https://img.shields.io/badge/DEV-Articles-10251a?style=for-the-badge&logo=devdotto&logoColor=86efac" alt="DEV"/></a>
<a href="https://medium.com/@soobujmiah"><img src="https://img.shields.io/badge/Medium-Writing-10251a?style=for-the-badge&logo=medium&logoColor=86efac" alt="Medium"/></a>
<a href="https://youtube.com/@soobujmiah"><img src="https://img.shields.io/badge/YouTube-Video-10251a?style=for-the-badge&logo=youtube&logoColor=86efac" alt="YouTube"/></a>
<a href="https://t.me/soobujmiah"><img src="https://img.shields.io/badge/Telegram-Contact-10251a?style=for-the-badge&logo=telegram&logoColor=86efac" alt="Telegram"/></a>
<a href="https://x.com/soobujmiah"><img src="https://img.shields.io/badge/X-Follow-10251a?style=for-the-badge&logo=x&logoColor=86efac" alt="X"/></a>

<sub>Independent engineering · Privacy-first systems · Evidence-led delivery</sub>

</div>
