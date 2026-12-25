<h1>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/catalog-dark.svg">
  <img src="assets/catalog.svg" width="100%" alt="Awesome Misfit Machines">
</picture>
</h1>

**[Open the live catalog on GitHub Pages](https://sipyourdrink-ltd.github.io/awesome-misfit-machines/)**

An independent field guide from **Sip Your Drink** for people who build software, check AI systems and run internet radio. Choose a task to compare projects. **Studio** marks work by chernistry or sipyourdrink-ltd.

[Browse the editorial snapshot (145 projects)](INDEX.md) · [Save the offline snapshot](https://github.com/sipyourdrink-ltd/awesome-misfit-machines/raw/refs/heads/main/index.html) · [Live catalog data](https://sipyourdrink-ltd.github.io/awesome-misfit-machines/catalog.json) · [Snapshot data](catalog.json)

The live catalog refreshes daily from the public stars of `chernistry` and eligible public repositories owned by `chernistry` or `sipyourdrink-ltd`. Automatic additions are grouped by topic, identified as metadata-only and available through the **Automatic additions** filter. The checked-in editorial snapshot, front-page picks and evidence notes remain under editorial review. The live page and its JSON data reflect the most recent successful refresh.

Read the [workflow recovery case](#what-survives-when-a-workflow-stops-halfway) or jump to the [12 field notes](#field-notes) for starting requirements and limitations.

## Find a project

[Build and test software](#build-and-test-software) · [Find and check data](#find-and-check-data) · [Connect tools to agents](#connect-tools-to-agents) · [Review agent actions](#review-agent-actions) · [Run and compare models](#run-and-compare-models) · [Operate services](#operate-services) · [Make radio and explore recordings](#make-radio-and-explore-recordings) · [Organize work and find people](#organize-work-and-find-people)

### Build and test software

| Project | Use it to |
| --- | --- |
| [playwright](https://github.com/microsoft/playwright) | Run the same browser test against Chromium, Firefox and WebKit. |
| [vhs](https://github.com/charmbracelet/vhs) | Turn a scripted terminal session into a replayable visual walkthrough. |
| [spec-kit](https://github.com/github/spec-kit) | Write a specification to guide and review a software implementation. |
| [tauri](https://github.com/tauri-apps/tauri) | Package a web frontend as a desktop or mobile application. |
| [claude-code](https://github.com/anthropics/claude-code) | Ask a terminal agent to explain or edit files in the current repository. |
| [pi](https://github.com/earendil-works/pi) | Adapt a coding agent with custom extensions, prompts and tools. |
| [dmux](https://github.com/standardagents/dmux) | Organize coding agent sessions around separate Git worktrees. |
| [threeui](https://github.com/MengTo/threeui) | Inspect interactive UI components and their community source code. |

### Find and check data

| Project | Use it to |
| --- | --- |
| [docling](https://github.com/docling-project/docling) | Convert a PDF to Markdown and inspect the reading order before indexing. |
| [trilingual-retrieval-bench](https://github.com/chernistry/trilingual-retrieval-bench) · Studio | Check retrieval results against known answers in Hebrew, Russian and English. |
| [andantino-community](https://github.com/sipyourdrink-ltd/andantino-community) · Studio | Find an exact quote offline in local PDFs and open the source on an Apple Silicon Mac. |
| [markitdown](https://github.com/microsoft/markitdown) | Convert office files and other documents into Markdown for inspection. |
| [cellgraph](https://github.com/Max070/cellgraph) | Trace spreadsheet formula dependencies before changing an input cell. |
| [statcheck-web](https://github.com/MicheleNuijten/statcheck-web) | Check whether the p-values in a paper agree with its reported test statistics. |
| [coactivity](https://github.com/chernistry/coactivity) · Studio | Measure how closely two activity time series move together. |
| [milvus](https://github.com/milvus-io/milvus) | Index vectors and retrieve nearest neighbors for a search application. |
| [fd](https://github.com/sharkdp/fd) | Find files by extension or path before assembling a corpus. |

### Connect tools to agents

| Project | Use it to |
| --- | --- |
| [servers](https://github.com/modelcontextprotocol/servers) | Study the reference servers when connecting a new tool through MCP. |
| [fastmcp](https://github.com/PrefectHQ/fastmcp) | Build an MCP server or client in Python. |
| [context7](https://github.com/upstash/context7) | Look up current library documentation while working with a coding agent. |
| [flowlite-mcp-bridge](https://github.com/kobomarun/flowlite-mcp-bridge) | Expose an existing FlowLite workflow as an MCP tool. |
| [awesome-mcp-servers](https://github.com/TensorBlock/awesome-mcp-servers) | Inspect server profiles and configuration previews before connecting an MCP tool. |
| [yople](https://github.com/sipyourdrink-ltd/yople) · Studio | Assign responsibilities and review work shared by people and agents. |

### Review agent actions

| Project | Use it to |
| --- | --- |
| [bernstein](https://github.com/sipyourdrink-ltd/bernstein) · Studio | Apply rules to an agent run and inspect the resulting receipt. |
| [trace-spec](https://github.com/agentrust-io/trace-spec) | Look up the TRACE specification when designing evidence for an agent run. |
| [agent-safehouse](https://github.com/eugene1g/agent-safehouse) | Restrict which files a coding agent can read or modify on macOS. |
| [agent-passport-system](https://github.com/agent-passport-system/agent-passport-system) | Define which actions an agent may take on someone else's behalf. |
| [ws1-supply-chain](https://github.com/cosai-oasis/ws1-supply-chain) | Review CoSAI's work on the software supply chain for AI systems. |
| [ws4-secure-design-agentic-systems](https://github.com/cosai-oasis/ws4-secure-design-agentic-systems) | Consult design patterns for securing applications that delegate tasks to agents. |
| [bernstein-mcp](https://github.com/sipyourdrink-ltd/bernstein-mcp) · Studio | Check a Bernstein run receipt using an MCP endpoint. |
| [agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors) | Compare receipt implementations against shared conformance examples. |

### Run and compare models

| Project | Use it to |
| --- | --- |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | Run a language model locally through a C or C++ inference engine. |
| [vllm](https://github.com/vllm-project/vllm) | Serve language models through a dedicated inference engine. |
| [transformers](https://github.com/huggingface/transformers) | Load model definitions for text, vision or audio tasks in Python. |
| [litellm](https://github.com/BerriAI/litellm) | Call different model providers through a common API and track request costs. |
| [mlflow](https://github.com/mlflow/mlflow) | Record model experiments and compare evaluation results across runs. |
| [langfuse](https://github.com/langfuse/langfuse) | Trace a model interaction and evaluate changes to the prompt or application. |
| [open-webui](https://github.com/open-webui/open-webui) | Give local or hosted models a shared web chat interface. |

### Operate services

| Project | Use it to |
| --- | --- |
| [uptime-kuma](https://github.com/louislam/uptime-kuma) | Monitor an HTTP endpoint and choose where to send downtime notifications. |
| [signoz](https://github.com/SigNoz/signoz) | Correlate application traces, metrics and logs collected through OpenTelemetry. |
| [dex](https://github.com/superdurable/dex) | Study how a workflow resumes after a completed step has been recorded. |
| [pg-workflows](https://github.com/SokratisVidros/pg-workflows) | Save TypeScript workflow steps in Postgres so a retry skips completed work. |
| [vector](https://github.com/vectordotdev/vector) | Collect, transform and route logs and other observability events. |
| [caddy](https://github.com/caddyserver/caddy) | Serve a website over HTTPS with automatic certificate management. |
| [terraform](https://github.com/hashicorp/terraform) | Describe infrastructure changes in configuration and inspect the plan before applying it. |
| [infisical](https://github.com/Infisical/infisical) | Manage application credentials and certificates across environments. |

### Make radio and explore recordings

| Project | Use it to |
| --- | --- |
| [patefona](https://github.com/sipyourdrink-ltd/patefona) · Studio | Generate a broadcast schedule from five sample tracks before setting up a stream. |
| [AzuraCast](https://github.com/AzuraCast/AzuraCast) | Explore a station's scheduling and management interface in a web demo. |
| [liquidsoap](https://github.com/savonet/liquidsoap) | Script how audio sources are selected and transformed into a broadcast stream. |
| [tomato](https://github.com/dtcooper/tomato) | Play scheduled spots at an event where the desktop client may lose connectivity. |
| [shortwave-atlas](https://github.com/juantoledo/shortwave-atlas) | Tune a supported shortwave radio and locate the transmitter on a map. |
| [RecordCheck78](https://github.com/dzoey/RecordCheck78) | Check whether a 78 rpm record is already represented in the Internet Archive. |
| [ntsc-rs](https://github.com/ntsc-rs/ntsc-rs) | Apply analog tape artifacts to digital footage in a video editor. |
| [mopidy-internetarchive](https://github.com/tkem/mopidy-internetarchive) | Play recordings from the Internet Archive in Mopidy. |
| [heron-broadcaster](https://github.com/dehy/heron-broadcaster) | Try clock-based music rotations and crossfades on a Linux broadcast host. |

### Organize work and find people

| Project | Use it to |
| --- | --- |
| [hireex](https://github.com/sipyourdrink-ltd/hireex) · Studio | Compare a job opening with a CV and track an application locally. |
| [regularcv](https://github.com/sipyourdrink-ltd/regularcv) · Studio | Build a CV in the browser and export it as a self-contained HTML file. |
| [tigra](https://github.com/chernistry/tigra) · Studio | Explore your own LinkedIn connections as a local interactive map. |
| [plane](https://github.com/makeplane/plane) | Organize issues, cycles and project work in a shared workspace. |
| [awesome-opensource-israel](https://github.com/lirantal/awesome-opensource-israel) | Discover open-source software and contributors in the Israeli developer community. |

## What survives when a workflow stops halfway?

**Documented** · [Dex](https://github.com/superdurable/dex/blob/17518636c4b8d360d5f44c616f03bc79c1db9a57/README.md#no-replay) — Dex stores each completed step’s result so the workflow can pick up at the next step. The key question is when that result reaches storage. [Core license: Sustainable Use 1.0. Source available for reference here.](https://github.com/superdurable/dex/blob/17518636c4b8d360d5f44c616f03bc79c1db9a57/LICENSE)

**Lab** · [Bernstein #8372 · Studio](https://github.com/sipyourdrink-ltd/bernstein/pull/8372) — A fast task appended a line while a slower task was still running. After an interruption and restart, the line appeared twice. Lakshaya Sharma proposed saving each task as it finishes. Chirag Honnyal confirmed the interruption test passed and flagged a remaining risk when a parallel task raises an exception. The PR was open at review time. [Review by Chirag Honnyal](https://github.com/sipyourdrink-ltd/bernstein/pull/8372#pullrequestreview-6402760357)

Try this on a disposable workflow. Stop it after the first write, resume it and count the lines. A checkpoint written after a side effect can still leave a window for duplicates.

Documented means the project describes the behavior. Tried requires our own run with a revision, platform and result. Lab marks an experiment or proposal. We have not run these projects. License terms are listed separately.

## Field notes

These entries link to the documentation and workflows at the revisions we reviewed. The notes identify a starting point, a dependency or a limit to check before adopting the tool.

**Documented** · [uptime-kuma](https://github.com/louislam/uptime-kuma) — Set an HTTP monitor with a notification channel using Docker Compose. A successful response alone cannot verify a checkout. [Guide](https://github.com/louislam/uptime-kuma/tree/40e3957cdcfda5ae4e32750d8f723bfa664123d3#readme) · [Workflows](https://github.com/louislam/uptime-kuma/tree/40e3957cdcfda5ae4e32750d8f723bfa664123d3/.github/workflows) · MIT

**Documented** · [trilingual-retrieval-bench](https://github.com/chernistry/trilingual-retrieval-bench) · Studio — Check Russian, Hebrew and English queries against known answers. Python 3 validates the fixtures, but scoring requires a separate retrieval engine. [Guide](https://github.com/chernistry/trilingual-retrieval-bench/tree/682a4e374622796975feea1ae01ba8f88f34fee1#readme) · [Workflows](https://github.com/chernistry/trilingual-retrieval-bench/tree/682a4e374622796975feea1ae01ba8f88f34fee1/.github/workflows) · Apache-2.0

**Documented** · [docling](https://github.com/docling-project/docling) — Convert a PDF to Markdown from the CLI to inspect reading order before indexing. Use Python 3.10 or newer. [Guide](https://github.com/docling-project/docling/tree/c56ff39f95bf10d698fb8d134d70cff0542171a7#readme) · [Workflows](https://github.com/docling-project/docling/tree/c56ff39f95bf10d698fb8d134d70cff0542171a7/.github/workflows) · MIT

**Documented** · [fd](https://github.com/sharkdp/fd) — Collect files by extension before indexing. Hidden and ignored files are skipped by default. [Guide](https://github.com/sharkdp/fd/tree/d5e53849ce96ee1dd8a9a8daa50942bc820d7811#readme) · [Workflows](https://github.com/sharkdp/fd/tree/d5e53849ce96ee1dd8a9a8daa50942bc820d7811/.github/workflows) · Apache-2.0

**Documented** · [vhs](https://github.com/charmbracelet/vhs) — Render a repeatable CLI walkthrough from a tape file. The renderer needs FFmpeg on the executable path. [Guide](https://github.com/charmbracelet/vhs/tree/7952ba1889d6a4349a1e70f4d5c2d00d731dad7a#readme) · [Workflows](https://github.com/charmbracelet/vhs/tree/7952ba1889d6a4349a1e70f4d5c2d00d731dad7a/.github/workflows) · MIT

**Documented** · [bernstein](https://github.com/sipyourdrink-ltd/bernstein) · Studio — Verify a signed receipt after an agent run with the CLI demo. A valid receipt alone cannot establish that the answer was correct. [Guide](https://github.com/sipyourdrink-ltd/bernstein/tree/ba4d6b53bd54ffe3c85a31ab7456a5ad54a4f781#readme) · [Workflows](https://github.com/sipyourdrink-ltd/bernstein/tree/ba4d6b53bd54ffe3c85a31ab7456a5ad54a4f781/.github/workflows) · Apache-2.0

**Documented** · [AzuraCast](https://github.com/AzuraCast/AzuraCast) — Try station management in a live web demo before budgeting for a self-hosted installation. The demo cannot measure your server capacity. [Guide](https://github.com/AzuraCast/AzuraCast/tree/9c93f17790295af90f5941c8b793aac50205858f#readme) · [Workflows](https://github.com/AzuraCast/AzuraCast/tree/9c93f17790295af90f5941c8b793aac50205858f/.github/workflows) · AGPL-3.0

**Lab** · [heron-broadcaster](https://github.com/dehy/heron-broadcaster) — Experiment with weekly music rotations and crossfades on Linux using Docker Compose. The maintainers describe it as early development. [Guide](https://github.com/dehy/heron-broadcaster/tree/441786b3bbd7d79a2129448d87af6778d95e5ed7#readme) · [Workflows](https://github.com/dehy/heron-broadcaster/tree/441786b3bbd7d79a2129448d87af6778d95e5ed7/.github/workflows) · AGPL-3.0

**Documented** · [tomato](https://github.com/dtcooper/tomato) — Test playout at an event with intermittent connectivity. The desktop client supports interruptions and still needs a Django server for setup. [Guide](https://github.com/dtcooper/tomato/tree/bebe9a28d7156f8e020c24708c2e0f00bdaae72d#readme) · [Workflows](https://github.com/dtcooper/tomato/tree/bebe9a28d7156f8e020c24708c2e0f00bdaae72d/.github/workflows) · MIT

**Documented** · [liquidsoap](https://github.com/savonet/liquidsoap) — Compose stream transformations in a script when a preset falls short. Choose a binary for your operating system and check the available operators. [Guide](https://github.com/savonet/liquidsoap/tree/3d4b138b5a7ad8a7960ef7219305976b628d8ea1#readme) · [Workflows](https://github.com/savonet/liquidsoap/tree/3d4b138b5a7ad8a7960ef7219305976b628d8ea1/.github/workflows) · GPL-2.0

**Documented** · [patefona](https://github.com/sipyourdrink-ltd/patefona) · Studio — Generate a schedule from five fixture tracks using standard Python. This offline check exercises scheduling only. [Guide](https://github.com/sipyourdrink-ltd/patefona/tree/f4f7b58b0d771cce29e906d9ad3d7333307a293c#readme) · [Workflows](https://github.com/sipyourdrink-ltd/patefona/tree/f4f7b58b0d771cce29e906d9ad3d7333307a293c/.github/workflows) · Apache-2.0

**Documented** · [playwright](https://github.com/microsoft/playwright) — Replay a checkout across Chromium, Firefox and WebKit with one test API. Install the matching browser binaries first. [Guide](https://github.com/microsoft/playwright/tree/e9e9edc4517c0c26113861c59b1a0708f7998671#readme) · [Workflows](https://github.com/microsoft/playwright/tree/e9e9edc4517c0c26113861c59b1a0708f7998671/.github/workflows) · Apache-2.0

## License and credits

Original editorial text and catalog curation are [CC-BY-4.0](LICENSES/CC-BY-4.0.txt); original tooling is [Apache-2.0](LICENSES/Apache-2.0.txt). The [scope](LICENSE) preserves third-party rights. Existing [artwork and font notices](assets/NOTICE.md) still apply; linked projects keep their own licenses.
