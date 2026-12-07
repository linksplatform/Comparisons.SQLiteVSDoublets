# Comparisons.SQLiteVSDoublets ([русская версия](README.ru.md))

[![Rust](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/workflows/rust.yml/badge.svg)](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/workflows/rust.yml)
[![C#](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/workflows/csharp.yml/badge.svg)](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/workflows/csharp.yml)
[![Benchmarks](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/workflows/benchmarks.yml/badge.svg)](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/workflows/benchmarks.yml)

![Comparison of models](https://github.com/LinksPlatform/Documentation/raw/master/doc/ModelsComparison/relational_model_vs_associative_model_vs_links.png)

Comparison of SQLite and LinksPlatform's Doublets (links) on basic embedded
database operations with links and object-like structures.

Based on examples from <https://github.com/FahaoTang/dotnetcore-examples> and
<https://github.com/Konard/LinksPlatform>

## Benchmarks

Rust ([doublets](https://crates.io/crates/doublets) and
[rusqlite](https://crates.io/crates/rusqlite) with bundled SQLite) and C#
([Platform.Data.Doublets](https://www.nuget.org/packages/Platform.Data.Doublets),
[Platform.Data.Doublets.Sequences](https://www.nuget.org/packages/Platform.Data.Doublets.Sequences)
and the providers [Microsoft.Data.Sqlite](https://www.nuget.org/packages/Microsoft.Data.Sqlite)
and [System.Data.SQLite](https://www.nuget.org/packages/System.Data.SQLite))
run the same workloads on the same deterministic data, with 32 bit
(`u32`/`uint`) and 64 bit (`u64`/`ulong`) ids:

- **Links**: SQLite stores the table
  `links(id INTEGER PRIMARY KEY, "from", "to")` with the indices
  `("from", "to")` and `("to", "from")`; Doublets stores the links themselves.
  The operations are create, read all, read by id, search by `(from, to)`,
  read by `from`, read by `to`, update (swap `from` and `to`) and delete.
- **Objects**: blog posts with a title, content and publication date. SQLite
  stores the table `blog_posts(id, title, content, publication_date)`;
  Doublets stores every post as links, with strings as sequences of Unicode
  symbols, like
  [Platform.Data.Doublets.Sequences](https://github.com/linksplatform/Data.Doublets.Sequences)
  does. The operations are create, read all, read by id and delete. Every
  Doublets store runs with and without a cache of the string sequences
  (`Cached`/`Uncached`).

Storages: SQLite in memory and in a file; Doublets united (one array of links
with index trees) and split (separate data and index arrays), each volatile
(in memory) and non-volatile (in memory-mapped files). Doublets are compared
with SQLite of the same durability: volatile with `SQLite Memory`,
non-volatile with `SQLite File`.

C# also runs `SystemDataSQLite_Memory` and `SystemDataSQLite_File` with
System.Data.SQLite 2.0.4. `SQLite_Memory` and `SQLite_File` use
Microsoft.Data.Sqlite. Both providers use the same schemas, parameterized
commands, immediate transactions and native `e_sqlite3` library supplied by
Microsoft.Data.Sqlite, on Linux, macOS and Windows. The JSON reports record
each provider and engine version in `sqlite_providers`. The System.Data.SQLite
rows compare with Microsoft.Data.Sqlite of the same durability. Published
tables from older runs include only the providers measured in those runs;
the next Benchmarks run adds the new rows.

C# object benchmarks also support `PostgreSQL_EFCore` using
[Npgsql.EntityFrameworkCore.PostgreSQL](https://www.npgsql.org/efcore/).
Set `POSTGRESQL_CONNECTION_STRING` to include it in the default object comparison;
embedded benchmarks work without a PostgreSQL server. Explicitly selecting it
without configuration fails with a setup message. Both id widths use the same
deterministic posts, scattered point reads, validated operations, warm-ups and
transaction boundaries as the other object stores. EF saves one post at a time,
clears tracking after each save, reads without tracking and deletes by id.
Each warm-up and repetition creates and drops its own generated schema; the
database and other schemas remain intact. The configured user needs permission
to connect and create schemas in a benchmark database.

PostgreSQL is a server database and EF Core adds ORM and network costs. Its row
shows absolute timings without an embedded-storage speed ratio. `server_bytes`
measures the benchmark table, indexes and TOAST storage after creation, shown in
a separate server-relations column; it excludes shared WAL, server memory and
local client files. JSON and generated tables record PostgreSQL, Npgsql EF Core
and EF Core versions. Existing published measurements stay intact. CI adds a
pinned PostgreSQL service to each C# object benchmark job so all compared
variants still run on the same machine. Set `POSTGRESQL_VERBOSE=1` to log EF
diagnostics to stderr; logging is off by default and sensitive values are disabled.

Every repetition runs on a fresh store in an empty directory, after discarded
warm-up repetitions on up to 10,000 records that run for at least a second, so
the .NET JIT has already optimized the code. Each operation is one
timed transaction over all records, point operations visit the records in a
scattered order, and each result is checked against the expected count and
order-sensitive checksum, so a storage that loses, duplicates or mixes up
records fails the run instead of being reported as fast. Repetitions are
`3,000,000 / size` for links and `500,000 / size` for objects, clamped to
`1..=10`. The tables show the median time per operation; a difference is
reported only if the interquartile ranges (the middle half) of the
repetitions do not overlap and the medians differ by more than 5%, otherwise
it is `≈ same`. The file size is measured after creation; Doublets files are
preallocated memory-mapped files, so small stores show the preallocation size.

Each results group includes linear and logarithmic charts. Linear charts raise
bars below 0.5% of the panel maximum for visibility; the tables retain exact
times. Provenance records the Doublets library and Rust compiler or .NET SDK
versions used for that run. Older reports without this metadata identify it
as missing rather than attributing current toolchains to past measurements.

Every table is measured by its own GitHub Actions job, with all variants on
the same runner, so that a difference is never a difference between machines,
by the [Benchmarks workflow](.github/workflows/benchmarks.yml): links with
100,000, 1,000,000 and 10,000,000 records and objects with 100,000 and
1,000,000 records. These are the largest sizes that fit into the 6 hour limit
of a job: one SQLite File repetition on 100,000,000 links did not finish in
4.5 hours
([run 37228604862](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/37228604862)),
and 1,000,000 blog posts already take an hour in C#. Pull requests check the
whole pipeline on 1,000 records, and pushes to `main` update the results below.
The workflow can also be started manually with other sizes.

Run locally:

```bash
mkdir -p results
cargo run --release --manifest-path rust/Cargo.toml -- \
  links 64 100000 --output results/links-rust-64-100000.json
dotnet run -c Release --project csharp/SQLiteVSDoublets -- \
  objects 32 1000 --variants SQLite_File,Doublets_Split_NonVolatile_Cached
dotnet run -c Release --project csharp/SQLiteVSDoublets -- \
  links 64 1000 --repetitions 3 \
  --variants SQLite_Memory,SystemDataSQLite_Memory \
  --output results/links-csharp-64-1000.json
python3 scripts/benchmark_provenance.py results/links-rust-64-100000.json \
  --toolchain "$(rustc --version)"
python3 scripts/benchmark_provenance.py results/links-csharp-64-1000.json \
  --toolchain ".NET SDK $(dotnet --version)"
# print the tables, add --readme README.md --charts docs/benchmarks to update
python3 scripts/benchmark_report.py results
```

Run a bounded PostgreSQL comparison:

```bash
docker run -d --name benchmark-postgres -p 127.0.0.1:5432:5432 \
  -e POSTGRES_USER=benchmark -e POSTGRES_PASSWORD=benchmark \
  -e POSTGRES_DB=benchmark postgres:19.0
export POSTGRESQL_CONNECTION_STRING='Host=127.0.0.1;Database=benchmark;Username=benchmark;Password=benchmark'
dotnet run -c Release --project csharp/SQLiteVSDoublets -- \
  objects 64 1000 --repetitions 3 \
  --variants SQLite_Memory,SQLite_File,PostgreSQL_EFCore \
  --output results/objects-csharp-64-1000.json
python3 scripts/benchmark_report.py results
python3 experiments/postgresql/check_reports.py
docker stop benchmark-postgres
docker rm benchmark-postgres
```

Notes:

- The split stores of doublets 0.5.0 (Rust) lose a link that is updated to
  reference itself, so the benchmark updates a link to `(0, 0)` first, which
  is the state links are created in
  ([experiments/split_store_delete](experiments/split_store_delete)).
- The stores of doublets 0.5.0 (Rust) take the part of the memory that
  `platform-mem` 0.3.0 returns after growing it for the whole memory, so a
  store fails after 1,040,384 links; the benchmarks wrap the memory in
  [`memory::Whole`](rust/src/memory.rs), which returns the whole memory
  ([experiments/unit_store_growth](experiments/unit_store_growth)).
- In C#, links are deleted with `Delete(id, handler: null)`, which resets the
  link before deleting it; the bare `Delete(id)` leaves the link in the index
  trees, and later searches fail
  ([experiments/csharp_tree_delete](experiments/csharp_tree_delete)).
- The C# united stores use AVL index trees: the default size balanced trees
  degenerate when many links share a source or a target, which makes each
  blog post creation linear in the number of posts
  ([experiments/csharp_objects_profile](experiments/csharp_objects_profile)).
- The C# split stores keep the default linked list of the internal sources,
  which doublets 0.5.0 (Rust) does not have; it makes the C# updates faster
  and the other operations take about the same time
  ([experiments/csharp_split_linked_list](experiments/csharp_split_linked_list)).
- Objects stores use external references for numbers and Unicode symbols, so
  raw values never collide with link ids.
- Reading a string without the cache walks its sequence link by link; in C#
  each `GetSource`/`GetTarget` call of `Platform.Data` allocates a handler and
  a list, which makes the uncached C# reads much slower than the Rust ones.

<!--BENCHMARK_RESULTS_START-->
<!-- markdownlint-disable MD013 MD024 -->
## Doublets vs SQLite as storage for links

### Rust doublets vs SQLite

#### 32 bit address/id space benchmarks

##### 100,000 links

_10 repetitions after a warm-up, median time per operation. SQLite 3.54.1; doublets 0.21.0; rustc 1.100.1 (20ddd0171 2026-11-25). Ubuntu 26.04.1 LTS, AMD EPYC 7763 64-Core Processor, 4 cores, 16 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47711986012) on 2026-12-06._

| Storage | Create | Read all | Read by id | Search (from, to) | Read by from | Read by to | Update | Delete | File size |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SQLite Memory | 1.56 µs | 119 ns | 533 ns | 636 ns | 694 ns | 684 ns | 2.86 µs | 1.88 µs | — |
| SQLite File | 1.92 µs | 123 ns | 537 ns | 645 ns | 692 ns | 688 ns | 10.1 µs | 5.05 µs | 4.4 MiB |
| Doublets United Volatile | 790 ns (1.97× faster) | 1.78 ns (67× faster) | 4.5 ns (118× faster) | 193 ns (3.3× faster) | 248 ns (2.8× faster) | 266 ns (2.57× faster) | 2.02 µs (1.42× faster) | 927 ns (2.02× faster) | — |
| Doublets United NonVolatile | 759 ns (2.53× faster) | 1.77 ns (69.4× faster) | 4.32 ns (124× faster) | 184 ns (3.5× faster) | 236 ns (2.94× faster) | 246 ns (2.8× faster) | 1.92 µs (5.27× faster) | 871 ns (5.8× faster) | 32.0 MiB |
| Doublets Split Volatile | 119 ns (13.1× faster) | 3.46 ns (34.5× faster) | 4.47 ns (119× faster) | 55.3 ns (11.5× faster) | 28.1 ns (24.7× faster) | 28.9 ns (23.6× faster) | 236 ns (12.1× faster) | 1.07 µs (1.76× faster) | — |
| Doublets Split NonVolatile | 110 ns (17.5× faster) | 3.74 ns (32.9× faster) | 3.89 ns (138× faster) | 53.3 ns (12.1× faster) | 27.3 ns (25.3× faster) | 28.3 ns (24.3× faster) | 233 ns (43.3× faster) | 1.05 µs (4.82× faster) | 40.0 MiB |

##### 1,000,000 links

_3 repetitions after a warm-up, median time per operation. SQLite 3.54.1; doublets 0.21.0; rustc 1.100.1 (20ddd0171 2026-11-25). Ubuntu 26.04.1 LTS, AMD EPYC 7763 64-Core Processor, 4 cores, 16 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47711986012) on 2026-12-06._

| Storage | Create | Read all | Read by id | Search (from, to) | Read by from | Read by to | Update | Delete | File size |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SQLite Memory | 2.15 µs | 116 ns | 741 ns | 829 ns | 875 ns | 905 ns | 5.55 µs | 3.63 µs | — |
| SQLite File | 5.55 µs | 119 ns | 1.78 µs | 1.78 µs | 1.83 µs | 1.82 µs | 18.1 µs | 10.2 µs | 48.2 MiB |
| Doublets United Volatile | 1.71 µs (1.26× faster) | 2.11 ns (54.7× faster) | 21.5 ns (34.5× faster) | 519 ns (1.6× faster) | 724 ns (1.21× faster) | 743 ns (1.22× faster) | 4.88 µs (1.14× faster) | 1.99 µs (1.83× faster) | — |
| Doublets United NonVolatile | 1.41 µs (3.93× faster) | 2.17 ns (54.9× faster) | 22.1 ns (80.4× faster) | 463 ns (3.84× faster) | 661 ns (2.76× faster) | 626 ns (2.91× faster) | 5.1 µs (3.55× faster) | 1.95 µs (5.22× faster) | 32.0 MiB |
| Doublets Split Volatile | 226 ns (9.52× faster) | 3.72 ns (31.1× faster) | 24.1 ns (30.8× faster) | 156 ns (5.32× faster) | 106 ns (8.26× faster) | 112 ns (8.05× faster) | 608 ns (9.12× faster) | 2.34 µs (1.55× faster) | — |
| Doublets Split NonVolatile | 192 ns (29× faster) | 4.01 ns (29.7× faster) | 24 ns (74.1× faster) | 153 ns (11.6× faster) | 96.9 ns (18.9× faster) | 96.6 ns (18.9× faster) | 549 ns (33× faster) | 2.04 µs (4.98× faster) | 40.0 MiB |

##### 10,000,000 links

_1 repetition after a warm-up, median time per operation. SQLite 3.54.1; doublets 0.21.0; rustc 1.100.1 (20ddd0171 2026-11-25). Ubuntu 26.04.1 LTS, AMD EPYC 9V74 80-Core Processor, 4 cores, 16 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47711986012) on 2026-12-06._

| Storage | Create | Read all | Read by id | Search (from, to) | Read by from | Read by to | Update | Delete | File size |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SQLite Memory | 3.3 µs | 94.5 ns | 1.5 µs | 1.55 µs | 1.51 µs | 1.52 µs | 9.85 µs | 6.62 µs | — |
| SQLite File | 8.82 µs | 97.1 ns | 2.04 µs | 2.36 µs | 2.24 µs | 2.24 µs | 23.4 µs | 14.2 µs | 501.0 MiB |
| Doublets United Volatile | 3.84 µs (1.16× slower) | 1.48 ns (63.7× faster) | 32.5 ns (46.1× faster) | 1.51 µs (≈ same) | 1.83 µs (1.21× slower) | 1.74 µs (1.15× slower) | 10.9 µs (1.11× slower) | 5.19 µs (1.28× faster) | — |
| Doublets United NonVolatile | 3.81 µs (2.32× faster) | 1.47 ns (65.9× faster) | 31 ns (66× faster) | 1.3 µs (1.82× faster) | 1.63 µs (1.37× faster) | 1.67 µs (1.34× faster) | 10.2 µs (2.3× faster) | 4.7 µs (3.03× faster) | 320.0 MiB |
| Doublets Split Volatile | 423 ns (7.8× faster) | 2.8 ns (33.8× faster) | 28.7 ns (52.2× faster) | 235 ns (6.59× faster) | 167 ns (9.09× faster) | 168 ns (9.04× faster) | 901 ns (10.9× faster) | 4.22 µs (1.57× faster) | — |
| Doublets Split NonVolatile | 503 ns (17.5× faster) | 2.78 ns (34.9× faster) | 28.6 ns (71.5× faster) | 232 ns (10.1× faster) | 168 ns (13.3× faster) | 173 ns (12.9× faster) | 890 ns (26.3× faster) | 4.85 µs (2.93× faster) | 400.0 MiB |

![Rust doublets vs SQLite, 32 bit, links, linear scale](docs/benchmarks/links-rust-32-linear.png)

![Rust doublets vs SQLite, 32 bit, links, log scale](docs/benchmarks/links-rust-32.png)

#### 64 bit address/id space benchmarks

##### 100,000 links

_10 repetitions after a warm-up, median time per operation. SQLite 3.54.1; doublets 0.21.0; rustc 1.100.1 (20ddd0171 2026-11-25). Ubuntu 26.04.1 LTS, AMD EPYC 7763 64-Core Processor, 4 cores, 16 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47711986012) on 2026-12-06._

| Storage | Create | Read all | Read by id | Search (from, to) | Read by from | Read by to | Update | Delete | File size |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SQLite Memory | 1.57 µs | 117 ns | 539 ns | 635 ns | 710 ns | 691 ns | 2.87 µs | 1.9 µs | — |
| SQLite File | 1.9 µs | 121 ns | 543 ns | 650 ns | 708 ns | 697 ns | 10.1 µs | 5 µs | 4.4 MiB |
| Doublets United Volatile | 853 ns (1.84× faster) | 2.61 ns (44.9× faster) | 3.63 ns (148× faster) | 206 ns (3.09× faster) | 281 ns (2.53× faster) | 284 ns (2.44× faster) | 2.14 µs (1.34× faster) | 977 ns (1.95× faster) | — |
| Doublets United NonVolatile | 801 ns (2.37× faster) | 2.45 ns (49.2× faster) | 3.51 ns (154× faster) | 194 ns (3.35× faster) | 250 ns (2.83× faster) | 257 ns (2.71× faster) | 2.03 µs (4.95× faster) | 912 ns (5.48× faster) | 64.0 MiB |
| Doublets Split Volatile | 142 ns (11.1× faster) | 4.22 ns (27.7× faster) | 8.67 ns (62.2× faster) | 55.7 ns (11.4× faster) | 28.7 ns (24.8× faster) | 29.9 ns (23.1× faster) | 258 ns (11.1× faster) | 1.13 µs (1.67× faster) | — |
| Doublets Split NonVolatile | 142 ns (13.4× faster) | 4.19 ns (28.8× faster) | 8.09 ns (67.1× faster) | 53.4 ns (12.2× faster) | 27.5 ns (25.8× faster) | 28.9 ns (24.1× faster) | 251 ns (40× faster) | 1.08 µs (4.64× faster) | 80.0 MiB |

##### 1,000,000 links

_3 repetitions after a warm-up, median time per operation. SQLite 3.54.1; doublets 0.21.0; rustc 1.100.1 (20ddd0171 2026-11-25). Ubuntu 26.04.1 LTS, AMD EPYC 7763 64-Core Processor, 4 cores, 16 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47711986012) on 2026-12-06._

| Storage | Create | Read all | Read by id | Search (from, to) | Read by from | Read by to | Update | Delete | File size |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SQLite Memory | 2.06 µs | 115 ns | 704 ns | 856 ns | 872 ns | 863 ns | 5.16 µs | 3.55 µs | — |
| SQLite File | 5.6 µs | 118 ns | 1.77 µs | 1.75 µs | 1.79 µs | 1.79 µs | 18.2 µs | 10.2 µs | 48.2 MiB |
| Doublets United Volatile | 2.12 µs (≈ same) | 3.43 ns (33.4× faster) | 23.3 ns (30.3× faster) | 762 ns (1.12× faster) | 1.02 µs (1.17× slower) | 1.03 µs (1.19× slower) | 7.01 µs (1.36× slower) | 3 µs (1.18× faster) | — |
| Doublets United NonVolatile | 1.74 µs (3.22× faster) | 3.65 ns (32.3× faster) | 23.3 ns (75.8× faster) | 645 ns (2.71× faster) | 907 ns (1.98× faster) | 968 ns (1.85× faster) | 5.95 µs (3.05× faster) | 2.6 µs (3.91× faster) | 64.0 MiB |
| Doublets Split Volatile | 267 ns (7.71× faster) | 4.93 ns (23.3× faster) | 30.3 ns (23.2× faster) | 177 ns (4.83× faster) | 139 ns (6.27× faster) | 151 ns (5.7× faster) | 757 ns (6.82× faster) | 2.78 µs (1.28× faster) | — |
| Doublets Split NonVolatile | 249 ns (22.5× faster) | 4.89 ns (24.1× faster) | 29.9 ns (59.1× faster) | 172 ns (10.2× faster) | 137 ns (13.1× faster) | 138 ns (13× faster) | 708 ns (25.6× faster) | 2.53 µs (4.01× faster) | 80.0 MiB |

##### 10,000,000 links

_1 repetition after a warm-up, median time per operation. SQLite 3.54.1; doublets 0.21.0; rustc 1.100.1 (20ddd0171 2026-11-25). Ubuntu 26.04.1 LTS, INTEL(R) XEON(R) PLATINUM 8573C, 4 cores, 16 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47711986012) on 2026-12-06._

| Storage | Create | Read all | Read by id | Search (from, to) | Read by from | Read by to | Update | Delete | File size |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SQLite Memory | 3.86 µs | 99.9 ns | 1.67 µs | 1.76 µs | 1.78 µs | 1.8 µs | 10.6 µs | 7.02 µs | — |
| SQLite File | 7.25 µs | 104 ns | 1.82 µs | 2.06 µs | 2.02 µs | 1.99 µs | 18.4 µs | 11.2 µs | 501.0 MiB |
| Doublets United Volatile | 4.32 µs (1.12× slower) | 7.02 ns (14.2× faster) | 28.2 ns (59.3× faster) | 1.71 µs (≈ same) | 1.93 µs (1.08× slower) | 2.33 µs (1.3× slower) | 12.1 µs (1.14× slower) | 5.62 µs (1.25× faster) | — |
| Doublets United NonVolatile | 4.52 µs (1.6× faster) | 6.94 ns (15× faster) | 24.7 ns (73.9× faster) | 1.67 µs (1.24× faster) | 1.9 µs (1.06× faster) | 1.93 µs (≈ same) | 12.9 µs (1.42× faster) | 6.23 µs (1.8× faster) | 640.0 MiB |
| Doublets Split Volatile | 468 ns (8.25× faster) | 7.75 ns (12.9× faster) | 33.3 ns (50.3× faster) | 212 ns (8.31× faster) | 141 ns (12.7× faster) | 148 ns (12.1× faster) | 899 ns (11.8× faster) | 5.64 µs (1.24× faster) | — |
| Doublets Split NonVolatile | 659 ns (11× faster) | 7.61 ns (13.7× faster) | 32.9 ns (55.5× faster) | 209 ns (9.85× faster) | 138 ns (14.7× faster) | 140 ns (14.2× faster) | 857 ns (21.4× faster) | 5.94 µs (1.89× faster) | 800.0 MiB |

![Rust doublets vs SQLite, 64 bit, links, linear scale](docs/benchmarks/links-rust-64-linear.png)

![Rust doublets vs SQLite, 64 bit, links, log scale](docs/benchmarks/links-rust-64.png)

### C# doublets vs SQLite

#### 32 bit address/id space benchmarks

##### 100,000 links

_10 repetitions after a warm-up, median time per operation. SQLite 3.54.1; Platform.Data.Doublets 1.0.1; .NET SDK 11.0.100. Ubuntu 26.04.1 LTS, INTEL(R) XEON(R) PLATINUM 8573C, 4 cores, 16 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47711986012) on 2026-12-06._

| Storage | Create | Read all | Read by id | Search (from, to) | Read by from | Read by to | Update | Delete | File size |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SQLite Memory | 2.4 µs | 474 ns | 1.22 µs | 1.46 µs | 1.53 µs | 1.53 µs | 4.09 µs | 2.82 µs | — |
| SQLite File | 2.75 µs | 476 ns | 1.22 µs | 1.46 µs | 1.53 µs | 1.54 µs | 9.17 µs | 5.11 µs | 4.4 MiB |
| SystemDataSQLite Memory | 2.27 µs (1.06× faster) | 287 ns (1.65× faster) | 1.16 µs (≈ same) | 1.62 µs (1.11× slower) | 1.4 µs (1.09× faster) | 1.61 µs (1.05× slower) | 3.91 µs (≈ same) | 2.8 µs (≈ same) | — |
| SystemDataSQLite File | 2.61 µs (1.05× faster) | 288 ns (1.65× faster) | 1.16 µs (≈ same) | 1.61 µs (1.1× slower) | 1.42 µs (1.07× faster) | 1.61 µs (≈ same) | 9.01 µs (≈ same) | 5.12 µs (≈ same) | 4.4 MiB |
| Doublets United Volatile | 1.04 µs (2.31× faster) | 12.3 ns (38.6× faster) | 80.3 ns (15.1× faster) | 297 ns (4.9× faster) | 344 ns (4.46× faster) | 413 ns (3.69× faster) | 2.19 µs (1.87× faster) | 1.14 µs (2.47× faster) | — |
| Doublets United NonVolatile | 1.07 µs (2.58× faster) | 12.5 ns (38.2× faster) | 77.8 ns (15.6× faster) | 294 ns (4.98× faster) | 335 ns (4.56× faster) | 401 ns (3.84× faster) | 2.16 µs (4.24× faster) | 1.09 µs (4.68× faster) | 32.0 MiB |
| Doublets Split Volatile | 255 ns (9.43× faster) | 12.1 ns (39.2× faster) | 103 ns (11.8× faster) | 128 ns (11.4× faster) | 134 ns (11.5× faster) | 133 ns (11.4× faster) | 241 ns (17× faster) | 321 ns (8.79× faster) | — |
| Doublets Split NonVolatile | 266 ns (10.3× faster) | 11.9 ns (39.9× faster) | 102 ns (11.9× faster) | 127 ns (11.6× faster) | 134 ns (11.4× faster) | 133 ns (11.5× faster) | 240 ns (38.2× faster) | 305 ns (16.8× faster) | 40.0 MiB |

##### 1,000,000 links

_3 repetitions after a warm-up, median time per operation. SQLite 3.54.1; Platform.Data.Doublets 1.0.1; .NET SDK 11.0.100. Ubuntu 26.04.1 LTS, AMD EPYC 9V45 96-Core Processor, 4 cores, 16 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47711986012) on 2026-12-06._

| Storage | Create | Read all | Read by id | Search (from, to) | Read by from | Read by to | Update | Delete | File size |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SQLite Memory | 2 µs | 352 ns | 1.05 µs | 1.26 µs | 1.29 µs | 1.28 µs | 5.83 µs | 4.15 µs | — |
| SQLite File | 4.72 µs | 299 ns | 1.89 µs | 1.9 µs | 1.95 µs | 1.92 µs | 14.2 µs | 8.28 µs | 48.2 MiB |
| SystemDataSQLite Memory | 2.03 µs (≈ same) | 179 ns (1.97× faster) | 1.09 µs (≈ same) | 1.3 µs (≈ same) | 1.32 µs (≈ same) | 1.31 µs (≈ same) | 5.77 µs (≈ same) | 4.23 µs (≈ same) | — |
| SystemDataSQLite File | 4.8 µs (≈ same) | 178 ns (1.68× faster) | 1.94 µs (≈ same) | 1.97 µs (≈ same) | 1.98 µs (≈ same) | 1.98 µs (≈ same) | 14.2 µs (≈ same) | 8.37 µs (≈ same) | 48.2 MiB |
| Doublets United Volatile | 1.41 µs (1.42× faster) | 6.5 ns (54.1× faster) | 166 ns (6.36× faster) | 456 ns (2.77× faster) | 684 ns (1.89× faster) | 759 ns (1.69× faster) | 3.58 µs (1.63× faster) | 1.54 µs (2.7× faster) | — |
| Doublets United NonVolatile | 1.16 µs (4.05× faster) | 6.53 ns (45.8× faster) | 148 ns (12.7× faster) | 570 ns (3.34× faster) | 590 ns (3.3× faster) | 572 ns (3.35× faster) | 3.38 µs (4.21× faster) | 1.47 µs (5.64× faster) | 32.0 MiB |
| Doublets Split Volatile | 278 ns (7.18× faster) | 6.01 ns (58.5× faster) | 205 ns (5.14× faster) | 301 ns (4.18× faster) | 302 ns (4.28× faster) | 286 ns (4.48× faster) | 498 ns (11.7× faster) | 426 ns (9.74× faster) | — |
| Doublets Split NonVolatile | 323 ns (14.6× faster) | 7.12 ns (42.1× faster) | 189 ns (10× faster) | 292 ns (6.52× faster) | 274 ns (7.1× faster) | 259 ns (7.41× faster) | 462 ns (30.8× faster) | 421 ns (19.7× faster) | 40.0 MiB |

##### 10,000,000 links

_1 repetition after a warm-up, median time per operation. SQLite 3.54.1; Platform.Data.Doublets 1.0.1; .NET SDK 11.0.100. Ubuntu 26.04.1 LTS, AMD EPYC 7763 64-Core Processor, 4 cores, 16 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47711986012) on 2026-12-06._

| Storage | Create | Read all | Read by id | Search (from, to) | Read by from | Read by to | Update | Delete | File size |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SQLite Memory | 4.19 µs | 356 ns | 2.06 µs | 2.27 µs | 2.34 µs | 2.31 µs | 9.58 µs | 6.74 µs | — |
| SQLite File | 10.5 µs | 355 ns | 3.02 µs | 3.51 µs | 3.43 µs | 3.41 µs | 26.2 µs | 15.7 µs | 501.0 MiB |
| SystemDataSQLite Memory | 4.36 µs (≈ same) | 302 ns (1.18× faster) | 2.46 µs (1.2× slower) | 2.6 µs (1.14× slower) | 2.63 µs (1.13× slower) | 2.61 µs (1.13× slower) | 9.88 µs (≈ same) | 6.83 µs (≈ same) | — |
| SystemDataSQLite File | 10.5 µs (≈ same) | 304 ns (1.17× faster) | 3.26 µs (1.08× slower) | 3.74 µs (1.06× slower) | 3.71 µs (1.08× slower) | 3.68 µs (1.08× slower) | 25.9 µs (≈ same) | 15.9 µs (≈ same) | 501.0 MiB |
| Doublets United Volatile | 3.55 µs (1.18× faster) | 12.3 ns (28.9× faster) | 210 ns (9.81× faster) | 1.45 µs (1.57× faster) | 1.87 µs (1.25× faster) | 1.63 µs (1.42× faster) | 8.59 µs (1.12× faster) | 3.92 µs (1.72× faster) | — |
| Doublets United NonVolatile | 3.76 µs (2.8× faster) | 13.1 ns (27.2× faster) | 192 ns (15.7× faster) | 1.56 µs (2.26× faster) | 1.85 µs (1.86× faster) | 1.76 µs (1.94× faster) | 9.31 µs (2.82× faster) | 4.31 µs (3.63× faster) | 320.0 MiB |
| Doublets Split Volatile | 509 ns (8.24× faster) | 11.9 ns (30× faster) | 336 ns (6.13× faster) | 494 ns (4.6× faster) | 352 ns (6.64× faster) | 352 ns (6.56× faster) | 945 ns (10.1× faster) | 769 ns (8.77× faster) | — |
| Doublets Split NonVolatile | 795 ns (13.2× faster) | 12.1 ns (29.3× faster) | 345 ns (8.74× faster) | 493 ns (7.12× faster) | 350 ns (9.8× faster) | 361 ns (9.46× faster) | 1.02 µs (25.8× faster) | 805 ns (19.4× faster) | 400.0 MiB |

![C# doublets vs SQLite, 32 bit, links, linear scale](docs/benchmarks/links-csharp-32-linear.png)

![C# doublets vs SQLite, 32 bit, links, log scale](docs/benchmarks/links-csharp-32.png)

#### 64 bit address/id space benchmarks

##### 100,000 links

_10 repetitions after a warm-up, median time per operation. SQLite 3.54.1; Platform.Data.Doublets 1.0.1; .NET SDK 11.0.100. Ubuntu 26.04.1 LTS, AMD EPYC 9V45 96-Core Processor, 4 cores, 16 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47711986012) on 2026-12-06._

| Storage | Create | Read all | Read by id | Search (from, to) | Read by from | Read by to | Update | Delete | File size |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SQLite Memory | 1.53 µs | 304 ns | 820 ns | 987 ns | 1.02 µs | 1.01 µs | 2.6 µs | 1.71 µs | — |
| SQLite File | 1.84 µs | 311 ns | 827 ns | 1.01 µs | 1.03 µs | 1.06 µs | 8.48 µs | 4.29 µs | 4.4 MiB |
| SystemDataSQLite Memory | 1.52 µs (≈ same) | 174 ns (1.74× faster) | 847 ns (≈ same) | 1.04 µs (1.05× slower) | 1.05 µs (≈ same) | 1.01 µs (≈ same) | 2.47 µs (1.05× faster) | 1.8 µs (≈ same) | — |
| SystemDataSQLite File | 1.87 µs (≈ same) | 179 ns (1.73× faster) | 856 ns (≈ same) | 1.01 µs (≈ same) | 1.05 µs (≈ same) | 997 ns (≈ same) | 8.29 µs (≈ same) | 4.42 µs (≈ same) | 4.4 MiB |
| Doublets United Volatile | 771 ns (1.98× faster) | 6.45 ns (47.1× faster) | 41.1 ns (20× faster) | 190 ns (5.19× faster) | 222 ns (4.58× faster) | 294 ns (3.42× faster) | 1.66 µs (1.56× faster) | 781 ns (2.19× faster) | — |
| Doublets United NonVolatile | 779 ns (2.36× faster) | 6.09 ns (51× faster) | 39.3 ns (21.1× faster) | 186 ns (5.4× faster) | 215 ns (4.78× faster) | 281 ns (3.76× faster) | 1.61 µs (5.27× faster) | 739 ns (5.8× faster) | 64.0 MiB |
| Doublets Split Volatile | 149 ns (10.2× faster) | 5.94 ns (51.2× faster) | 55.7 ns (14.7× faster) | 74.4 ns (13.3× faster) | 76.5 ns (13.3× faster) | 72.3 ns (13.9× faster) | 144 ns (18× faster) | 181 ns (9.46× faster) | — |
| Doublets Split NonVolatile | 158 ns (11.6× faster) | 5.35 ns (58.1× faster) | 51.1 ns (16.2× faster) | 67.3 ns (14.9× faster) | 63.1 ns (16.3× faster) | 63.2 ns (16.7× faster) | 139 ns (61.1× faster) | 160 ns (26.9× faster) | 80.0 MiB |

##### 1,000,000 links

_3 repetitions after a warm-up, median time per operation. SQLite 3.54.1; Platform.Data.Doublets 1.0.1; .NET SDK 11.0.100. Ubuntu 26.04.1 LTS, AMD EPYC 9V45 96-Core Processor, 4 cores, 16 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47711986012) on 2026-12-06._

| Storage | Create | Read all | Read by id | Search (from, to) | Read by from | Read by to | Update | Delete | File size |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SQLite Memory | 2.45 µs | 308 ns | 1.35 µs | 1.58 µs | 1.62 µs | 1.63 µs | 7.82 µs | 5.49 µs | — |
| SQLite File | 4.98 µs | 307 ns | 2.01 µs | 2.05 µs | 2.11 µs | 2.12 µs | 14.8 µs | 8.59 µs | 48.2 MiB |
| SystemDataSQLite Memory | 2.56 µs (≈ same) | 184 ns (1.68× faster) | 1.47 µs (1.09× slower) | 1.7 µs (1.08× slower) | 1.67 µs (≈ same) | 1.6 µs (≈ same) | 7.4 µs (1.06× faster) | 5.33 µs (≈ same) | — |
| SystemDataSQLite File | 4.84 µs (≈ same) | 180 ns (1.71× faster) | 2.02 µs (≈ same) | 2.1 µs (≈ same) | 2.17 µs (≈ same) | 2.14 µs (≈ same) | 14.9 µs (≈ same) | 8.52 µs (≈ same) | 48.2 MiB |
| Doublets United Volatile | 2.19 µs (1.11× faster) | 6.4 ns (48.1× faster) | 164 ns (8.24× faster) | 859 ns (1.84× faster) | 1.14 µs (1.41× faster) | 1.09 µs (1.49× faster) | 6.01 µs (1.3× faster) | 2.53 µs (2.17× faster) | — |
| Doublets United NonVolatile | 2.34 µs (2.13× faster) | 6.37 ns (48.2× faster) | 167 ns (12× faster) | 761 ns (2.7× faster) | 1 µs (2.11× faster) | 965 ns (2.19× faster) | 5.64 µs (2.63× faster) | 2.38 µs (3.61× faster) | 64.0 MiB |
| Doublets Split Volatile | 375 ns (6.51× faster) | 6.28 ns (49.1× faster) | 308 ns (4.4× faster) | 465 ns (3.4× faster) | 329 ns (4.92× faster) | 332 ns (4.9× faster) | 727 ns (10.7× faster) | 620 ns (8.85× faster) | — |
| Doublets Split NonVolatile | 402 ns (12.4× faster) | 6.65 ns (46.2× faster) | 301 ns (6.66× faster) | 456 ns (4.51× faster) | 327 ns (6.45× faster) | 323 ns (6.54× faster) | 701 ns (21.2× faster) | 594 ns (14.5× faster) | 80.0 MiB |

##### 10,000,000 links

_1 repetition after a warm-up, median time per operation. SQLite 3.54.1; Platform.Data.Doublets 1.0.1; .NET SDK 11.0.100. Ubuntu 26.04.1 LTS, AMD EPYC 9V74 80-Core Processor, 4 cores, 16 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47711986012) on 2026-12-06._

| Storage | Create | Read all | Read by id | Search (from, to) | Read by from | Read by to | Update | Delete | File size |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SQLite Memory | 4.65 µs | 386 ns | 2.26 µs | 2.49 µs | 2.58 µs | 2.53 µs | 10.8 µs | 8.17 µs | — |
| SQLite File | 12.5 µs | 391 ns | 3.55 µs | 4.2 µs | 4.06 µs | 3.92 µs | 30.5 µs | 18.5 µs | 501.0 MiB |
| SystemDataSQLite Memory | 4.73 µs (≈ same) | 293 ns (1.32× faster) | 2.34 µs (≈ same) | 2.69 µs (1.08× slower) | 2.65 µs (≈ same) | 2.63 µs (≈ same) | 10.5 µs (≈ same) | 7.71 µs (1.06× faster) | — |
| SystemDataSQLite File | 12.4 µs (≈ same) | 296 ns (1.32× faster) | 3.63 µs (≈ same) | 4.29 µs (≈ same) | 4.17 µs (≈ same) | 4.14 µs (1.06× slower) | 30.7 µs (≈ same) | 18.8 µs (≈ same) | 501.0 MiB |
| Doublets United Volatile | 4.41 µs (1.05× faster) | 16.9 ns (22.8× faster) | 221 ns (10.2× faster) | 1.73 µs (1.44× faster) | 2.15 µs (1.2× faster) | 2.2 µs (1.15× faster) | 11 µs (≈ same) | 5.08 µs (1.61× faster) | — |
| Doublets United NonVolatile | 5.61 µs (2.22× faster) | 15.3 ns (25.5× faster) | 218 ns (16.3× faster) | 1.93 µs (2.17× faster) | 2.31 µs (1.76× faster) | 2.17 µs (1.81× faster) | 12.7 µs (2.4× faster) | 6.37 µs (2.9× faster) | 640.0 MiB |
| Doublets Split Volatile | 609 ns (7.64× faster) | 13.6 ns (28.4× faster) | 391 ns (5.77× faster) | 599 ns (4.17× faster) | 406 ns (6.37× faster) | 422 ns (6.01× faster) | 1.03 µs (10.5× faster) | 890 ns (9.17× faster) | — |
| Doublets Split NonVolatile | 1.44 µs (8.66× faster) | 13.6 ns (28.7× faster) | 400 ns (8.86× faster) | 612 ns (6.86× faster) | 409 ns (9.94× faster) | 448 ns (8.76× faster) | 1.11 µs (27.4× faster) | 850 ns (21.7× faster) | 800.0 MiB |

![C# doublets vs SQLite, 64 bit, links, linear scale](docs/benchmarks/links-csharp-64-linear.png)

![C# doublets vs SQLite, 64 bit, links, log scale](docs/benchmarks/links-csharp-64.png)

## Doublets vs SQLite as storage for objects

### Rust doublets vs SQLite

#### 32 bit address/id space benchmarks

##### 100,000 blog posts

_5 repetitions after a warm-up, median time per operation. SQLite 3.54.1; doublets 0.21.0; rustc 1.100.1 (20ddd0171 2026-11-25). Ubuntu 26.04.1 LTS, AMD EPYC 9V74 80-Core Processor, 4 cores, 16 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47711986012) on 2026-12-06._

| Storage | Create | Read all | Read by id | Delete | File size |
| --- | ---: | ---: | ---: | ---: | ---: |
| SQLite Memory | 988 ns | 525 ns | 1.35 µs | 1.81 µs | — |
| SQLite File | 4.48 µs | 559 ns | 2.31 µs | 11.5 µs | 78.3 MiB |
| Doublets United Volatile Cached | 8.86 µs (8.97× slower) | 1.29 µs (2.46× slower) | 2.13 µs (1.58× slower) | 10.9 µs (6.06× slower) | — |
| Doublets United Volatile Uncached | 88.1 µs (89.2× slower) | 7.59 µs (14.5× slower) | 8.83 µs (6.55× slower) | 11.4 µs (6.3× slower) | — |
| Doublets United NonVolatile Cached | 9.04 µs (2.02× slower) | 1.34 µs (2.4× slower) | 2.13 µs (1.08× faster) | 11.4 µs (≈ same) | 32.0 MiB |
| Doublets United NonVolatile Uncached | 88.3 µs (19.7× slower) | 7.75 µs (13.9× slower) | 9.11 µs (3.94× slower) | 12.3 µs (1.07× slower) | 32.0 MiB |
| Doublets Split Volatile Cached | 4.99 µs (5.05× slower) | 625 ns (1.19× slower) | 717 ns (1.88× faster) | 4.79 µs (2.65× slower) | — |
| Doublets Split Volatile Uncached | 28.4 µs (28.7× slower) | 10.2 µs (19.5× slower) | 10.6 µs (7.86× slower) | 4.97 µs (2.75× slower) | — |
| Doublets Split NonVolatile Cached | 5.46 µs (1.22× slower) | 644 ns (1.15× slower) | 697 ns (3.31× faster) | 5.52 µs (2.09× faster) | 40.0 MiB |
| Doublets Split NonVolatile Uncached | 27.7 µs (6.17× slower) | 11 µs (19.6× slower) | 11.3 µs (4.9× slower) | 5.14 µs (2.25× faster) | 40.0 MiB |

##### 1,000,000 blog posts

_1 repetition after a warm-up, median time per operation. SQLite 3.54.1; doublets 0.21.0; rustc 1.100.1 (20ddd0171 2026-11-25). Ubuntu 26.04.1 LTS, AMD EPYC 7763 64-Core Processor, 4 cores, 16 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47711986012) on 2026-12-06._

| Storage | Create | Read all | Read by id | Delete | File size |
| --- | ---: | ---: | ---: | ---: | ---: |
| SQLite Memory | 1.3 µs | 583 ns | 1.91 µs | 2.63 µs | — |
| SQLite File | 3.29 µs | 620 ns | 3.49 µs | 10.1 µs | 783.2 MiB |
| Doublets United Volatile Cached | 15 µs (11.5× slower) | 1.59 µs (2.73× slower) | 3.12 µs (1.64× slower) | 19.2 µs (7.28× slower) | — |
| Doublets United Volatile Uncached | 146 µs (112× slower) | 10 µs (17.2× slower) | 11.9 µs (6.23× slower) | 18.7 µs (7.11× slower) | — |
| Doublets United NonVolatile Cached | 16 µs (4.87× slower) | 1.62 µs (2.61× slower) | 3.08 µs (1.13× faster) | 20.4 µs (2.02× slower) | 320.0 MiB |
| Doublets United NonVolatile Uncached | 153 µs (46.4× slower) | 10.2 µs (16.4× slower) | 12 µs (3.43× slower) | 18.9 µs (1.87× slower) | 320.0 MiB |
| Doublets Split Volatile Cached | 8.72 µs (6.7× slower) | 845 ns (1.45× slower) | 974 ns (1.96× faster) | 10.5 µs (3.98× slower) | — |
| Doublets Split Volatile Uncached | 49.4 µs (38× slower) | 13.4 µs (23× slower) | 14.1 µs (7.42× slower) | 10.6 µs (4.01× slower) | — |
| Doublets Split NonVolatile Cached | 9.87 µs (3× slower) | 824 ns (1.33× slower) | 996 ns (3.5× faster) | 10.3 µs (≈ same) | 400.0 MiB |
| Doublets Split NonVolatile Uncached | 53.6 µs (16.3× slower) | 14.4 µs (23.2× slower) | 14.9 µs (4.28× slower) | 11.8 µs (1.17× slower) | 400.0 MiB |

![Rust doublets vs SQLite, 32 bit, objects, linear scale](docs/benchmarks/objects-rust-32-linear.png)

![Rust doublets vs SQLite, 32 bit, objects, log scale](docs/benchmarks/objects-rust-32.png)

#### 64 bit address/id space benchmarks

##### 100,000 blog posts

_5 repetitions after a warm-up, median time per operation. SQLite 3.54.1; doublets 0.21.0; rustc 1.100.1 (20ddd0171 2026-11-25). Ubuntu 26.04.1 LTS, INTEL(R) XEON(R) PLATINUM 8573C, 4 cores, 16 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47711986012) on 2026-12-06._

| Storage | Create | Read all | Read by id | Delete | File size |
| --- | ---: | ---: | ---: | ---: | ---: |
| SQLite Memory | 959 ns | 498 ns | 1.42 µs | 1.57 µs | — |
| SQLite File | 4.31 µs | 529 ns | 1.8 µs | 10.8 µs | 78.3 MiB |
| Doublets United Volatile Cached | 10.3 µs (10.8× slower) | 1.49 µs (2.98× slower) | 2.34 µs (1.65× slower) | 11.2 µs (7.15× slower) | — |
| Doublets United Volatile Uncached | 130 µs (136× slower) | 9.73 µs (19.5× slower) | 11.3 µs (7.9× slower) | 10.9 µs (6.91× slower) | — |
| Doublets United NonVolatile Cached | 10 µs (2.33× slower) | 1.45 µs (2.75× slower) | 2.28 µs (1.27× slower) | 10.2 µs (≈ same) | 64.0 MiB |
| Doublets United NonVolatile Uncached | 131 µs (30.5× slower) | 9.75 µs (18.4× slower) | 11.3 µs (6.27× slower) | 10.5 µs (≈ same) | 64.0 MiB |
| Doublets Split Volatile Cached | 5.65 µs (5.89× slower) | 835 ns (1.68× slower) | 822 ns (1.73× faster) | 5.36 µs (3.41× slower) | — |
| Doublets Split Volatile Uncached | 42.9 µs (44.7× slower) | 16.6 µs (33.4× slower) | 17.2 µs (12.1× slower) | 5.14 µs (3.27× slower) | — |
| Doublets Split NonVolatile Cached | 4.98 µs (1.15× slower) | 785 ns (1.48× slower) | 728 ns (2.47× faster) | 4.59 µs (2.35× faster) | 80.0 MiB |
| Doublets Split NonVolatile Uncached | 42.5 µs (9.86× slower) | 16.6 µs (31.4× slower) | 17.2 µs (9.58× slower) | 4.78 µs (2.26× faster) | 80.0 MiB |

##### 1,000,000 blog posts

_1 repetition after a warm-up, median time per operation. SQLite 3.54.1; doublets 0.21.0; rustc 1.100.1 (20ddd0171 2026-11-25). Ubuntu 26.04.1 LTS, AMD EPYC 9V74 80-Core Processor, 4 cores, 16 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47711986012) on 2026-12-06._

| Storage | Create | Read all | Read by id | Delete | File size |
| --- | ---: | ---: | ---: | ---: | ---: |
| SQLite Memory | 1.06 µs | 550 ns | 1.78 µs | 2.57 µs | — |
| SQLite File | 5.39 µs | 520 ns | 3.41 µs | 16.9 µs | 783.2 MiB |
| Doublets United Volatile Cached | 14.6 µs (13.8× slower) | 1.95 µs (3.55× slower) | 3.92 µs (2.19× slower) | 21.7 µs (8.47× slower) | — |
| Doublets United Volatile Uncached | 143 µs (135× slower) | 8.38 µs (15.2× slower) | 10.8 µs (6.08× slower) | 22 µs (8.59× slower) | — |
| Doublets United NonVolatile Cached | 17.2 µs (3.19× slower) | 1.96 µs (3.77× slower) | 3.89 µs (1.14× slower) | 22.8 µs (1.36× slower) | 640.0 MiB |
| Doublets United NonVolatile Uncached | 148 µs (27.5× slower) | 8.41 µs (16.2× slower) | 11 µs (3.22× slower) | 22.8 µs (1.35× slower) | 640.0 MiB |
| Doublets Split Volatile Cached | 8.32 µs (7.85× slower) | 974 ns (1.77× slower) | 1.19 µs (1.5× faster) | 12.5 µs (4.88× slower) | — |
| Doublets Split Volatile Uncached | 29.8 µs (28.1× slower) | 13.8 µs (25× slower) | 14.4 µs (8.06× slower) | 13.1 µs (5.09× slower) | — |
| Doublets Split NonVolatile Cached | 12.3 µs (2.28× slower) | 1.09 µs (2.09× slower) | 1.23 µs (2.78× faster) | 13.7 µs (1.23× faster) | 800.0 MiB |
| Doublets Split NonVolatile Uncached | 34.3 µs (6.37× slower) | 13.9 µs (26.7× slower) | 14.4 µs (4.23× slower) | 13 µs (1.3× faster) | 800.0 MiB |

![Rust doublets vs SQLite, 64 bit, objects, linear scale](docs/benchmarks/objects-rust-64-linear.png)

![Rust doublets vs SQLite, 64 bit, objects, log scale](docs/benchmarks/objects-rust-64.png)

### C# doublets vs SQLite

#### 32 bit address/id space benchmarks

##### 100,000 blog posts

_5 repetitions after a warm-up, median time per operation. SQLite 3.54.1; Platform.Data.Doublets 1.0.1; .NET SDK 11.0.100. Ubuntu 26.04.1 LTS, AMD EPYC 9V74 80-Core Processor, 4 cores, 16 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47711986012) on 2026-12-06. PostgreSQL 19.0 (Debian 19.0-2.pgdg13+1); Npgsql.EntityFrameworkCore.PostgreSQL 11.0.0.0; EF Core 11.0.0.0._

