# Developer-Tool Primer Freshness Survey: Issue 932

Survey date: 7 December 2026. Repository baseline: `47cbd9aab269947a4673deb1cc722ad1f2becb5a`. Line references below are to that baseline. This is a risk-selected comparison against primary documentation and source, not a whole-primer audit. A date for a moving web page is the date accessed, not proof of when a change happened. No engines, shells, installations, pushes or Python multiprocessing scenarios were executed for this survey.

## Inventory and scope

| Primer | Version-sensitive inventory | Sample and applicable version |
| --- | --- | --- |
| `primer_containerization/primer_containerization.md` | Docker architecture, privilege and licensing 151–231; Podman rootless and Compose 233–322; image and Kubernetes tooling and security 341–921. | Compose command spelling at 211–213 and Podman Compose provider selection at 294, against Docker's standalone example at Compose 5.6.0 and the current Podman manual. |
| `primer_linux_git_workflows/primer_linux_git_workflows.md` | Shell and portability 81–195; Git integration and safe rewriting 237–265; worktree/reflog recovery 267–367; tool/image pinning and CI 369–489. | Force-with-lease expected-tip guidance 257–263 against Git's current push manual, which lists documentation through 2.56.1. |
| `primer_python_for_r_users/primer_python_for_r_users.md` | Python data-frame missingness 155–198; Python 3.10+ strict zip 340–363; Python 3.14 free threading 677 and multiprocessing 766–781; library/API examples and environment assumptions throughout. | Python 3.14 multiprocessing defaults at 766–781 against the Python 3.14.10 manual, including its 3.14.9 change. |
| `primer_ohmyzsh/primer_ohmyzsh.md` | Shell and framework setup 131–238; bundled plugin aliases and behaviour 240–518; themes and external dependencies 548–619; configuration and diagnostics 621–1025. | `gwip` and `gunwip` at 270–272 against the bundled Git plugin at upstream revision `2dee1cb94f5221de0bc13f4f3fa3680d58207f9e`. |

## Observations

### Containerisation

At line 213 the primer correctly recommends `docker compose` as the standard plugin invocation and says Compose V1 is retired. It additionally identifies the hyphenated `docker-compose` command itself with the old Python V1 implementation, so calls it a reliable sign of a stale tutorial. [Docker's standalone installation guide](https://docs.docker.com/compose/install/standalone/) instead names a Compose 5.6.0 standalone executable `docker-compose` and uses that spelling. Docker labels this standalone install legacy and recommends the plugin or Desktop, so the discrepancy concerns identifying implementation/version from spelling, not which installation Docker recommends. A reader inspecting an existing deployment could wrongly conclude a maintained standalone executable is the retired Python V1. No standalone binary was installed or run.

The separate [Podman Compose manual](https://docs.podman.io/en/latest/markdown/podman-compose.1.html) describes an external provider, Docker Compose precedence when both defaults are installed, and `PODMAN_COMPOSE_PROVIDER`/`compose_providers` overrides, consistent with line 294. **No discrepancy in that sampled provider-selection description.** This does not test a particular provider or Compose file. Closed #717 is the prior broad review, not evidence that these exact claims were checked against this version of the documentation.

### Linux and Git

Lines 261–263 explain that a background fetch can update the tracking ref used by an implicit lease and show an explicit expected object ID. The [Git push manual](https://git-scm.com/docs/git-push) describes that background-fetch hazard and the explicit `<refname>:<expect>` comparison. **No discrepancy in the sampled safety mechanism.** The lease is not proof that the rewrite preserves reviewed work; the primer states that boundary. No remote or force push was performed. Closed #742 addressed the earlier missing expected-tip warning; this is a documentation spot check, not a new whole-Git review.

### Python for R users

Line 770 states without qualification that eligible POSIX systems such as Linux default to `forkserver` in Python 3.14. The [Python 3.14.10 multiprocessing reference](https://docs.python.org/3.14/library/multiprocessing.html#contexts-and-start-methods) records a 3.14.9 change: where no writable temporary directory is available, the default is `spawn`; earlier 3.14 patch versions retained `forkserver` there and failed when starting a process. Line 781 already advises checking `get_start_method()` and writing portable code. The missing patch-version and filesystem condition can nevertheless mislead a reader diagnosing a read-only or otherwise temp-less environment. This is a primary-documentation finding, not a local reproduction or a claim that every read-only container lacks a usable temporary directory. The scope does not include free-threading or all dataframe and library claims. PR #859 updated migration parity and planning guidance; it is not evidence this later patch-level behaviour was reviewed.

### Oh My Zsh

At the [checked upstream Git-plugin revision](https://github.com/ohmyzsh/ohmyzsh/blob/2dee1cb94f5221de0bc13f4f3fa3680d58207f9e/plugins/git/git.plugin.zsh), `gwip` stages with `git add -A` and commits with `--no-verify` and `--no-gpg-sign`; `gunwip` checks the current subject for `--wip--` and invokes `git reset HEAD~1`. Those operations match the warnings at lines 270–272, including the Git default mixed reset. **No discrepancy in the sampled aliases.** This is source inspection, not execution or a claim about a reader's installed plugin revision. Closed #782 covered these side effects; closed #719 is the broader historical primer review.

## Proposed follow-up

1. **Medium — containerisation:** qualify line 213 to distinguish the retired Python Compose V1 implementation from the hyphenated standalone command, while retaining the current plugin recommendation. Check the effect on the Podman provider discussion and regenerate published outputs. The reader consequence is misidentification of a supported compatibility binary, not a demonstrated failure of `docker compose`.
2. **Low — Python for R users:** qualify the 3.14 default by the 3.14.9 no-writable-temp fallback and retain the runtime inspection advice. Review the multiprocessing route and rebuild outputs. The reader consequence is an incorrect expectation when diagnosing that particular environment; no additional failure is asserted.

On 7 December, all-state issue searches for `compose` and `forkserver` returned no open matching issue; closed #717 and #742 remain historical context, not duplicates of these findings. The survey recommends separate scoped issues rather than changing the four primers in this milestone. Other version-sensitive claims, operating systems, account policies, live engine behaviour, dependency compatibility and security properties are unknown unless separately evidenced. The underlying foundational explanations have not received a full correctness review here.
