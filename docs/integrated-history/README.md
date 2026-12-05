# Integrated history · development and verification log

## Scope and evidence

Source cutoff: [afbe49e](https://github.com/hslcrb/pycryptor-cli/commit/afbe49e763b080d0e5ca1b94346212d65ee81f11).
The product runtime, existing README and license are preserved. This is an independent document build, not a change to the CLI. The [trilingual Markdown](history.md) is the sole narrative source. E01–E05 correspond to origin, history, architecture, verification and limitations.

Main history observed at the cutoff: 8 commits on 2026-07-13 UTC, 7 parent edges. The source narrative gives their short IDs. The repository metadata, main source files and commit listings support the chronology; independent attribution, complete historical patch review and external development environment reproduction remain incomplete.

## Reproduction

Tested with Python 3.13.5, Node.js and TypeScript 5.8.3 (the generator requires this compiler version). No npm runtime dependency, no CI workflow and no hosting change.

From repository root, with Python, Node.js and npm/npx available, use the pinned TypeScript compiler without a global installation:

    npx -p typescript@5.8.3 tsc --version
    npx -p typescript@5.8.3 -c 'python3 docs/integrated-history/build.py'
    npx -p typescript@5.8.3 -c 'python3 docs/integrated-history/test_build.py'
    python3 -m pytest tests/test_cli_baseline.py

The npx `-c` wrapper places the selected compiler on PATH for the Python scripts, which still invoke `tsc` directly. These npx commands are reproduction instructions, not verified executions in the P17 follow-up.

The last command is a baseline suite, **not a passing security certification**. It is expected to reveal the three documented failures on the cutoff runtime. The docs build generates history.generated.tsx, ko.html, en.html, ja.html and source.sha256 under docs/integrated-history/build/. Existing .gitignore excludes build directories; never edit generated output by hand. Open a generated language page from a trusted local environment. A nonzero build exit is a failure, even if an earlier output exists.

## Observed execution

- Git clone could not resolve github.com. An API-based local mirror of the five Python modules and pyproject.toml allowed actual execution. This is not a full checkout; README and LICENSE were not included in the local package mirror.
- Python compile/import and CLI help were checked. Baseline: 11 tests, 8 pass, 3 fail (missing-password exit status, existing output preservation, console key non-disclosure). Only temporary synthetic fixtures were used; no actual secret values are recorded. AES-CBC is not authenticated encryption, and Base64 is an encoding.
- Offline wheel build of the partial mirror: python -m pip wheel . --no-index --no-deps --no-build-isolation --wheel-dir dist. Exit 0; pycryptor_cli-1.0.0-py3-none-any.whl, 6720 bytes, SHA256 74fbb4445d8355a2409a0293cb6b672058ae9f55d7b831e2c1c7431b8a4db990. Install with --no-index --no-deps --target and installed-module --help both exit 0. Existing Click 8.1.8 and cryptography 46.0.4 were used; clean dependency resolution and full source-distribution packaging were not tested.
- Initial TSX compilation failed with TS7026 (missing JSX.IntrinsicElements in module scope); corrected via a global JSX declaration, then the build and regression test passed. The actual regression test executed 1 unittest with multiple assertions (exit 0): deterministic rebuild, one-language modification, escaped markup, unaffected languages and invalid-locale rejection with preserved previous output.
- SHA256 of Markdown: 6636bb2e88fd8727e4107b09f6098d6e9a0a8ad3fe3d54b6384f1ba28d221b20. Generated TSX: 3b6c5a139c4396db126e78e1046f918342ca166df69b777bdea46a0f5a4e3cc9. HTML: KO 128783e4de2e008246cec3405beec0277c720065b82a6e0f8241949880d90870; EN ae8137e5af6cd2a2911e6e6fc5f8a04ab034540564920d0734a71fd5a6d70eb5; JA 727544eb4fecd87d6d51a06dd46c38b8ec51f411ce30990e81d064cdf7ed04e6.
- Chromium file navigation was denied with net::ERR_BLOCKED_BY_ADMINISTRATOR. Offline set_content rendering of the exact generated pages passed 6 combinations (three languages × 360/1280 px) for lang, heading count, navigation structure, overflow and first keyboard focus. Real URL navigation, complete accessibility audit and production deployment remain unverified.

P17 follow-up (2026-12-05, source commit `8c18c92c6b8c7d8dfffb4f7aea6e4ffd73efde05`): `python3 -m pytest tests/test_cli_baseline.py` actually ran on Linux with Python 3.13.5, pytest 9.0.2, Click 8.1.8 and cryptography 46.0.4. Result: 11 collected, 8 passed, 3 failed in 0.26 seconds, exit 1. Failures: `test_missing_password_nonzero` (missing password flag returned exit 0), `test_no_implicit_overwrite` (existing output replaced), and `test_no_key_echo` (synthetic key material appeared in console output; no key value recorded). Direct Git access failed DNS resolution; the five runtime modules and the test file were mirrored from the GitHub API and all six Git blob SHAs matched the branch tree. This was not a full checkout. No runtime or test code was changed. The npx compiler commands, document build and document regression test were not run in this follow-up; the preceding hashes and build results are historical observations, not verification of the revised title.

## Decisions and remaining work

The CLI has no web design system; the separate static documentation uses system typography, semantic headings, language links, light/dark color scheme and responsive CSS. The generator supports a restricted Markdown subset and does not execute document text. It is not a general Markdown parser or complete accessibility/security audit. Existing product behavior is preserved intentionally; the three failing safety/usability checks remain unresolved. A future runtime change must preserve file data and key confidentiality and be tested separately. The PR remains a draft; no merge or deployment is authorized.