| Storage | Create | Read all | Read by id | Delete | File size | Server relations |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PostgreSQL EFCore | 395 µs | 3.5 µs | 205 µs | 191 µs | — | 80.3 MiB |
| SQLite Memory | 4.67 µs | 3.38 µs | 4.49 µs | 2.17 µs | — | — |
| SQLite File | 8.08 µs | 3.46 µs | 5.65 µs | 11.8 µs | 78.3 MiB | — |
| SystemDataSQLite Memory | 4.11 µs (1.14× faster) | 3.49 µs (≈ same) | 4.88 µs (1.09× slower) | 1.84 µs (1.18× faster) | — | — |
| SystemDataSQLite File | 7.77 µs (≈ same) | 3.36 µs (≈ same) | 5.9 µs (≈ same) | 11.7 µs (≈ same) | 78.3 MiB | — |
| Doublets United Volatile Cached | 15.9 µs (3.41× slower) | 9.24 µs (2.73× slower) | 5.26 µs (1.17× slower) | 9.24 µs (4.26× slower) | — | — |
| Doublets United Volatile Uncached | 168 µs (36× slower) | 260 µs (76.8× slower) | 273 µs (60.8× slower) | 9.44 µs (4.35× slower) | — | — |
| Doublets United NonVolatile Cached | 16 µs (1.98× slower) | 9.19 µs (2.66× slower) | 5.28 µs (1.07× faster) | 9.42 µs (1.25× faster) | 32.0 MiB | — |
| Doublets United NonVolatile Uncached | 161 µs (19.9× slower) | 248 µs (71.8× slower) | 251 µs (44.4× slower) | 9.42 µs (1.25× faster) | 32.0 MiB | — |
| Doublets Split Volatile Cached | 9.39 µs (2.01× slower) | 9.9 µs (2.92× slower) | 4.52 µs (≈ same) | 5.7 µs (2.63× slower) | — | — |
| Doublets Split Volatile Uncached | 96 µs (20.6× slower) | 325 µs (96.1× slower) | 334 µs (74.4× slower) | 5.86 µs (2.7× slower) | — | — |
| Doublets Split NonVolatile Cached | 11.4 µs (1.41× slower) | 10.7 µs (3.11× slower) | 5.01 µs (1.13× faster) | 7.34 µs (1.61× faster) | 40.0 MiB | — |
| Doublets Split NonVolatile Uncached | 110 µs (13.6× slower) | 339 µs (98× slower) | 345 µs (61.1× slower) | 6.88 µs (1.71× faster) | 40.0 MiB | — |

