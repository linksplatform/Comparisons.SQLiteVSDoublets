# Dependency inventory

Registry snapshot taken on 2026-12-06. **Previous** is the version on `main`
(`747af66`) or the version selected by its restore. **Resolved** is the version
in this pull request. **Latest stable** excludes prereleases and yanked Rust
releases, and uses npm's `latest` dist-tag. A dash indicates an absent pin or
package. The original npm invocations had no committed transitive lockfile.

Python includes both generated requirements files. NuGet includes the benchmark,
test, and experiment graphs plus the native-free SQLite probe, for which the
resolved packages come from the alternate lock. Rust includes all four locks
and their target-specific dependencies.

## NuGet

Registry source is [NuGet v3 package base address](https://learn.microsoft.com/en-us/nuget/api/package-base-address-resource).

| Dependency | Previous | Resolved | Latest stable |
| --- | --- | --- | --- |
| `microsoft.applicationinsights` | 2.23.0 | 2.23.0 | 3.2.0 |
| `microsoft.bcl.asyncinterfaces` | 6.0.0 | 11.0.0 | 11.0.0 |
| `microsoft.data.sqlite` | 11.0.0 | 11.0.0 | 11.0.0 |
| `microsoft.data.sqlite.core` | 11.0.0 | 11.0.0 | 11.0.0 |
| `microsoft.entityframeworkcore` | 10.0.15 | 11.0.0 | 11.0.0 |
| `microsoft.entityframeworkcore.abstractions` | 10.0.15 | 11.0.0 | 11.0.0 |
| `microsoft.entityframeworkcore.analyzers` | 10.0.15 | 11.0.0 | 11.0.0 |
| `microsoft.entityframeworkcore.relational` | 10.0.15 | 11.0.0 | 11.0.0 |
| `microsoft.extensions.caching.abstractions` | 10.0.15 | — | 11.0.0 |
| `microsoft.extensions.caching.memory` | 10.0.15 | 11.0.0 | 11.0.0 |
| `microsoft.extensions.configuration.abstractions` | 10.0.15 | — | 11.0.0 |
| `microsoft.extensions.dependencyinjection` | 10.0.15 | 11.0.0 | 11.0.0 |
| `microsoft.extensions.dependencyinjection.abstractions` | 10.0.15 | — | 11.0.0 |
| `microsoft.extensions.logging` | 10.0.15 | 11.0.0 | 11.0.0 |
| `microsoft.extensions.logging.abstractions` | 10.0.15 | — | 11.0.0 |
| `microsoft.extensions.options` | 10.0.15 | — | 11.0.0 |
| `microsoft.extensions.primitives` | 10.0.15 | — | 11.0.0 |
| `microsoft.testing.extensions.telemetry` | 2.5.2 | 2.5.3 | 2.5.3 |
| `microsoft.testing.extensions.trxreport.abstractions` | 2.5.2 | 2.5.3 | 2.5.3 |
| `microsoft.testing.platform` | 2.5.2 | 2.5.3 | 2.5.3 |
| `microsoft.testing.platform.msbuild` | 2.5.2 | 2.5.3 | 2.5.3 |
| `microsoft.win32.registry` | 5.0.0 | 5.0.0 | 5.0.0 |
| `npgsql` | 10.0.4 | 11.0.0 | 11.0.0 |
| `npgsql.entityframeworkcore.postgresql` | 10.0.4 | 11.0.0 | 11.0.0 |
| `platform.collections` | 0.4.0 | 0.4.0 | 0.4.0 |
| `platform.collections.methods` | 0.7.3 | 0.7.3 | 1.0.0 |
| `platform.converters` | 0.4.0 | 0.4.0 | 0.4.0 |
| `platform.data` | 0.16.1 | 0.16.1 | 0.16.1 |
| `platform.data.doublets` | 1.0.0 | 1.0.1 | 1.0.1 |
| `platform.data.doublets.ffi` | 0.9.0 | 0.9.0 | 0.9.0 |
| `platform.data.doublets.sequences` | 0.6.5 | 0.6.5 | 0.6.5 |
| `platform.data.sequences` | 0.3.2 | 0.3.2 | 0.3.2 |
| `platform.delegates` | 0.1.1 | 0.1.1 | 0.1.1 |
| `platform.disposables` | 0.4.0 | 0.4.0 | 0.4.0 |
| `platform.exceptions` | 0.5.0 | 0.5.0 | 0.5.0 |
| `platform.interfaces` | 0.5.0 | 0.5.0 | 0.5.0 |
| `platform.io` | 0.5.1 | 0.5.1 | 0.5.1 |
| `platform.memory` | 0.4.1 | 0.4.1 | 0.4.1 |
| `platform.numbers` | 0.9.0 | 0.9.0 | 0.9.0 |
| `platform.random` | 0.3.0 | 0.3.0 | 0.3.0 |
| `platform.ranges` | 0.5.0 | 0.5.0 | 0.5.0 |
| `platform.reflection` | 0.7.0 | 0.7.0 | 0.7.0 |
| `platform.setters` | 0.5.0 | 0.5.0 | 0.5.0 |
| `platform.singletons` | 0.3.0 | 0.3.0 | 0.3.0 |
| `platform.threading` | 0.5.0 | 0.5.0 | 0.5.0 |
| `platform.timestamps` | 0.3.0 | 0.3.0 | 0.3.0 |
| `platform.unsafe` | 0.6.2 | 0.6.2 | 0.6.2 |
| `sqlite` | 3.53.4 | 3.54.1 | 3.54.1 |
| `sqlitepclraw.bundle_e_sqlite3` | 3.0.5 | 3.0.5 | 3.0.5 |
| `sqlitepclraw.config.e_sqlite3` | 3.0.5 | 3.0.5 | 3.0.5 |
| `sqlitepclraw.core` | 3.0.5 | 3.0.5 | 3.0.5 |
| `sqlitepclraw.provider.e_sqlite3` | 3.0.5 | 3.0.5 | 3.0.5 |
| `system.data.sqlite` | 2.0.4 | 2.0.4 | 2.0.4 |
| `system.security.accesscontrol` | 6.0.1 | 6.0.1 | 6.0.1 |
| `xunit.analyzers` | 2.3.0 | 2.4.0 | 2.4.0 |
| `xunit.v3` | 4.0.3 | 4.0.4 | 4.0.4 |
| `xunit.v3.assert` | 4.0.3 | 4.0.4 | 4.0.4 |
| `xunit.v3.common` | 4.0.3 | 4.0.4 | 4.0.4 |
| `xunit.v3.core.mtp-v2` | 4.0.3 | 4.0.4 | 4.0.4 |
| `xunit.v3.extensibility.core` | 4.0.3 | 4.0.4 | 4.0.4 |
| `xunit.v3.mtp-v2` | 4.0.3 | 4.0.4 | 4.0.4 |
| `xunit.v3.runner.common` | 4.0.3 | 4.0.4 | 4.0.4 |
| `xunit.v3.runner.inproc.console` | 4.0.3 | 4.0.4 | 4.0.4 |

## Python

Registry source is [PyPI JSON metadata](https://docs.pypi.org/api/json/).

| Dependency | Previous | Resolved | Latest stable |
| --- | --- | --- | --- |
| `ast-serialize` | — | 0.13.1 | 0.13.1 |
| `bandit` | 1.9.4 | 1.9.4 | 1.9.4 |
| `boolean-py` | — | 5.0 | 5.0 |
| `cachecontrol` | — | 0.15.0 | 0.15.0 |
| `certifi` | — | 2026.11.20 | 2026.11.20 |
| `charset-normalizer` | — | 3.5.3 | 3.5.3 |
| `colorama` | — | 0.4.6 | 0.4.6 |
| `contourpy` | — | 1.4.0 | 1.4.0 |
| `cycler` | — | 0.12.1 | 0.12.1 |
| `cyclonedx-python-lib` | — | 11.14.0 | 11.14.0 |
| `defusedxml` | — | 0.7.1 | 0.7.1 |
| `filelock` | — | 4.3.3 | 4.3.3 |
| `fonttools` | — | 4.69.1 | 4.69.1 |
| `idna` | — | 3.21 | 3.21 |
| `kiwisolver` | — | 1.5.1 | 1.5.1 |
| `librt` | — | 0.17.0 | 0.17.0 |
| `license-expression` | — | 30.4.4 | 30.4.4 |
| `markdown-it-py` | — | 4.3.0 | 4.3.0 |
| `matplotlib` | 3.11.2 | 3.11.2 | 3.11.2 |
| `mdurl` | — | 0.1.2 | 0.1.2 |
| `msgpack` | — | 1.2.4 | 1.2.4 |
| `mypy` | 2.4.1 | 2.4.1 | 2.4.1 |
| `mypy-extensions` | — | 1.2.0 | 1.2.0 |
| `numpy` | — | 2.5.5 | 2.5.5 |
| `packageurl-python` | — | 0.17.6 | 0.17.6 |
| `packaging` | — | 26.4 | 26.4 |
| `pathspec` | — | 1.1.1 | 1.1.1 |
| `pillow` | — | 13.0.0 | 13.0.0 |
| `pip` | — | 26.3 | 26.3 |
| `pip-api` | — | 0.0.35 | 0.0.35 |
| `pip-audit` | 2.10.1 | 2.10.1 | 2.10.1 |
| `pip-requirements-parser` | — | 32.0.1 | 32.0.1 |
| `platformdirs` | — | 4.14.9 | 4.14.9 |
| `py-serializable` | — | 2.2.0 | 2.2.0 |
| `pygments` | — | 2.21.0 | 2.21.0 |
| `pyparsing` | — | 3.3.3 | 3.3.3 |
| `python-dateutil` | — | 4.0.0 | 4.0.0 |
| `pyyaml` | 6.0.4 | 6.0.4 | 6.0.4 |
| `requests` | — | 2.34.2 | 2.34.2 |
| `rich` | — | 15.0.0 | 15.0.0 |
| `ruff` | 0.17.6 | 0.17.6 | 0.17.6 |
| `sortedcontainers` | — | 2.4.0 | 2.4.0 |
| `stevedore` | — | 5.10.0 | 5.10.0 |
| `tomli` | — | 2.5.0 | 2.5.0 |
| `tomli-w` | — | 1.2.0 | 1.2.0 |
| `types-pyyaml` | 6.0.12.20261122 | 6.0.12.20261206 | 6.0.12.20261206 |
| `typing-extensions` | — | 4.16.0 | 4.16.0 |
| `tzdata` | — | 2026.6 | 2026.6 |
| `urllib3` | — | 2.8.0 | 2.8.0 |
| `zizmor` | 1.33.1 | 1.33.1 | 1.33.1 |

## Rust

Registry source is [crates.io index](https://index.crates.io/config.json).

| Dependency | Previous | Resolved | Latest stable |
| --- | --- | --- | --- |
| `allocator-api2` | 0.4.0 | 0.4.0 | 0.4.0 |
| `autocfg` | 1.5.1 | 1.5.1 | 1.5.1 |
| `beef` | 0.5.2 | 0.5.2 | 0.5.2 |
| `bitflags` | 2.13.2 | 2.13.2 | 2.13.2 |
| `cc` | 1.6.0 | 1.13.0 | 1.13.0 |
| `cfg-if` | 1.0.5 | 1.0.5 | 1.0.5 |
| `doublets` | 0.21.0 | 0.21.0 | 0.21.0 |
| `errno` | 0.3.14 | 0.3.15 | 0.3.15 |
| `fallible-iterator` | 0.3.0 | 0.3.0 | 0.3.0 |
| `fallible-streaming-iterator` | 0.1.9 | 0.1.9 | 0.1.9 |
| `fastrand` | 2.5.0 | 2.5.0 | 2.5.0 |
| `find-msvc-tools` | 0.1.14 | 0.1.17 | 0.1.17 |
| `foldhash` | 0.2.0 | 0.2.0 | 0.2.0 |
| `getrandom` | 0.4.3 | 0.4.3 | 0.4.3 |
| `hashbrown` | 0.17.1 | 0.17.2 | 0.17.2 |
| `hashlink` | 0.12.2 | 0.12.2 | 0.12.2 |
| `itoa` | 1.0.18 | 1.0.19 | 1.0.19 |
| `leak_slice` | 0.2.0 | 0.2.0 | 0.2.0 |
| `libc` | 0.2.190 | 0.2.191 | 0.2.191 |
| `libsqlite3-sys` | 0.40.0 | 0.40.0 | 0.40.0 |
| `linux-raw-sys` | 0.12.1 | 0.12.1 | 0.12.1 |
| `memchr` | 2.8.3 | 2.8.4 | 2.8.4 |
| `memmap2` | 0.9.11 | 0.9.12 | 0.9.12 |
| `num-traits` | 0.2.19 | 0.2.19 | 0.2.19 |
| `once_cell` | 1.21.4 | 1.21.4 | 1.21.4 |
| `pkg-config` | 0.3.34 | 0.3.34 | 0.3.34 |
| `platform-data` | 2.0.0 | 2.0.0 | 3.0.0 |
| `platform-mem` | 0.4.0 | 0.4.0 | 0.9.0 |
| `platform-num` | 0.8.0 | 0.8.0 | 0.8.0 |
| `platform-trees` | 0.3.4 | 0.3.7 | 0.3.7 |
| `proc-macro2` | 1.0.107 | 1.0.107 | 1.0.107 |
| `quote` | 1.0.47 | 1.0.47 | 1.0.47 |
| `r-efi` | 6.0.0 | 6.0.0 | 7.2.0 |
| `rsqlite-vfs` | 0.2.0 | 0.2.0 | 0.2.0 |
| `rusqlite` | 0.43.0 | 0.43.0 | 0.43.0 |
| `rustix` | 1.1.5 | 1.1.6 | 1.1.6 |
| `serde` | 1.0.229 | 1.0.229 | 1.0.229 |
| `serde_core` | 1.0.229 | 1.0.229 | 1.0.229 |
| `serde_derive` | 1.0.229 | 1.0.229 | 1.0.229 |
| `serde_json` | 1.0.154 | 1.0.156 | 1.0.156 |
| `shlex` | 2.0.1 | 2.0.1 | 2.0.1 |
| `smallvec` | 1.16.2 | 1.16.6 | 1.16.6 |
| `sqlite-wasm-rs` | 0.6.3 | 0.6.3 | 0.7.0 |
| `syn` | 3.0.6 | 3.0.10 | 3.0.10 |
| `tap` | 1.0.1 | 1.0.1 | 1.0.1 |
| `tempfile` | 3.27.0 | 3.27.0 | 3.27.0 |
| `thiserror` | 2.0.21 | 2.0.21 | 2.0.21 |
| `thiserror-impl` | 2.0.21 | 2.0.21 | 2.0.21 |
| `unicode-ident` | 1.0.26 | 1.0.27 | 1.0.27 |
| `vcpkg` | 0.2.15 | 0.2.15 | 0.2.15 |
| `windows-link` | 0.2.1 | 0.2.1 | 0.101.0 |
| `windows-sys` | 0.61.2 | 0.61.2 | 0.101.0 |
| `zmij` | 1.0.23 | 1.0.23 | 1.0.23 |

## npm

Registry source is [npm registry](https://registry.npmjs.org/).

| Dependency | Previous | Resolved | Latest stable |
| --- | --- | --- | --- |
| `@isaacs/nonrecursive-glob-match` | — | 1.1.0 | 1.1.0 |
| `@secretlint/config-creator` | — | 14.1.0 | 14.1.0 |
| `@secretlint/config-loader` | — | 14.1.0 | 14.1.0 |
| `@secretlint/core` | — | 14.1.0 | 14.1.0 |
| `@secretlint/formatter` | — | 14.1.0 | 14.1.0 |
| `@secretlint/node` | — | 14.1.0 | 14.1.0 |
| `@secretlint/profiler` | — | 14.1.0 | 14.1.0 |
| `@secretlint/resolver` | — | 14.1.0 | 14.1.0 |
| `@secretlint/secretlint-rule-preset-recommend` | 13.0.7 | — | 13.1.0 |
| `@secretlint/source-creator` | — | 14.1.0 | 14.1.0 |
| `@secretlint/types` | — | 14.1.0 | 14.1.0 |
| `@secretlint/walker` | — | 14.1.0 | 14.1.0 |
| `@textlint/regexp-string-matcher` | — | 2.0.4 | 2.0.4 |
| `@types/debug` | — | 4.1.13 | 4.1.13 |
| `@types/katex` | — | 0.16.8 | 0.16.8 |
| `@types/ms` | — | 2.1.0 | 2.1.0 |
| `@types/unist` | — | 2.0.11 | 3.0.3 |
| `ansi-regex` | — | 6.6.0 | 6.6.0 |
| `argparse` | — | 3.0.4 | 3.0.4 |
| `balanced-match` | — | 4.0.4 | 5.0.0 |
| `binaryextensions` | — | 6.11.0 | 6.11.0 |
| `boundary` | — | 2.0.0 | 2.0.0 |
| `brace-expansion` | — | 5.1.2 | 5.1.2 |
| `character-entities` | — | 2.0.2 | 2.0.2 |
| `character-entities-legacy` | — | 3.0.0 | 3.0.0 |
| `character-reference-invalid` | — | 2.0.1 | 2.0.1 |
| `commander` | — | 15.1.0 | 15.1.0 |
| `debug` | — | 4.4.3 | 4.4.3 |
| `decode-named-character-reference` | — | 1.3.0 | 1.3.0 |
| `deep-extend` | — | 0.6.0 | 0.6.0 |
| `dequal` | — | 2.0.3 | 2.0.3 |
| `devlop` | — | 1.1.0 | 1.1.0 |
| `editions` | — | 6.22.0 | 6.22.0 |
| `entities` | — | 8.1.0 | 9.0.0 |
| `fdir` | — | 6.5.0 | 6.5.0 |
| `get-east-asian-width` | — | 1.7.0 | 1.7.0 |
| `ignore` | — | 7.0.17 | 7.0.17 |
| `ini` | — | 7.0.0 | 7.0.0 |
| `is-alphabetical` | — | 2.0.1 | 2.0.1 |
| `is-alphanumerical` | — | 2.0.1 | 2.0.1 |
| `is-decimal` | — | 2.0.1 | 2.0.1 |
| `is-hexadecimal` | — | 2.0.1 | 2.0.1 |
| `istextorbinary` | — | 9.5.0 | 9.5.0 |
| `js-yaml` | — | 5.5.1 | 5.5.1 |
| `json5` | — | 2.2.3 | 2.2.3 |
| `jsonc-parser` | — | 3.3.1 | 3.3.1 |
| `jsonpointer` | — | 5.0.1 | 5.0.1 |
| `katex` | — | 0.19.1 | 0.19.1 |
| `linkify-it` | — | 6.1.0 | 6.1.0 |
| `markdown-it` | — | 15.0.3 | 15.0.3 |
| `markdownlint` | — | 0.42.2 | 0.42.2 |
| `markdownlint-cli` | 0.49.1 | 0.50.1 | 0.50.1 |
| `mdurl` | — | 2.1.0 | 2.1.0 |
| `micromark` | — | 4.0.3 | 4.0.3 |
| `micromark-core-commonmark` | — | 2.0.4 | 2.0.4 |
| `micromark-extension-directive` | — | 4.0.0 | 4.0.0 |
| `micromark-extension-gfm-autolink-literal` | — | 2.1.0 | 2.1.0 |
| `micromark-extension-gfm-footnote` | — | 2.1.0 | 2.1.0 |
| `micromark-extension-gfm-table` | — | 2.1.2 | 2.1.2 |
| `micromark-extension-math` | — | 3.1.0 | 3.1.0 |
| `micromark-factory-destination` | — | 2.0.1 | 2.0.1 |
| `micromark-factory-label` | — | 2.0.1 | 2.0.1 |
| `micromark-factory-space` | — | 2.1.0 | 2.1.0 |
| `micromark-factory-title` | — | 2.0.1 | 2.0.1 |
| `micromark-factory-whitespace` | — | 2.0.1 | 2.0.1 |
| `micromark-util-character` | — | 2.1.1 | 2.1.1 |
| `micromark-util-chunked` | — | 2.0.1 | 2.0.1 |
| `micromark-util-classify-character` | — | 2.0.1 | 2.0.1 |
| `micromark-util-combine-extensions` | — | 2.0.1 | 2.0.1 |
| `micromark-util-decode-numeric-character-reference` | — | 2.0.2 | 2.0.2 |
| `micromark-util-edit-map` | — | 1.0.0 | 1.0.0 |
| `micromark-util-encode` | — | 2.0.1 | 2.0.1 |
| `micromark-util-html-tag-name` | — | 2.0.1 | 2.0.1 |
| `micromark-util-normalize-identifier` | — | 2.0.1 | 2.0.1 |
| `micromark-util-resolve-all` | — | 2.0.1 | 2.0.1 |
| `micromark-util-sanitize-uri` | — | 2.0.1 | 2.0.1 |
| `micromark-util-subtokenize` | — | 2.1.0 | 2.1.0 |
| `micromark-util-symbol` | — | 2.0.1 | 2.0.1 |
| `micromark-util-types` | — | 2.0.3 | 2.0.3 |
| `minimatch` | — | 11.0.10 | 11.0.10 |
| `minimist` | — | 1.2.8 | 1.2.8 |
| `ms` | — | 2.1.3 | 2.1.3 |
| `parse-entities` | — | 4.0.2 | 4.0.2 |
| `picomatch` | — | 4.0.7 | 4.0.7 |
| `punycode.js` | — | 2.3.1 | 2.3.1 |
| `rc-config-loader` | — | 4.2.0 | 5.0.0 |
| `re2js` | — | 2.10.0 | 2.10.0 |
| `require-from-string` | — | 2.0.2 | 2.0.2 |
| `run-con` | — | 1.3.3 | 1.3.3 |
| `secretlint` | 13.0.7 | 14.1.0 | 14.1.0 |
| `smol-toml` | — | 1.9.1 | 1.9.1 |
| `string-width` | — | 8.3.0 | 9.0.0 |
| `strip-ansi` | — | 7.2.0 | 7.2.0 |
| `strip-json-comments` | — | 3.1.1 | 5.1.0 |
| `structured-source` | — | 4.0.0 | 4.0.0 |
| `textextensions` | — | 6.11.0 | 6.11.0 |
| `tinyglobby` | — | 0.2.17 | 0.2.17 |
| `uc.micro` | — | 3.0.0 | 3.0.0 |
| `version-range` | — | 4.15.0 | 4.15.0 |

## Toolchains, Actions and images

Action versions in the table identify the releases whose commits were verified
against the upstream tags. The workflow pins use their full SHAs. A floating
installer or runner may have supplied different versions to historical runs.

| Dependency | Previous | Resolved | Latest stable | Release or registry |
| --- | --- | --- | --- | --- |
| CPython | 3.13 series | 3.15.2 | 3.15.2 | [Python release](https://www.python.org/downloads/release/python-3152/) |
| uv, lock generation | — | 0.13.13 | 0.13.13 | [uv release](https://github.com/astral-sh/uv/releases/tag/0.13.13) |
| .NET SDK | 10.0.100 with latest feature roll-forward, 10.0.404 in CI | 11.0.100 with latest patch roll-forward | 11.0.100 | [.NET SDK metadata](https://dotnetcli.blob.core.windows.net/dotnet/release-metadata/11.0/releases.json) |
| .NET runtime and framework target | net10.0, runtime 10.0.x | net11.0, runtime 11.0.0 | 11.0.0 | [.NET runtime metadata](https://dotnetcli.blob.core.windows.net/dotnet/release-metadata/11.0/releases.json) |
| NuGet client, MSBuild, Roslyn and dotnet-format | .NET 10 SDK distribution | .NET 11.0.100 SDK distribution | .NET 11.0.100 SDK distribution | [SDK release](https://github.com/dotnet/core/tree/main/release-notes/11.0) |
| Rust, Cargo, Clippy and rustfmt | floating stable | 1.100.1 distribution | 1.100.1 distribution | [Rust stable manifest](https://static.rust-lang.org/dist/channel-rust-stable.toml) |
| Rust edition | 2024 | 2024 | 2024 | [Edition Guide](https://doc.rust-lang.org/edition-guide/rust-2024/index.html) |
| cargo-audit | 0.22.2 | 0.23.0 | 0.23.0 | [RustSec release](https://github.com/rustsec/rustsec/releases/tag/cargo-audit/v0.23.0) |
| Node.js | implicit hosted npm runtime | 26.14.0 | 26.14.0 | [Node.js releases](https://nodejs.org/dist/index.json) |
| npm | implicit hosted npm installation | 12.2.3 | 12.2.3 | [npm registry tag](https://registry.npmjs.org/npm/latest) |
| pre-commit executable | optional local tool | optional local tool | 4.7.0 | [PyPI](https://pypi.org/project/pre-commit/) |
| Ruff pre-commit hook | 0.16.10 | 0.17.6 | 0.17.6 | [Hook tag](https://github.com/astral-sh/ruff-pre-commit/tree/v0.17.6) |
| `actions/checkout` | 7.0.1 | 7.0.1 | 7.0.1 | [Release](https://github.com/actions/checkout/releases/tag/v7.0.1) |
| `actions/setup-python` | 7.1.0 | 7.1.0 | 7.1.0 | [Release](https://github.com/actions/setup-python/releases/tag/v7.1.0) |
| `actions/setup-dotnet` | 6.1.0 | 6.1.0 | 6.1.0 | [Release](https://github.com/actions/setup-dotnet/releases/tag/v6.1.0) |
| `actions/setup-node` | — | 7.2.0 | 7.2.0 | [Release](https://github.com/actions/setup-node/releases/tag/v7.2.0) |
| `actions/upload-artifact` | 7.0.2 | 7.0.2 | 7.0.2 | [Release](https://github.com/actions/upload-artifact/releases/tag/v7.0.2) |
| `actions/download-artifact` | 8.0.2 | 8.0.2 | 8.0.2 | [Release](https://github.com/actions/download-artifact/releases/tag/v8.0.2) |
| `dependabot/fetch-metadata` | 3.1.0 | 3.1.0 | 3.1.0 | [Release](https://github.com/dependabot/fetch-metadata/releases/tag/v3.1.0) |
| `Swatinem/rust-cache` | 2.9.3 | 2.9.3 | 2.9.3 | [Release](https://github.com/Swatinem/rust-cache/releases/tag/v2.9.3) |
| `dtolnay/rust-toolchain` | `stable` at `89b1218` | — | rolling `stable` | [Branch](https://github.com/dtolnay/rust-toolchain/tree/stable) |
| actionlint | 1.7.12 container | 1.7.12 checksummed binary | 1.7.12 | [Release](https://github.com/rhysd/actionlint/releases/tag/v1.7.12) |
| ShellCheck | actionlint image inherits a floating stable build at image build time | 0.12.0 checksummed binary | 0.12.0 | [Release](https://github.com/koalaman/shellcheck/releases/tag/v0.12.0) |
| PostgreSQL service and local container | 18.3 | 19.0 with OCI digest | 19.0 | [Official container tags](https://hub.docker.com/_/postgres/tags) |
| Linux runner | `ubuntu-24.04` | `ubuntu-26.04` | `ubuntu-26.04` | [Runner images](https://github.com/actions/runner-images#available-images) |
| macOS runner | `macos-15` | `macos-26` | `macos-26` | [Runner images](https://github.com/actions/runner-images#available-images) |
| Windows runner | `windows-2025` | `windows-2025` | `windows-2025` | [Runner images](https://github.com/actions/runner-images#available-images) |

Bash, Git, gh, jq, curl, Docker, tar, xargs, system utilities and the
`pg_isready` service health check are supplied by the specified runner images
or PostgreSQL service image. Their package sets come from the image publishers.
There are no independently pinned Shell packages, Terraform modules, Helm
charts or submodules. Codacy and CodeFactor are GitHub Apps with server-side
versions managed by their publishers.

## Versions constrained by their upstream dependents

| Dependency | Constraint or verification |
| --- | --- |
| `Microsoft.ApplicationInsights` | Microsoft.Testing.Extensions.Telemetry 2.5.3 uses the three-argument `TelemetryClient.TrackEvent` overload. The XML API documentation inside the 3.2.0 NuGet package exposes only the string and properties overload and the event-object overload. Upgrading the runner's telemetry implementation is tracked upstream. [testfx #7465](https://github.com/microsoft/testfx/issues/7465) |
| `Platform.Collections.Methods` | The runtime throws `TypeLoadException` when Platform.Data.Doublets 1.0.1 opens `UnitedMemoryLinks<uint>` with 1.0.0. The identical probe succeeds with 0.7.3. [Doublets #606](https://github.com/linksplatform/Data.Doublets/issues/606) |
| `platform-data`, `platform-mem` | doublets 0.21.0 selects `platform-data` 2.0.0 and requires `platform-mem` 0.4. The newer crate lines require an upstream migration in Doublets. [Crate manifest](https://index.crates.io/do/ub/doublets) |
| `r-efi` | getrandom 0.4.3 selects `r-efi` 6 on UEFI. The 7.x API is outside its range. [Crate manifest](https://index.crates.io/ge/tr/getrandom) |
| `sqlite-wasm-rs` | rusqlite 0.43.0 selects `sqlite-wasm-rs` 0.6 on `wasm32-unknown-unknown`. The 0.7 release is outside its range. [Crate manifest](https://index.crates.io/ru/sq/rusqlite) |
| `windows-link`, `windows-sys` | `windows-sys` 0.61.2 requires `windows-link` 0.2.1. `errno`, `rustix` and `tempfile` require the 0.61 `windows-sys` line. The newer 0.101 APIs require upstream updates. [windows-sys manifest](https://index.crates.io/wi/nd/windows-sys) |
| `@types/unist` | parse-entities 4.0.2 sets `^2.0.0`. Retain the declarations used by the package's published TypeScript types. |
| `balanced-match` | brace-expansion 5.1.2 requires `^4.0.2` and is resolved through minimatch and markdownlint-cli. |
| `entities` | markdown-it 15.0.3 requires `^8.1.0` and uses its entity decoding API. |
| `rc-config-loader` | Secretlint's config loader 14.1.0 requires `^4.2.0` for configuration parsing. |
| `string-width` | markdownlint 0.42.2 explicitly pins 8.3.0 for column-width rules. |
| `strip-json-comments` | run-con 1.3.3 requires `~3.1.1`. It loads the dependency through CommonJS while 5.1.0 declares itself an ES module. |

The npm overrides are scoped to one parent each. The KaTeX 0.19.1 update clears
GHSA-238p-pmpm-9mq7 and the RE2JS 2.10.0 update passes the Markdown checks against
the updated regex input validation. The math fixture exercises CLI parsing with
both inline and display math. The separate Secretlint preset installation was
removed when Secretlint 14 began distributing the recommended preset itself.
[KaTeX tracking issue](https://github.com/micromark/micromark-extension-math/issues/16),
[RE2JS release](https://github.com/le0pard/re2js/releases/tag/2.10.0),
[Secretlint 14 release](https://github.com/secretlint/secretlint/releases/tag/v14.0.0).
