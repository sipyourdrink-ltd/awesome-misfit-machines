# Contributing

Help readers find a useful starting point and understand its limits. Keep each pull request focused on one correction, catalog addition or rendering change. Check existing issues and pull requests before starting overlapping work.

## Curate with public evidence

- Explain the task a project helps with, its starting requirements and a concrete limitation. Link to the relevant public documentation at a commit or release tag, and record when you checked it.
- Use the [existing evidence labels](README.md#what-survives-when-a-workflow-stops-halfway): **Documented** describes an upstream claim; **Tried** requires your own recorded revision, platform, command and result; **Lab** marks an experiment or proposal. State skipped checks explicitly.
- Keep automatic, metadata-only additions distinct from reviewed editorial entries. A star, public repository or release tag does not establish installation success, production readiness or endorsement.
- Preserve the eligibility filters in [tools/refresh.py](tools/refresh.py). Keep private material and excluded entries out of submissions. Use invented examples in reports; remove credentials, personal data and private logs.

The checked-in editorial sources are [README.md](README.md), [INDEX.md](INDEX.md) and [catalog.json](catalog.json). Keep affected summaries and links consistent. The live catalog may include newer automatic additions; its [refresh workflow](.github/workflows/refresh-pages.yml) is separate from the editorial snapshot.

## Check a change

The repository's existing [catalog check](.github/workflows/catalog.yml) uses Python 3 and the standard library:

```sh
python3 -B -m unittest discover -s tests
```

For catalog or template changes, render a local preview into a new temporary directory:

```sh
preview_dir=$(mktemp -d)
python3 -B tools/render.py --catalog catalog.json --output "$preview_dir"
cp -R assets "$preview_dir/assets"
```

Open `index.html` in that directory and check the changed entry, search/filter behavior and both color schemes. These commands use the checked-in data; the public GitHub refresh is a separate network operation. Record which browser checks you actually performed.

Before submitting, run `git diff --check` and review the complete diff. Describe the reader-facing change, link its public evidence and list the checks you ran. A successful catalog test does not verify a linked project's runtime.

## Respect rights and people

Follow the [component licensing scope](LICENSE) and retain [artwork and font notices](assets/NOTICE.md). Original editorial material, tooling and third-party content have different terms. A catalog entry grants no new rights to a linked project's code, name, logo, illustration or recording. Use brief original summaries and attribute sources.

Discuss the work respectfully and make corrections easy to verify. Maintainers review editorial selection and publication; contributing a change does not publish it automatically.