##### 1,000,000 blog posts

_1 repetition after a warm-up, median time per operation. SQLite 3.54.1; Platform.Data.Doublets 1.0.1; .NET SDK 11.0.100. Ubuntu 26.04.1 LTS, AMD EPYC 7763 64-Core Processor, 4 cores, 16 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47711986012) on 2026-12-07. PostgreSQL 19.0 (Debian 19.0-2.pgdg13+1); Npgsql.EntityFrameworkCore.PostgreSQL 11.0.0.0; EF Core 11.0.0.0._

| Storage | Create | Read all | Read by id | Delete | File size | Server relations |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PostgreSQL EFCore | 568 µs | 5.41 µs | 290 µs | 286 µs | — | 802.9 MiB |
| SQLite Memory | 6.26 µs | 3.82 µs | 5.62 µs | 3 µs | — | — |
| SQLite File | 8.24 µs | 3.89 µs | 7.38 µs | 11.4 µs | 783.2 MiB | — |
| SystemDataSQLite Memory | 4.83 µs (1.29× faster) | 3.72 µs (≈ same) | 5.99 µs (1.07× slower) | 2.81 µs (1.07× faster) | — | — |
| SystemDataSQLite File | 7.33 µs (1.12× faster) | 3.82 µs (≈ same) | 7.71 µs (≈ same) | 13.2 µs (1.15× slower) | 783.2 MiB | — |
| Doublets United Volatile Cached | 22.8 µs (3.64× slower) | 11.9 µs (3.11× slower) | 6.43 µs (1.15× slower) | 15.6 µs (5.2× slower) | — | — |
| Doublets United Volatile Uncached | 231 µs (37× slower) | 330 µs (86.4× slower) | 338 µs (60.2× slower) | 15.6 µs (5.21× slower) | — | — |
| Doublets United NonVolatile Cached | 26.6 µs (3.23× slower) | 12.2 µs (3.13× slower) | 6.52 µs (1.13× faster) | 16.4 µs (1.44× slower) | 320.0 MiB | — |
| Doublets United NonVolatile Uncached | 241 µs (29.3× slower) | 327 µs (84.1× slower) | 328 µs (44.5× slower) | 15.4 µs (1.35× slower) | 320.0 MiB | — |
| Doublets Split Volatile Cached | 14 µs (2.24× slower) | 12.8 µs (3.36× slower) | 6.1 µs (1.09× slower) | 11.1 µs (3.71× slower) | — | — |
| Doublets Split Volatile Uncached | 125 µs (20× slower) | 396 µs (104× slower) | 396 µs (70.5× slower) | 11.1 µs (3.72× slower) | — | — |
| Doublets Split NonVolatile Cached | 17.9 µs (2.17× slower) | 12.8 µs (3.29× slower) | 6.02 µs (1.22× faster) | 11.1 µs (≈ same) | 400.0 MiB | — |
| Doublets Split NonVolatile Uncached | 135 µs (16.4× slower) | 396 µs (102× slower) | 396 µs (53.7× slower) | 11 µs (≈ same) | 400.0 MiB | — |

