# Awesome Misfit Machines

An independent catalog of tools for building software, checking AI systems and running internet radio.

[Browse all 145 projects by topic](INDEX.md) · [Open structured data](catalog.json) · [Save the HTML catalog](index.html) and open it locally

Studio marks projects from chernistry or sipyourdrink-ltd. Picks have a documented starting point, license and build or test evidence. We reviewed documentation without running these projects. Check licenses and compatibility for your use.

## What survives when a workflow stops halfway?

**Documented** · [Dex](https://github.com/superdurable/dex/blob/17518636c4b8d360d5f44c616f03bc79c1db9a57/README.md#no-replay) — Dex stores each completed step’s result so the workflow can pick up at the next step. The key question is when that result reaches storage. [Core license: Sustainable Use 1.0. Source available for reference here.](https://github.com/superdurable/dex/blob/17518636c4b8d360d5f44c616f03bc79c1db9a57/LICENSE)

**Lab** · [Bernstein #8372 · Studio](https://github.com/sipyourdrink-ltd/bernstein/pull/8372) — A fast task appended a line while a slower task was still running. After an interruption and restart, the line appeared twice. Lakshaya Sharma proposed saving each task as it finishes. Chirag Honnyal confirmed the interruption test passed and flagged a remaining risk when a parallel task raises an exception. The PR was open at review time. [Review by Chirag Honnyal](https://github.com/sipyourdrink-ltd/bernstein/pull/8372#pullrequestreview-6402760357)

Try this on a disposable workflow. Stop it after the first write, resume it and count the lines. A checkpoint written after a side effect can still leave a window for duplicates.

Documented means the project describes the behavior. Tried requires our own run with a revision, platform and result. Lab marks an experiment or proposal. We have not run these projects. License terms are listed separately.

## Test a browser flow

- **Documented** · [microsoft/playwright](https://github.com/microsoft/playwright) — Replay a checkout across Chromium, Firefox and WebKit with one test API. Install the matching browser binaries first. [Guide](https://github.com/microsoft/playwright/tree/e9e9edc4517c0c26113861c59b1a0708f7998671#readme) · [Workflows](https://github.com/microsoft/playwright/tree/e9e9edc4517c0c26113861c59b1a0708f7998671/.github/workflows) · Apache-2.0

## Prepare a search corpus

- **Documented** · [sharkdp/fd](https://github.com/sharkdp/fd) — Collect files by extension before indexing. Hidden and ignored files are skipped by default. [Guide](https://github.com/sharkdp/fd/tree/d5e53849ce96ee1dd8a9a8daa50942bc820d7811#readme) · [Workflows](https://github.com/sharkdp/fd/tree/d5e53849ce96ee1dd8a9a8daa50942bc820d7811/.github/workflows) · Apache-2.0

- **Documented** · [docling-project/docling](https://github.com/docling-project/docling) — Convert a PDF to Markdown from the CLI to inspect reading order before indexing. Use Python 3.10 or newer. [Guide](https://github.com/docling-project/docling/tree/c56ff39f95bf10d698fb8d134d70cff0542171a7#readme) · [Workflows](https://github.com/docling-project/docling/tree/c56ff39f95bf10d698fb8d134d70cff0542171a7/.github/workflows) · MIT

- **Documented** · [chernistry/trilingual-retrieval-bench](https://github.com/chernistry/trilingual-retrieval-bench) · Studio — Check Russian, Hebrew and English queries against known answers. Python 3 validates the fixtures, but scoring requires a separate retrieval engine. [Guide](https://github.com/chernistry/trilingual-retrieval-bench/tree/682a4e374622796975feea1ae01ba8f88f34fee1#readme) · [Workflows](https://github.com/chernistry/trilingual-retrieval-bench/tree/682a4e374622796975feea1ae01ba8f88f34fee1/.github/workflows) · Apache-2.0

## Review an agent run

- **Documented** · [sipyourdrink-ltd/bernstein](https://github.com/sipyourdrink-ltd/bernstein) · Studio — Verify a signed receipt after an agent run with the CLI demo. A valid receipt alone cannot establish that the answer was correct. [Guide](https://github.com/sipyourdrink-ltd/bernstein/tree/ba4d6b53bd54ffe3c85a31ab7456a5ad54a4f781#readme) · [Workflows](https://github.com/sipyourdrink-ltd/bernstein/tree/ba4d6b53bd54ffe3c85a31ab7456a5ad54a4f781/.github/workflows) · Apache-2.0

## Run a radio station

- **Documented** · [sipyourdrink-ltd/patefona](https://github.com/sipyourdrink-ltd/patefona) · Studio — Generate a schedule from five fixture tracks using standard Python. This offline check exercises scheduling only. [Guide](https://github.com/sipyourdrink-ltd/patefona/tree/f4f7b58b0d771cce29e906d9ad3d7333307a293c#readme) · [Workflows](https://github.com/sipyourdrink-ltd/patefona/tree/f4f7b58b0d771cce29e906d9ad3d7333307a293c/.github/workflows) · Apache-2.0

- **Documented** · [AzuraCast/AzuraCast](https://github.com/AzuraCast/AzuraCast) — Try station management in a live web demo before budgeting for a self-hosted installation. The demo cannot measure your server capacity. [Guide](https://github.com/AzuraCast/AzuraCast/tree/9c93f17790295af90f5941c8b793aac50205858f#readme) · [Workflows](https://github.com/AzuraCast/AzuraCast/tree/9c93f17790295af90f5941c8b793aac50205858f/.github/workflows) · AGPL-3.0

- **Documented** · [savonet/liquidsoap](https://github.com/savonet/liquidsoap) — Compose stream transformations in a script when a preset falls short. Choose a binary for your operating system and check the available operators. [Guide](https://github.com/savonet/liquidsoap/tree/3d4b138b5a7ad8a7960ef7219305976b628d8ea1#readme) · [Workflows](https://github.com/savonet/liquidsoap/tree/3d4b138b5a7ad8a7960ef7219305976b628d8ea1/.github/workflows) · GPL-2.0

- **Documented** · [dtcooper/tomato](https://github.com/dtcooper/tomato) — Test playout at an event with intermittent connectivity. The desktop client supports interruptions and still needs a Django server for setup. [Guide](https://github.com/dtcooper/tomato/tree/bebe9a28d7156f8e020c24708c2e0f00bdaae72d#readme) · [Workflows](https://github.com/dtcooper/tomato/tree/bebe9a28d7156f8e020c24708c2e0f00bdaae72d/.github/workflows) · MIT

## Monitor a service

- **Documented** · [louislam/uptime-kuma](https://github.com/louislam/uptime-kuma) — Set an HTTP monitor with a notification channel using Docker Compose. A successful response alone cannot verify a checkout. [Guide](https://github.com/louislam/uptime-kuma/tree/40e3957cdcfda5ae4e32750d8f723bfa664123d3#readme) · [Workflows](https://github.com/louislam/uptime-kuma/tree/40e3957cdcfda5ae4e32750d8f723bfa664123d3/.github/workflows) · MIT

## Record a terminal demo

- **Documented** · [charmbracelet/vhs](https://github.com/charmbracelet/vhs) — Render a repeatable CLI walkthrough from a tape file. The renderer needs FFmpeg on the executable path. [Guide](https://github.com/charmbracelet/vhs/tree/7952ba1889d6a4349a1e70f4d5c2d00d731dad7a#readme) · [Workflows](https://github.com/charmbracelet/vhs/tree/7952ba1889d6a4349a1e70f4d5c2d00d731dad7a/.github/workflows) · MIT

## Experimental

- **Lab** · [dehy/heron-broadcaster](https://github.com/dehy/heron-broadcaster) — Experiment with weekly music rotations and crossfades on Linux using Docker Compose. The maintainers describe it as early development. [Guide](https://github.com/dehy/heron-broadcaster/tree/441786b3bbd7d79a2129448d87af6778d95e5ed7#readme) · [Workflows](https://github.com/dehy/heron-broadcaster/tree/441786b3bbd7d79a2129448d87af6778d95e5ed7/.github/workflows) · AGPL-3.0