![C# doublets vs SQLite, 32 bit, objects, linear scale](docs/benchmarks/objects-csharp-32-linear.png)

![C# doublets vs SQLite, 32 bit, objects, log scale](docs/benchmarks/objects-csharp-32.png)

#### 64 bit address/id space benchmarks

##### 100,000 blog posts

_5 repetitions after a warm-up, median time per operation. SQLite 3.54.1; Platform.Data.Doublets 1.0.1; .NET SDK 11.0.100. Ubuntu 26.04.1 LTS, AMD EPYC 7763 64-Core Processor, 4 cores, 16 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47711986012) on 2026-12-06. PostgreSQL 19.0 (Debian 19.0-2.pgdg13+1); Npgsql.EntityFrameworkCore.PostgreSQL 11.0.0.0; EF Core 11.0.0.0._

| Storage | Create | Read all | Read by id | Delete | File size | Server relations |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PostgreSQL EFCore | 576 µs | 4.31 µs | 284 µs | 261 µs | — | 80.3 MiB |
| SQLite Memory | 5.52 µs | 3.83 µs | 5.14 µs | 2.44 µs | — | — |
| SQLite File | 6.35 µs | 3.93 µs | 6.3 µs | 7.84 µs | 78.3 MiB | — |
| SystemDataSQLite Memory | 4.79 µs (1.15× faster) | 3.74 µs (≈ same) | 5.46 µs (1.06× slower) | 2.13 µs (1.14× faster) | — | — |
| SystemDataSQLite File | 5.84 µs (1.09× faster) | 4.55 µs (1.16× slower) | 6.59 µs (≈ same) | 7.84 µs (≈ same) | 78.3 MiB | — |
| Doublets United Volatile Cached | 21.6 µs (3.92× slower) | 12.2 µs (3.18× slower) | 5.74 µs (1.12× slower) | 13.5 µs (5.52× slower) | — | — |
| Doublets United Volatile Uncached | 204 µs (37× slower) | 363 µs (94.7× slower) | 380 µs (74× slower) | 13.5 µs (5.53× slower) | — | — |
| Doublets United NonVolatile Cached | 22.9 µs (3.61× slower) | 12.4 µs (3.15× slower) | 5.98 µs (1.05× faster) | 13.8 µs (1.76× slower) | 64.0 MiB | — |
| Doublets United NonVolatile Uncached | 203 µs (31.9× slower) | 365 µs (92.9× slower) | 370 µs (58.7× slower) | 14 µs (1.79× slower) | 64.0 MiB | — |
| Doublets Split Volatile Cached | 12.3 µs (2.22× slower) | 12.6 µs (3.29× slower) | 5.5 µs (1.07× slower) | 9.11 µs (3.73× slower) | — | — |
| Doublets Split Volatile Uncached | 125 µs (22.6× slower) | 403 µs (105× slower) | 409 µs (79.6× slower) | 9.12 µs (3.74× slower) | — | — |
| Doublets Split NonVolatile Cached | 12.9 µs (2.03× slower) | 12.5 µs (3.19× slower) | 5.18 µs (1.22× faster) | 8.41 µs (1.07× slower) | 80.0 MiB | — |
| Doublets Split NonVolatile Uncached | 127 µs (20× slower) | 406 µs (103× slower) | 414 µs (65.7× slower) | 9.04 µs (1.15× slower) | 80.0 MiB | — |

##### 1,000,000 blog posts

_1 repetition after a warm-up, median time per operation. SQLite 3.54.1; Platform.Data.Doublets 1.0.1; .NET SDK 11.0.100. Ubuntu 26.04.1 LTS, AMD EPYC 9V74 80-Core Processor, 4 cores, 16 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47711986012) on 2026-12-07. PostgreSQL 19.0 (Debian 19.0-2.pgdg13+1); Npgsql.EntityFrameworkCore.PostgreSQL 11.0.0.0; EF Core 11.0.0.0._

| Storage | Create | Read all | Read by id | Delete | File size | Server relations |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PostgreSQL EFCore | 390 µs | 9.67 µs | 213 µs | 272 µs | — | 802.9 MiB |
| SQLite Memory | 4.82 µs | 3.47 µs | 5.49 µs | 3.08 µs | — | — |
| SQLite File | 9.35 µs | 3.53 µs | 7.16 µs | 19.5 µs | 783.2 MiB | — |
| SystemDataSQLite Memory | 4.11 µs (1.17× faster) | 3.2 µs (1.09× faster) | 5.65 µs (≈ same) | 2.9 µs (1.06× faster) | — | — |
| SystemDataSQLite File | 8.6 µs (1.09× faster) | 3.6 µs (≈ same) | 7.38 µs (≈ same) | 18.5 µs (1.05× faster) | 783.2 MiB | — |
| Doublets United Volatile Cached | 21.9 µs (4.55× slower) | 10.8 µs (3.1× slower) | 7.16 µs (1.31× slower) | 21.2 µs (6.87× slower) | — | — |
| Doublets United Volatile Uncached | 220 µs (45.7× slower) | 282 µs (81.1× slower) | 302 µs (55× slower) | 22.8 µs (7.4× slower) | — | — |
| Doublets United NonVolatile Cached | 39.8 µs (4.25× slower) | 11.2 µs (3.17× slower) | 7.88 µs (1.1× slower) | 21.3 µs (1.09× slower) | 640.0 MiB | — |
| Doublets United NonVolatile Uncached | 259 µs (27.7× slower) | 286 µs (81.1× slower) | 288 µs (40.2× slower) | 22.6 µs (1.16× slower) | 640.0 MiB | — |
| Doublets Split Volatile Cached | 14.2 µs (2.94× slower) | 12.2 µs (3.5× slower) | 8.33 µs (1.52× slower) | 13.7 µs (4.44× slower) | — | — |
| Doublets Split Volatile Uncached | 117 µs (24.2× slower) | 371 µs (107× slower) | 366 µs (66.6× slower) | 13.5 µs (4.39× slower) | — | — |
| Doublets Split NonVolatile Cached | 29.7 µs (3.17× slower) | 12.3 µs (3.48× slower) | 8.53 µs (1.19× slower) | 14.2 µs (1.37× faster) | 800.0 MiB | — |
| Doublets Split NonVolatile Uncached | 142 µs (15.2× slower) | 369 µs (105× slower) | 369 µs (51.5× slower) | 14.1 µs (1.39× faster) | 800.0 MiB | — |

![C# doublets vs SQLite, 64 bit, objects, linear scale](docs/benchmarks/objects-csharp-64-linear.png)

![C# doublets vs SQLite, 64 bit, objects, log scale](docs/benchmarks/objects-csharp-64.png)

## Conclusions

Each comparison uses SQLite of matching durability and the same noise rule as the tables. Counts span the measured variants, sizes and id widths; they are not an overall speed ranking. RAM usage is not measured.

- Rust, links: 177 faster, 11 slower, 4 approximately equal Doublets operation comparisons with SQLite.
- C#, links: 191 faster, 0 slower, 1 approximately equal Doublets operation comparisons with SQLite.
- Rust, objects: 16 faster, 108 slower, 4 approximately equal Doublets operation comparisons with SQLite.
- C#, objects: 12 faster, 113 slower, 3 approximately equal Doublets operation comparisons with SQLite.
<!-- markdownlint-restore -->
<!--BENCHMARK_RESULTS_END-->
