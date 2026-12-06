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

_10 repetitions after a warm-up, median time per operation. SQLite 3.54.1; doublets 0.21.0; rustc 1.100.1 (20ddd0171 2026-11-25). Ubuntu 24.04.5 LTS, Intel(R) Xeon(R) 6975P-C, 4 cores, 15 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47699341341) on 2026-12-06._

| Storage | Create | Read all | Read by id | Search (from, to) | Read by from | Read by to | Update | Delete | File size |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SQLite Memory | 1.09 µs | 80.4 ns | 379 ns | 438 ns | 466 ns | 463 ns | 2.37 µs | 1.63 µs | — |
| SQLite File | 1.28 µs | 83.3 ns | 376 ns | 446 ns | 469 ns | 471 ns | 5.78 µs | 3.06 µs | 4.4 MiB |
| Doublets United Volatile | 396 ns (2.76× faster) | 1.91 ns (42× faster) | 6.73 ns (56.3× faster) | 184 ns (2.37× faster) | 209 ns (2.22× faster) | 220 ns (2.1× faster) | 1.11 µs (2.13× faster) | 419 ns (3.89× faster) | — |
| Doublets United NonVolatile | 389 ns (3.28× faster) | 2.15 ns (38.8× faster) | 5.68 ns (66.1× faster) | 183 ns (2.43× faster) | 209 ns (2.24× faster) | 214 ns (2.2× faster) | 1.05 µs (5.48× faster) | 383 ns (8× faster) | 32.0 MiB |
| Doublets Split Volatile | 59.6 ns (18.3× faster) | 2.87 ns (28× faster) | 6.46 ns (58.7× faster) | 54.6 ns (8.01× faster) | 34.2 ns (13.6× faster) | 32.5 ns (14.3× faster) | 155 ns (15.3× faster) | 577 ns (2.82× faster) | — |
| Doublets Split NonVolatile | 60.5 ns (21.1× faster) | 3.01 ns (27.7× faster) | 6.74 ns (55.8× faster) | 55.5 ns (8.03× faster) | 34.9 ns (13.5× faster) | 33.9 ns (13.9× faster) | 153 ns (37.7× faster) | 572 ns (5.35× faster) | 40.0 MiB |

##### 1,000,000 links

_3 repetitions after a warm-up, median time per operation. SQLite 3.54.1; doublets 0.21.0; rustc 1.100.1 (20ddd0171 2026-11-25). Ubuntu 24.04.5 LTS, Intel(R) Xeon(R) 6975P-C, 4 cores, 15 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47699341341) on 2026-12-06._

| Storage | Create | Read all | Read by id | Search (from, to) | Read by from | Read by to | Update | Delete | File size |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SQLite Memory | 1.6 µs | 76.6 ns | 666 ns | 703 ns | 709 ns | 705 ns | 3.86 µs | 2.56 µs | — |
| SQLite File | 3.23 µs | 79.8 ns | 1.09 µs | 1.08 µs | 1.11 µs | 1.12 µs | 8.76 µs | 5.87 µs | 48.2 MiB |
| Doublets United Volatile | 935 ns (1.71× faster) | 2.6 ns (29.5× faster) | 10.6 ns (63× faster) | 536 ns (1.31× faster) | 713 ns (≈ same) | 661 ns (≈ same) | 2.7 µs (1.43× faster) | 974 ns (2.63× faster) | — |
| Doublets United NonVolatile | 893 ns (3.62× faster) | 2.56 ns (31.2× faster) | 9.16 ns (119× faster) | 488 ns (2.2× faster) | 608 ns (1.83× faster) | 610 ns (1.83× faster) | 2.51 µs (3.48× faster) | 910 ns (6.45× faster) | 32.0 MiB |
| Doublets Split Volatile | 112 ns (14.3× faster) | 3.73 ns (20.5× faster) | 11.9 ns (55.8× faster) | 86.9 ns (8.09× faster) | 56.6 ns (12.5× faster) | 54.6 ns (12.9× faster) | 241 ns (16× faster) | 1.27 µs (2.02× faster) | — |
| Doublets Split NonVolatile | 105 ns (30.6× faster) | 3.05 ns (26.2× faster) | 9.5 ns (115× faster) | 86.4 ns (12.5× faster) | 50.4 ns (22.1× faster) | 51.6 ns (21.7× faster) | 219 ns (40× faster) | 1.2 µs (4.87× faster) | 40.0 MiB |

##### 10,000,000 links

_1 repetition after a warm-up, median time per operation. SQLite 3.54.1; doublets 0.21.0; rustc 1.100.1 (20ddd0171 2026-11-25). Ubuntu 24.04.5 LTS, Intel(R) Xeon(R) 6975P-C, 4 cores, 15 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47699341341) on 2026-12-06._

| Storage | Create | Read all | Read by id | Search (from, to) | Read by from | Read by to | Update | Delete | File size |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SQLite Memory | 3.2 µs | 74.8 ns | 1.43 µs | 1.29 µs | 1.34 µs | 1.13 µs | 8.8 µs | 6.62 µs | — |
| SQLite File | 5.3 µs | 78.9 ns | 1.5 µs | 1.64 µs | 1.56 µs | 1.61 µs | 14.3 µs | 8.58 µs | 501.0 MiB |
| Doublets United Volatile | 2.93 µs (1.09× faster) | 3.03 ns (24.7× faster) | 33.6 ns (42.6× faster) | 1.7 µs (1.32× slower) | 1.93 µs (1.43× slower) | 2.1 µs (1.85× slower) | 8.33 µs (1.06× faster) | 3.07 µs (2.15× faster) | — |
| Doublets United NonVolatile | 2.88 µs (1.84× faster) | 3.11 ns (25.4× faster) | 30 ns (49.8× faster) | 1.69 µs (≈ same) | 1.92 µs (1.23× slower) | 1.96 µs (1.21× slower) | 8.46 µs (1.69× faster) | 3.2 µs (2.68× faster) | 320.0 MiB |
| Doublets Split Volatile | 332 ns (9.62× faster) | 4.46 ns (16.8× faster) | 30.7 ns (46.6× faster) | 262 ns (4.92× faster) | 154 ns (8.72× faster) | 157 ns (7.2× faster) | 621 ns (14.2× faster) | 3.32 µs (1.99× faster) | — |
| Doublets Split NonVolatile | 401 ns (13.2× faster) | 4.42 ns (17.9× faster) | 30.7 ns (48.7× faster) | 260 ns (6.31× faster) | 154 ns (10.2× faster) | 154 ns (10.5× faster) | 601 ns (23.7× faster) | 3.92 µs (2.19× faster) | 400.0 MiB |

![Rust doublets vs SQLite, 32 bit, links, linear scale](docs/benchmarks/links-rust-32-linear.png)

![Rust doublets vs SQLite, 32 bit, links, log scale](docs/benchmarks/links-rust-32.png)

#### 64 bit address/id space benchmarks

##### 100,000 links

_10 repetitions after a warm-up, median time per operation. SQLite 3.54.1; doublets 0.21.0; rustc 1.100.1 (20ddd0171 2026-11-25). Ubuntu 24.04.5 LTS, AMD EPYC 7763 64-Core Processor, 4 cores, 16 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47699341341) on 2026-12-06._

| Storage | Create | Read all | Read by id | Search (from, to) | Read by from | Read by to | Update | Delete | File size |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SQLite Memory | 1.55 µs | 120 ns | 542 ns | 664 ns | 662 ns | 662 ns | 2.84 µs | 1.85 µs | — |
| SQLite File | 1.89 µs | 124 ns | 546 ns | 671 ns | 666 ns | 671 ns | 9.85 µs | 4.88 µs | 4.4 MiB |
| Doublets United Volatile | 497 ns (3.11× faster) | 2.48 ns (48.3× faster) | 3.77 ns (144× faster) | 222 ns (2.99× faster) | 333 ns (1.99× faster) | 330 ns (2.01× faster) | 1.36 µs (2.08× faster) | 500 ns (3.7× faster) | — |
| Doublets United NonVolatile | 460 ns (4.11× faster) | 2.33 ns (53.2× faster) | 3.71 ns (147× faster) | 197 ns (3.41× faster) | 259 ns (2.57× faster) | 267 ns (2.51× faster) | 1.2 µs (8.24× faster) | 454 ns (10.8× faster) | 64.0 MiB |
| Doublets Split Volatile | 96.5 ns (16× faster) | 4 ns (30× faster) | 8.13 ns (66.7× faster) | 55.2 ns (12× faster) | 28.6 ns (23.2× faster) | 30.2 ns (21.9× faster) | 168 ns (16.9× faster) | 697 ns (2.65× faster) | — |
| Doublets Split NonVolatile | 82.8 ns (22.9× faster) | 3.88 ns (31.9× faster) | 6.22 ns (87.8× faster) | 52.9 ns (12.7× faster) | 28.3 ns (23.6× faster) | 29.8 ns (22.5× faster) | 166 ns (59.4× faster) | 668 ns (7.31× faster) | 80.0 MiB |

##### 1,000,000 links

_3 repetitions after a warm-up, median time per operation. SQLite 3.54.1; doublets 0.21.0; rustc 1.100.1 (20ddd0171 2026-11-25). Ubuntu 24.04.5 LTS, Intel(R) Xeon(R) 6975P-C, 4 cores, 15 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47699341341) on 2026-12-06._

| Storage | Create | Read all | Read by id | Search (from, to) | Read by from | Read by to | Update | Delete | File size |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SQLite Memory | 1.62 µs | 77.6 ns | 667 ns | 707 ns | 715 ns | 718 ns | 4.21 µs | 2.8 µs | — |
| SQLite File | 3.29 µs | 81.4 ns | 1.08 µs | 1.09 µs | 1.14 µs | 1.13 µs | 9.5 µs | 6.2 µs | 48.2 MiB |
| Doublets United Volatile | 1.28 µs (1.26× faster) | 3.82 ns (20.3× faster) | 20.8 ns (32× faster) | 781 ns (1.1× slower) | 1.07 µs (1.5× slower) | 1.15 µs (1.61× slower) | 4.06 µs (≈ same) | 1.34 µs (2.08× faster) | — |
| Doublets United NonVolatile | 1.21 µs (2.72× faster) | 3.7 ns (22× faster) | 21.5 ns (50.3× faster) | 769 ns (1.42× faster) | 1.03 µs (1.11× faster) | 1.03 µs (1.1× faster) | 3.61 µs (2.63× faster) | 1.2 µs (5.18× faster) | 64.0 MiB |
| Doublets Split Volatile | 168 ns (9.6× faster) | 4.89 ns (15.9× faster) | 26.3 ns (25.4× faster) | 141 ns (5.02× faster) | 124 ns (5.79× faster) | 130 ns (5.5× faster) | 453 ns (9.3× faster) | 1.87 µs (1.5× faster) | — |
| Doublets Split NonVolatile | 173 ns (19.1× faster) | 4.94 ns (16.5× faster) | 27.1 ns (39.9× faster) | 148 ns (7.37× faster) | 120 ns (9.53× faster) | 124 ns (9.09× faster) | 445 ns (21.4× faster) | 1.83 µs (3.39× faster) | 80.0 MiB |

##### 10,000,000 links

_1 repetition after a warm-up, median time per operation. SQLite 3.54.1; doublets 0.21.0; rustc 1.100.1 (20ddd0171 2026-11-25). Ubuntu 24.04.5 LTS, Intel(R) Xeon(R) 6975P-C, 4 cores, 15 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47699341341) on 2026-12-06._

| Storage | Create | Read all | Read by id | Search (from, to) | Read by from | Read by to | Update | Delete | File size |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SQLite Memory | 3.13 µs | 76.7 ns | 1.57 µs | 1.53 µs | 1.54 µs | 1.49 µs | 9.41 µs | 6.52 µs | — |
| SQLite File | 5.52 µs | 79.7 ns | 1.52 µs | 1.67 µs | 1.64 µs | 1.61 µs | 14.9 µs | 8.75 µs | 501.0 MiB |
| Doublets United Volatile | 3.06 µs (≈ same) | 3.89 ns (19.7× faster) | 26.6 ns (59.1× faster) | 1.69 µs (1.1× slower) | 2.09 µs (1.35× slower) | 2.39 µs (1.6× slower) | 9.14 µs (≈ same) | 3.74 µs (1.74× faster) | — |
| Doublets United NonVolatile | 3.61 µs (1.53× faster) | 4.43 ns (18× faster) | 31 ns (49× faster) | 1.84 µs (1.1× slower) | 2.22 µs (1.36× slower) | 2.23 µs (1.39× slower) | 10.4 µs (1.43× faster) | 3.97 µs (2.2× faster) | 640.0 MiB |
| Doublets Split Volatile | 356 ns (8.78× faster) | 5.04 ns (15.2× faster) | 33.8 ns (46.6× faster) | 234 ns (6.54× faster) | 152 ns (10.1× faster) | 160 ns (9.31× faster) | 668 ns (14.1× faster) | 4.01 µs (1.63× faster) | — |
| Doublets Split NonVolatile | 536 ns (10.3× faster) | 5.04 ns (15.8× faster) | 34.9 ns (43.6× faster) | 237 ns (7.05× faster) | 152 ns (10.8× faster) | 151 ns (10.6× faster) | 650 ns (22.9× faster) | 4.31 µs (2.03× faster) | 800.0 MiB |

![Rust doublets vs SQLite, 64 bit, links, linear scale](docs/benchmarks/links-rust-64-linear.png)

![Rust doublets vs SQLite, 64 bit, links, log scale](docs/benchmarks/links-rust-64.png)

### C# doublets vs SQLite

#### 32 bit address/id space benchmarks

##### 100,000 links

_10 repetitions after a warm-up, median time per operation. SQLite 3.53.4; Platform.Data.Doublets 1.0.0; .NET SDK 11.0.100. Ubuntu 24.04.5 LTS, AMD EPYC 9V74 80-Core Processor, 4 cores, 16 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47699341341) on 2026-12-06._

| Storage | Create | Read all | Read by id | Search (from, to) | Read by from | Read by to | Update | Delete | File size |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SQLite Memory | 1.92 µs | 319 ns | 999 ns | 1.17 µs | 1.23 µs | 1.23 µs | 3.36 µs | 2.3 µs | — |
| SQLite File | 2.44 µs | 321 ns | 1.01 µs | 1.18 µs | 1.23 µs | 1.24 µs | 11 µs | 5.74 µs | 4.4 MiB |
| SystemDataSQLite Memory | 1.97 µs (≈ same) | 251 ns (1.27× faster) | 1.09 µs (1.09× slower) | 1.33 µs (1.13× slower) | 1.36 µs (1.11× slower) | 1.32 µs (1.08× slower) | 3.29 µs (≈ same) | 2.41 µs (≈ same) | — |
| SystemDataSQLite File | 2.44 µs (≈ same) | 255 ns (1.26× faster) | 1.11 µs (1.1× slower) | 1.34 µs (1.13× slower) | 1.37 µs (1.11× slower) | 1.33 µs (1.08× slower) | 10.8 µs (≈ same) | 5.85 µs (≈ same) | 4.4 MiB |
| Doublets United Volatile | 813 ns (2.36× faster) | 11.3 ns (28.3× faster) | 55 ns (18.2× faster) | 219 ns (5.36× faster) | 247 ns (4.98× faster) | 319 ns (3.85× faster) | 1.67 µs (2.01× faster) | 853 ns (2.7× faster) | — |
| Doublets United NonVolatile | 835 ns (2.92× faster) | 11.2 ns (28.7× faster) | 53.3 ns (18.9× faster) | 215 ns (5.51× faster) | 245 ns (5.04× faster) | 316 ns (3.91× faster) | 1.65 µs (6.64× faster) | 834 ns (6.89× faster) | 32.0 MiB |
| Doublets Split Volatile | 180 ns (10.6× faster) | 9.51 ns (33.5× faster) | 71.1 ns (14× faster) | 92.9 ns (12.6× faster) | 78.6 ns (15.7× faster) | 77.9 ns (15.8× faster) | 185 ns (18.1× faster) | 224 ns (10.3× faster) | — |
| Doublets Split NonVolatile | 184 ns (13.2× faster) | 9.41 ns (34.1× faster) | 67.7 ns (14.9× faster) | 89 ns (13.3× faster) | 75.6 ns (16.3× faster) | 76.4 ns (16.2× faster) | 180 ns (60.8× faster) | 214 ns (26.8× faster) | 40.0 MiB |

##### 1,000,000 links

_3 repetitions after a warm-up, median time per operation. SQLite 3.53.4; Platform.Data.Doublets 1.0.0; .NET SDK 11.0.100. Ubuntu 24.04.5 LTS, INTEL(R) XEON(R) PLATINUM 8573C, 4 cores, 16 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47699341341) on 2026-12-06._

| Storage | Create | Read all | Read by id | Search (from, to) | Read by from | Read by to | Update | Delete | File size |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SQLite Memory | 3.05 µs | 475 ns | 1.61 µs | 1.84 µs | 1.88 µs | 1.89 µs | 6.81 µs | 4.82 µs | — |
| SQLite File | 5.49 µs | 481 ns | 2.27 µs | 2.35 µs | 2.47 µs | 2.49 µs | 14 µs | 9.25 µs | 48.2 MiB |
| SystemDataSQLite Memory | 3.38 µs (1.11× slower) | 343 ns (1.39× faster) | 1.74 µs (1.08× slower) | 2.12 µs (1.16× slower) | 2.06 µs (1.1× slower) | 2.04 µs (1.08× slower) | 7.16 µs (1.05× slower) | 5 µs (≈ same) | — |
| SystemDataSQLite File | 5.92 µs (1.08× slower) | 346 ns (1.39× faster) | 2.38 µs (≈ same) | 2.71 µs (1.15× slower) | 2.66 µs (1.07× slower) | 2.64 µs (1.06× slower) | 14.3 µs (≈ same) | 9.36 µs (≈ same) | 48.2 MiB |
| Doublets United Volatile | 1.88 µs (1.62× faster) | 10.9 ns (43.8× faster) | 139 ns (11.5× faster) | 692 ns (2.65× faster) | 834 ns (2.26× faster) | 953 ns (1.98× faster) | 4.84 µs (1.41× faster) | 2.12 µs (2.27× faster) | — |
| Doublets United NonVolatile | 1.88 µs (2.91× faster) | 10.9 ns (44.1× faster) | 141 ns (16.1× faster) | 679 ns (3.46× faster) | 778 ns (3.18× faster) | 821 ns (3.03× faster) | 4.4 µs (3.18× faster) | 2.06 µs (4.5× faster) | 32.0 MiB |
| Doublets Split Volatile | 387 ns (7.86× faster) | 10.7 ns (44.3× faster) | 187 ns (8.59× faster) | 291 ns (6.32× faster) | 262 ns (7.19× faster) | 269 ns (7.03× faster) | 450 ns (15.1× faster) | 470 ns (10.3× faster) | — |
| Doublets Split NonVolatile | 323 ns (17× faster) | 10.6 ns (45.3× faster) | 169 ns (13.4× faster) | 256 ns (9.2× faster) | 257 ns (9.64× faster) | 251 ns (9.9× faster) | 418 ns (33.5× faster) | 452 ns (20.5× faster) | 40.0 MiB |

##### 10,000,000 links

_1 repetition after a warm-up, median time per operation. SQLite 3.53.4; Platform.Data.Doublets 1.0.0; .NET SDK 11.0.100. Ubuntu 24.04.5 LTS, Intel(R) Xeon(R) 6975P-C, 4 cores, 15 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47699341341) on 2026-12-06._

| Storage | Create | Read all | Read by id | Search (from, to) | Read by from | Read by to | Update | Delete | File size |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SQLite Memory | 3.09 µs | 339 ns | 1.54 µs | 1.84 µs | 1.87 µs | 2.14 µs | 11 µs | 7.91 µs | — |
| SQLite File | 6.52 µs | 348 ns | 2.19 µs | 2.49 µs | 2.48 µs | 2.46 µs | 16.6 µs | 10 µs | 501.0 MiB |
| SystemDataSQLite Memory | 3.87 µs (1.25× slower) | 222 ns (1.53× faster) | 2.1 µs (1.36× slower) | 2.37 µs (1.28× slower) | 2.35 µs (1.26× slower) | 2.3 µs (1.07× slower) | 10.8 µs (≈ same) | 7.48 µs (1.06× faster) | — |
| SystemDataSQLite File | 6.38 µs (≈ same) | 226 ns (1.54× faster) | 2.28 µs (≈ same) | 2.66 µs (1.07× slower) | 2.62 µs (1.06× slower) | 2.67 µs (1.09× slower) | 16.8 µs (≈ same) | 10.2 µs (≈ same) | 501.0 MiB |
| Doublets United Volatile | 4.05 µs (1.31× slower) | 17.2 ns (19.6× faster) | 228 ns (6.77× faster) | 1.83 µs (≈ same) | 2.16 µs (1.15× slower) | 2.14 µs (≈ same) | 10.2 µs (1.08× faster) | 4.65 µs (1.7× faster) | — |
| Doublets United NonVolatile | 4.21 µs (1.55× faster) | 16.1 ns (21.6× faster) | 236 ns (9.3× faster) | 1.75 µs (1.43× faster) | 2.03 µs (1.22× faster) | 2.01 µs (1.22× faster) | 10.6 µs (1.57× faster) | 5.33 µs (1.88× faster) | 320.0 MiB |
| Doublets Split Volatile | 507 ns (6.09× faster) | 13.1 ns (25.9× faster) | 242 ns (6.36× faster) | 564 ns (3.27× faster) | 400 ns (4.67× faster) | 368 ns (5.83× faster) | 859 ns (12.9× faster) | 702 ns (11.3× faster) | — |
| Doublets Split NonVolatile | 760 ns (8.59× faster) | 13.8 ns (25.2× faster) | 241 ns (9.09× faster) | 559 ns (4.46× faster) | 404 ns (6.13× faster) | 373 ns (6.59× faster) | 874 ns (19× faster) | 752 ns (13.3× faster) | 400.0 MiB |

![C# doublets vs SQLite, 32 bit, links, linear scale](docs/benchmarks/links-csharp-32-linear.png)

![C# doublets vs SQLite, 32 bit, links, log scale](docs/benchmarks/links-csharp-32.png)

#### 64 bit address/id space benchmarks

##### 100,000 links

_10 repetitions after a warm-up, median time per operation. SQLite 3.53.4; Platform.Data.Doublets 1.0.0; .NET SDK 11.0.100. Ubuntu 24.04.5 LTS, Intel(R) Xeon(R) 6973P-C, 4 cores, 16 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47699341341) on 2026-12-06._

| Storage | Create | Read all | Read by id | Search (from, to) | Read by from | Read by to | Update | Delete | File size |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SQLite Memory | 1.81 µs | 354 ns | 974 ns | 1.16 µs | 1.23 µs | 1.21 µs | 3.47 µs | 2.37 µs | — |
| SQLite File | 2.22 µs | 353 ns | 933 ns | 1.12 µs | 1.2 µs | 1.2 µs | 7.58 µs | 4.23 µs | 4.4 MiB |
| SystemDataSQLite Memory | 1.73 µs (≈ same) | 230 ns (1.54× faster) | 936 ns (≈ same) | 1.32 µs (1.14× slower) | 1.15 µs (1.07× faster) | 1.31 µs (1.08× slower) | 3.25 µs (1.07× faster) | 2.35 µs (≈ same) | — |
| SystemDataSQLite File | 2.09 µs (≈ same) | 241 ns (1.47× faster) | 954 ns (≈ same) | 1.31 µs (1.17× slower) | 1.12 µs (1.07× faster) | 1.31 µs (1.09× slower) | 7.42 µs (≈ same) | 4.34 µs (≈ same) | 4.4 MiB |
| Doublets United Volatile | 1.22 µs (1.48× faster) | 12.5 ns (28.2× faster) | 83.9 ns (11.6× faster) | 318 ns (3.63× faster) | 420 ns (2.92× faster) | 370 ns (3.26× faster) | 2.6 µs (1.34× faster) | 1.26 µs (1.88× faster) | — |
| Doublets United NonVolatile | 1.23 µs (1.8× faster) | 12.2 ns (28.9× faster) | 82.8 ns (11.3× faster) | 306 ns (3.66× faster) | 409 ns (2.94× faster) | 346 ns (3.48× faster) | 2.53 µs (2.99× faster) | 1.22 µs (3.47× faster) | 64.0 MiB |
| Doublets Split Volatile | 277 ns (6.51× faster) | 15.9 ns (22.3× faster) | 118 ns (8.23× faster) | 153 ns (7.56× faster) | 168 ns (7.32× faster) | 142 ns (8.51× faster) | 236 ns (14.7× faster) | 326 ns (7.28× faster) | — |
| Doublets Split NonVolatile | 286 ns (7.77× faster) | 13.8 ns (25.6× faster) | 112 ns (8.32× faster) | 157 ns (7.15× faster) | 173 ns (6.95× faster) | 146 ns (8.22× faster) | 240 ns (31.5× faster) | 295 ns (14.3× faster) | 80.0 MiB |

##### 1,000,000 links

_3 repetitions after a warm-up, median time per operation. SQLite 3.53.4; Platform.Data.Doublets 1.0.0; .NET SDK 11.0.100. Ubuntu 24.04.5 LTS, AMD EPYC 9V45 96-Core Processor, 4 cores, 16 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47699341341) on 2026-12-06._

| Storage | Create | Read all | Read by id | Search (from, to) | Read by from | Read by to | Update | Delete | File size |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SQLite Memory | 2.12 µs | 317 ns | 1.2 µs | 1.23 µs | 1.34 µs | 1.35 µs | 6.02 µs | 4.71 µs | — |
| SQLite File | 5.03 µs | 319 ns | 2.04 µs | 2.03 µs | 2.16 µs | 2.11 µs | 15.3 µs | 8.97 µs | 48.2 MiB |
| SystemDataSQLite Memory | 2.57 µs (1.22× slower) | 183 ns (1.74× faster) | 1.43 µs (1.19× slower) | 1.72 µs (1.4× slower) | 1.65 µs (1.23× slower) | 1.61 µs (1.19× slower) | 7.61 µs (1.27× slower) | 5.49 µs (1.17× slower) | — |
| SystemDataSQLite File | 4.92 µs (≈ same) | 181 ns (1.76× faster) | 2.09 µs (≈ same) | 2.07 µs (≈ same) | 2.13 µs (≈ same) | 2.12 µs (≈ same) | 14.7 µs (≈ same) | 8.54 µs (1.05× faster) | 48.2 MiB |
| Doublets United Volatile | 1.75 µs (≈ same) | 7.57 ns (41.9× faster) | 168 ns (7.11× faster) | 772 ns (1.59× faster) | 890 ns (1.51× faster) | 923 ns (1.47× faster) | 5.93 µs (≈ same) | 2.48 µs (1.9× faster) | — |
| Doublets United NonVolatile | 2.16 µs (2.32× faster) | 8.13 ns (39.3× faster) | 168 ns (12.1× faster) | 817 ns (2.49× faster) | 973 ns (2.22× faster) | 953 ns (2.21× faster) | 5.64 µs (2.72× faster) | 2.28 µs (3.93× faster) | 64.0 MiB |
| Doublets Split Volatile | 384 ns (5.51× faster) | 8.12 ns (39× faster) | 310 ns (3.86× faster) | 459 ns (2.67× faster) | 342 ns (3.93× faster) | 329 ns (4.11× faster) | 736 ns (8.17× faster) | 579 ns (8.13× faster) | — |
| Doublets Split NonVolatile | 421 ns (12× faster) | 7.81 ns (40.9× faster) | 313 ns (6.53× faster) | 441 ns (4.61× faster) | 331 ns (6.53× faster) | 325 ns (6.47× faster) | 709 ns (21.6× faster) | 556 ns (16.1× faster) | 80.0 MiB |

##### 10,000,000 links

_1 repetition after a warm-up, median time per operation. SQLite 3.53.4; Platform.Data.Doublets 1.0.0; .NET SDK 11.0.100. Ubuntu 24.04.5 LTS, AMD EPYC 9V74 80-Core Processor, 4 cores, 16 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47699341341) on 2026-12-06._

| Storage | Create | Read all | Read by id | Search (from, to) | Read by from | Read by to | Update | Delete | File size |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SQLite Memory | 4.51 µs | 346 ns | 2.16 µs | 2.32 µs | 2.31 µs | 2.29 µs | 10.1 µs | 7.25 µs | — |
| SQLite File | 9.79 µs | 343 ns | 2.97 µs | 3.42 µs | 3.42 µs | 3.38 µs | 25 µs | 15 µs | 501.0 MiB |
| SystemDataSQLite Memory | 4.18 µs (1.08× faster) | 263 ns (1.31× faster) | 2.25 µs (≈ same) | 2.59 µs (1.12× slower) | 2.63 µs (1.14× slower) | 2.68 µs (1.17× slower) | 11.5 µs (1.15× slower) | 8.2 µs (1.13× slower) | — |
| SystemDataSQLite File | 10.7 µs (1.09× slower) | 269 ns (1.27× faster) | 3.22 µs (1.08× slower) | 3.7 µs (1.08× slower) | 3.55 µs (≈ same) | 3.57 µs (1.06× slower) | 25.4 µs (≈ same) | 15.5 µs (≈ same) | 501.0 MiB |
| Doublets United Volatile | 4.04 µs (1.12× faster) | 12 ns (28.8× faster) | 210 ns (10.3× faster) | 1.48 µs (1.57× faster) | 1.82 µs (1.27× faster) | 2.21 µs (≈ same) | 11 µs (1.1× slower) | 5.47 µs (1.32× faster) | — |
| Doublets United NonVolatile | 6.28 µs (1.56× faster) | 14.9 ns (23× faster) | 222 ns (13.4× faster) | 2 µs (1.71× faster) | 2.25 µs (1.52× faster) | 2.27 µs (1.49× faster) | 11.5 µs (2.18× faster) | 5.21 µs (2.88× faster) | 640.0 MiB |
| Doublets Split Volatile | 552 ns (8.18× faster) | 12.4 ns (27.9× faster) | 384 ns (5.62× faster) | 590 ns (3.93× faster) | 391 ns (5.9× faster) | 398 ns (5.76× faster) | 975 ns (10.3× faster) | 820 ns (8.84× faster) | — |
| Doublets Split NonVolatile | 2.12 µs (4.61× faster) | 12.6 ns (27.3× faster) | 385 ns (7.7× faster) | 596 ns (5.74× faster) | 407 ns (8.4× faster) | 419 ns (8.07× faster) | 1.02 µs (24.4× faster) | 806 ns (18.6× faster) | 800.0 MiB |

![C# doublets vs SQLite, 64 bit, links, linear scale](docs/benchmarks/links-csharp-64-linear.png)

![C# doublets vs SQLite, 64 bit, links, log scale](docs/benchmarks/links-csharp-64.png)

## Doublets vs SQLite as storage for objects

### Rust doublets vs SQLite

#### 32 bit address/id space benchmarks

##### 100,000 blog posts

_5 repetitions after a warm-up, median time per operation. SQLite 3.54.1; doublets 0.21.0; rustc 1.100.1 (20ddd0171 2026-11-25). Ubuntu 24.04.5 LTS, AMD EPYC 7763 64-Core Processor, 4 cores, 16 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47699341341) on 2026-12-06._

| Storage | Create | Read all | Read by id | Delete | File size |
| --- | ---: | ---: | ---: | ---: | ---: |
| SQLite Memory | 1.22 µs | 569 ns | 1.37 µs | 1.74 µs | — |
| SQLite File | 2.01 µs | 631 ns | 2.33 µs | 6.78 µs | 78.3 MiB |
| Doublets United Volatile Cached | 4.8 µs (3.93× slower) | 1.19 µs (2.09× slower) | 1.69 µs (1.23× slower) | 4.7 µs (2.7× slower) | — |
| Doublets United Volatile Uncached | 89.8 µs (73.6× slower) | 9.44 µs (16.6× slower) | 10.4 µs (7.54× slower) | 4.76 µs (2.74× slower) | — |
| Doublets United NonVolatile Cached | 4.75 µs (2.36× slower) | 1.17 µs (1.85× slower) | 1.66 µs (1.4× faster) | 4.43 µs (1.53× faster) | 32.0 MiB |
| Doublets United NonVolatile Uncached | 89.5 µs (44.6× slower) | 9.35 µs (14.8× slower) | 10.3 µs (4.4× slower) | 4.47 µs (1.52× faster) | 32.0 MiB |
| Doublets Split Volatile Cached | 3.63 µs (2.98× slower) | 738 ns (1.3× slower) | 535 ns (2.57× faster) | 2.53 µs (1.45× slower) | — |
| Doublets Split Volatile Uncached | 44 µs (36× slower) | 13.1 µs (23× slower) | 13.4 µs (9.79× slower) | 2.51 µs (1.44× slower) | — |
| Doublets Split NonVolatile Cached | 3.41 µs (1.7× slower) | 697 ns (1.1× slower) | 497 ns (4.69× faster) | 2.41 µs (2.81× faster) | 40.0 MiB |
| Doublets Split NonVolatile Uncached | 43.7 µs (21.8× slower) | 13.7 µs (21.7× slower) | 14.3 µs (6.14× slower) | 2.55 µs (2.66× faster) | 40.0 MiB |

##### 1,000,000 blog posts

_1 repetition after a warm-up, median time per operation. SQLite 3.54.1; doublets 0.21.0; rustc 1.100.1 (20ddd0171 2026-11-25). Ubuntu 24.04.5 LTS, Intel(R) Xeon(R) 6975P-C, 4 cores, 15 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47699341341) on 2026-12-06._

| Storage | Create | Read all | Read by id | Delete | File size |
| --- | ---: | ---: | ---: | ---: | ---: |
| SQLite Memory | 817 ns | 451 ns | 1.95 µs | 2.22 µs | — |
| SQLite File | 3.31 µs | 441 ns | 2.33 µs | 7.39 µs | 783.2 MiB |
| Doublets United Volatile Cached | 5.9 µs (7.22× slower) | 1.39 µs (3.09× slower) | 3.19 µs (1.64× slower) | 9.76 µs (4.39× slower) | — |
| Doublets United Volatile Uncached | 103 µs (126× slower) | 7.64 µs (16.9× slower) | 9.26 µs (4.75× slower) | 9.93 µs (4.47× slower) | — |
| Doublets United NonVolatile Cached | 6.64 µs (2.01× slower) | 1.38 µs (3.13× slower) | 3.13 µs (1.34× slower) | 9.55 µs (1.29× slower) | 320.0 MiB |
| Doublets United NonVolatile Uncached | 102 µs (30.9× slower) | 7.66 µs (17.4× slower) | 9.31 µs (3.99× slower) | 10.8 µs (1.46× slower) | 320.0 MiB |
| Doublets Split Volatile Cached | 4.24 µs (5.19× slower) | 605 ns (1.34× slower) | 1.1 µs (1.77× faster) | 5.54 µs (2.49× slower) | — |
| Doublets Split Volatile Uncached | 36.2 µs (44.3× slower) | 9.08 µs (20.1× slower) | 9.61 µs (4.93× slower) | 5.25 µs (2.36× slower) | — |
| Doublets Split NonVolatile Cached | 5.29 µs (1.6× slower) | 620 ns (1.41× slower) | 1.14 µs (2.04× faster) | 5.69 µs (1.3× faster) | 400.0 MiB |
| Doublets Split NonVolatile Uncached | 37.7 µs (11.4× slower) | 9.46 µs (21.5× slower) | 9.98 µs (4.28× slower) | 5.65 µs (1.31× faster) | 400.0 MiB |

![Rust doublets vs SQLite, 32 bit, objects, linear scale](docs/benchmarks/objects-rust-32-linear.png)

![Rust doublets vs SQLite, 32 bit, objects, log scale](docs/benchmarks/objects-rust-32.png)

#### 64 bit address/id space benchmarks

##### 100,000 blog posts

_5 repetitions after a warm-up, median time per operation. SQLite 3.54.1; doublets 0.21.0; rustc 1.100.1 (20ddd0171 2026-11-25). Ubuntu 24.04.5 LTS, AMD EPYC 9V74 80-Core Processor, 4 cores, 16 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47699341341) on 2026-12-06._

| Storage | Create | Read all | Read by id | Delete | File size |
| --- | ---: | ---: | ---: | ---: | ---: |
| SQLite Memory | 994 ns | 517 ns | 1.19 µs | 1.67 µs | — |
| SQLite File | 5.6 µs | 546 ns | 2.24 µs | 14.6 µs | 78.3 MiB |
| Doublets United Volatile Cached | 4.59 µs (4.62× slower) | 1.31 µs (2.53× slower) | 2.14 µs (1.8× slower) | 6.64 µs (3.97× slower) | — |
| Doublets United Volatile Uncached | 68.6 µs (69× slower) | 7.77 µs (15× slower) | 8.88 µs (7.47× slower) | 6.44 µs (3.86× slower) | — |
| Doublets United NonVolatile Cached | 4.49 µs (1.25× faster) | 1.33 µs (2.43× slower) | 2.07 µs (1.08× faster) | 5.75 µs (2.54× faster) | 64.0 MiB |
| Doublets United NonVolatile Uncached | 69.2 µs (12.4× slower) | 7.86 µs (14.4× slower) | 9.07 µs (4.06× slower) | 5.81 µs (2.51× faster) | 64.0 MiB |
| Doublets Split Volatile Cached | 3.4 µs (3.42× slower) | 696 ns (1.34× slower) | 695 ns (1.71× faster) | 3.29 µs (1.97× slower) | — |
| Doublets Split Volatile Uncached | 25.1 µs (25.2× slower) | 13.5 µs (26× slower) | 14.3 µs (12.1× slower) | 3.3 µs (1.98× slower) | — |
| Doublets Split NonVolatile Cached | 3.2 µs (1.75× faster) | 732 ns (1.34× slower) | 716 ns (3.12× faster) | 3.29 µs (4.44× faster) | 80.0 MiB |
| Doublets Split NonVolatile Uncached | 25.4 µs (4.53× slower) | 13.8 µs (25.2× slower) | 14.4 µs (6.45× slower) | 3.56 µs (4.1× faster) | 80.0 MiB |

##### 1,000,000 blog posts

_1 repetition after a warm-up, median time per operation. SQLite 3.54.1; doublets 0.21.0; rustc 1.100.1 (20ddd0171 2026-11-25). Ubuntu 24.04.5 LTS, Intel(R) Xeon(R) 6975P-C, 4 cores, 15 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47699341341) on 2026-12-06._

| Storage | Create | Read all | Read by id | Delete | File size |
| --- | ---: | ---: | ---: | ---: | ---: |
| SQLite Memory | 829 ns | 449 ns | 2.22 µs | 2.65 µs | — |
| SQLite File | 3.35 µs | 442 ns | 2.51 µs | 7.87 µs | 783.2 MiB |
| Doublets United Volatile Cached | 7.7 µs (9.28× slower) | 1.69 µs (3.77× slower) | 3.97 µs (1.78× slower) | 14.3 µs (5.4× slower) | — |
| Doublets United Volatile Uncached | 103 µs (124× slower) | 8.26 µs (18.4× slower) | 11.1 µs (5× slower) | 13.7 µs (5.17× slower) | — |
| Doublets United NonVolatile Cached | 9.04 µs (2.7× slower) | 1.64 µs (3.71× slower) | 3.7 µs (1.47× slower) | 13.6 µs (1.72× slower) | 640.0 MiB |
| Doublets United NonVolatile Uncached | 110 µs (32.9× slower) | 8.39 µs (19× slower) | 11.1 µs (4.42× slower) | 13.7 µs (1.74× slower) | 640.0 MiB |
| Doublets Split Volatile Cached | 5.39 µs (6.5× slower) | 726 ns (1.62× slower) | 1.29 µs (1.73× faster) | 6.61 µs (2.5× slower) | — |
| Doublets Split Volatile Uncached | 38.1 µs (45.9× slower) | 13.7 µs (30.5× slower) | 14.7 µs (6.59× slower) | 7.07 µs (2.67× slower) | — |
| Doublets Split NonVolatile Cached | 7.11 µs (2.12× slower) | 716 ns (1.62× slower) | 1.29 µs (1.94× faster) | 7.42 µs (1.06× faster) | 800.0 MiB |
| Doublets Split NonVolatile Uncached | 40.5 µs (12.1× slower) | 14.8 µs (33.5× slower) | 15.2 µs (6.04× slower) | 6.64 µs (1.19× faster) | 800.0 MiB |

![Rust doublets vs SQLite, 64 bit, objects, linear scale](docs/benchmarks/objects-rust-64-linear.png)

![Rust doublets vs SQLite, 64 bit, objects, log scale](docs/benchmarks/objects-rust-64.png)

### C# doublets vs SQLite

#### 32 bit address/id space benchmarks

##### 100,000 blog posts

_5 repetitions after a warm-up, median time per operation. SQLite 3.53.4; Platform.Data.Doublets 1.0.0; .NET SDK 11.0.100. Ubuntu 24.04.5 LTS, AMD EPYC 9V45 96-Core Processor, 4 cores, 16 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47699341341) on 2026-12-06. PostgreSQL 18.3 (Debian 18.3-1.pgdg13+1); Npgsql.EntityFrameworkCore.PostgreSQL 10.0.4.0; EF Core 10.0.15.0._

| Storage | Create | Read all | Read by id | Delete | File size | Server relations |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PostgreSQL EFCore | 320 µs | 2.93 µs | 157 µs | 134 µs | — | 80.3 MiB |
| SQLite Memory | 3.5 µs | 2.82 µs | 4.04 µs | 2.12 µs | — | — |
| SQLite File | 7.72 µs | 2.77 µs | 4.58 µs | 9.6 µs | 78.3 MiB | — |
| SystemDataSQLite Memory | 3.17 µs (1.1× faster) | 2.67 µs (1.05× faster) | 3.96 µs (≈ same) | 1.78 µs (1.19× faster) | — | — |
| SystemDataSQLite File | 7.66 µs (≈ same) | 2.67 µs (≈ same) | 4.69 µs (≈ same) | 9.45 µs (≈ same) | 78.3 MiB | — |
| Doublets United Volatile Cached | 13.1 µs (3.75× slower) | 8.24 µs (2.92× slower) | 4.48 µs (1.11× slower) | 9.98 µs (4.71× slower) | — | — |
| Doublets United Volatile Uncached | 118 µs (33.7× slower) | 220 µs (78.2× slower) | 226 µs (55.9× slower) | 9.23 µs (4.35× slower) | — | — |
| Doublets United NonVolatile Cached | 11.9 µs (1.54× slower) | 7.35 µs (2.65× slower) | 3.88 µs (1.18× faster) | 8.13 µs (1.18× faster) | 32.0 MiB | — |
| Doublets United NonVolatile Uncached | 113 µs (14.7× slower) | 212 µs (76.7× slower) | 213 µs (46.4× slower) | 8.26 µs (1.16× faster) | 32.0 MiB | — |
| Doublets Split Volatile Cached | 7.87 µs (2.25× slower) | 8.31 µs (2.95× slower) | 3.64 µs (1.11× faster) | 4.86 µs (2.29× slower) | — | — |
| Doublets Split Volatile Uncached | 82 µs (23.4× slower) | 282 µs (100× slower) | 286 µs (70.7× slower) | 5.17 µs (2.44× slower) | — | — |
| Doublets Split NonVolatile Cached | 7.81 µs (≈ same) | 8.34 µs (3.01× slower) | 3.62 µs (1.27× faster) | 4.62 µs (2.08× faster) | 40.0 MiB | — |
| Doublets Split NonVolatile Uncached | 82.5 µs (10.7× slower) | 279 µs (101× slower) | 287 µs (62.5× slower) | 5.49 µs (1.75× faster) | 40.0 MiB | — |

##### 1,000,000 blog posts

_1 repetition after a warm-up, median time per operation. SQLite 3.53.4; Platform.Data.Doublets 1.0.0; .NET SDK 11.0.100. Ubuntu 24.04.5 LTS, AMD EPYC 9V74 80-Core Processor, 4 cores, 16 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47699341341) on 2026-12-06. PostgreSQL 18.3 (Debian 18.3-1.pgdg13+1); Npgsql.EntityFrameworkCore.PostgreSQL 10.0.4.0; EF Core 10.0.15.0._

| Storage | Create | Read all | Read by id | Delete | File size | Server relations |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PostgreSQL EFCore | 418 µs | 8.69 µs | 239 µs | 261 µs | — | 802.9 MiB |
| SQLite Memory | 4.7 µs | 3.84 µs | 5.7 µs | 3.13 µs | — | — |
| SQLite File | 8.8 µs | 3.78 µs | 7.39 µs | 15.8 µs | 783.2 MiB | — |
| SystemDataSQLite Memory | 4.25 µs (1.1× faster) | 3.61 µs (1.06× faster) | 5.91 µs (≈ same) | 2.88 µs (1.09× faster) | — | — |
| SystemDataSQLite File | 8.9 µs (≈ same) | 3.67 µs (≈ same) | 7.65 µs (≈ same) | 13.9 µs (1.14× faster) | 783.2 MiB | — |
| Doublets United Volatile Cached | 20 µs (4.26× slower) | 10.9 µs (2.82× slower) | 7.29 µs (1.28× slower) | 16.4 µs (5.25× slower) | — | — |
| Doublets United Volatile Uncached | 210 µs (44.8× slower) | 286 µs (74.5× slower) | 289 µs (50.7× slower) | 15.4 µs (4.91× slower) | — | — |
| Doublets United NonVolatile Cached | 26.5 µs (3.01× slower) | 10.7 µs (2.84× slower) | 7.03 µs (1.05× faster) | 17 µs (1.08× slower) | 320.0 MiB | — |
| Doublets United NonVolatile Uncached | 230 µs (26.1× slower) | 284 µs (75.1× slower) | 285 µs (38.5× slower) | 15.4 µs (≈ same) | 320.0 MiB | — |
| Doublets Split Volatile Cached | 12.4 µs (2.65× slower) | 11.6 µs (3.01× slower) | 6.65 µs (1.17× slower) | 10.7 µs (3.41× slower) | — | — |
| Doublets Split Volatile Uncached | 110 µs (23.3× slower) | 358 µs (93× slower) | 365 µs (64.1× slower) | 11.2 µs (3.59× slower) | — | — |
| Doublets Split NonVolatile Cached | 20.6 µs (2.34× slower) | 11.9 µs (3.16× slower) | 6.91 µs (1.07× faster) | 11.5 µs (1.37× faster) | 400.0 MiB | — |
| Doublets Split NonVolatile Uncached | 126 µs (14.3× slower) | 360 µs (95.3× slower) | 363 µs (49.1× slower) | 11.4 µs (1.38× faster) | 400.0 MiB | — |

![C# doublets vs SQLite, 32 bit, objects, linear scale](docs/benchmarks/objects-csharp-32-linear.png)

![C# doublets vs SQLite, 32 bit, objects, log scale](docs/benchmarks/objects-csharp-32.png)

#### 64 bit address/id space benchmarks

##### 100,000 blog posts

_5 repetitions after a warm-up, median time per operation. SQLite 3.53.4; Platform.Data.Doublets 1.0.0; .NET SDK 11.0.100. Ubuntu 24.04.5 LTS, Intel(R) Xeon(R) 6973P-C, 4 cores, 16 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47699341341) on 2026-12-06. PostgreSQL 18.3 (Debian 18.3-1.pgdg13+1); Npgsql.EntityFrameworkCore.PostgreSQL 10.0.4.0; EF Core 10.0.15.0._

| Storage | Create | Read all | Read by id | Delete | File size | Server relations |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PostgreSQL EFCore | 351 µs | 3.54 µs | 190 µs | 166 µs | — | 80.3 MiB |
| SQLite Memory | 4.16 µs | 3.44 µs | 4.71 µs | 2.14 µs | — | — |
| SQLite File | 8.33 µs | 3.45 µs | 5.03 µs | 10.1 µs | 78.3 MiB | — |
| SystemDataSQLite Memory | 3.92 µs (1.06× faster) | 3.36 µs (≈ same) | 4.93 µs (≈ same) | 2.28 µs (1.07× slower) | — | — |
| SystemDataSQLite File | 8.1 µs (≈ same) | 3.35 µs (≈ same) | 5.03 µs (≈ same) | 10.1 µs (≈ same) | 78.3 MiB | — |
| Doublets United Volatile Cached | 19 µs (4.56× slower) | 11.3 µs (3.3× slower) | 5.23 µs (1.11× slower) | 13.5 µs (6.3× slower) | — | — |
| Doublets United Volatile Uncached | 174 µs (41.9× slower) | 318 µs (92.3× slower) | 319 µs (67.7× slower) | 13.8 µs (6.44× slower) | — | — |
| Doublets United NonVolatile Cached | 19.1 µs (2.29× slower) | 11.1 µs (3.21× slower) | 5.08 µs (≈ same) | 14.2 µs (1.41× slower) | 64.0 MiB | — |
| Doublets United NonVolatile Uncached | 175 µs (21× slower) | 333 µs (96.7× slower) | 342 µs (68.1× slower) | 15.1 µs (1.5× slower) | 64.0 MiB | — |
| Doublets Split Volatile Cached | 11.9 µs (2.85× slower) | 12.8 µs (3.72× slower) | 5.14 µs (1.09× slower) | 7.33 µs (3.43× slower) | — | — |
| Doublets Split Volatile Uncached | 125 µs (30× slower) | 415 µs (121× slower) | 426 µs (90.6× slower) | 6.66 µs (3.12× slower) | — | — |
| Doublets Split NonVolatile Cached | 10.8 µs (1.3× slower) | 12.4 µs (3.58× slower) | 4.47 µs (1.13× faster) | 6.06 µs (1.66× faster) | 80.0 MiB | — |
| Doublets Split NonVolatile Uncached | 119 µs (14.3× slower) | 404 µs (117× slower) | 395 µs (78.7× slower) | 6.54 µs (1.54× faster) | 80.0 MiB | — |

##### 1,000,000 blog posts

_1 repetition after a warm-up, median time per operation. SQLite 3.53.4; Platform.Data.Doublets 1.0.0; .NET SDK 11.0.100. Ubuntu 24.04.5 LTS, Intel(R) Xeon(R) 6975P-C, 4 cores, 15 GiB, [GitHub Actions run](https://github.com/linksplatform/Comparisons.SQLiteVSDoublets/actions/runs/47699341341) on 2026-12-06. PostgreSQL 18.3 (Debian 18.3-1.pgdg13+1); Npgsql.EntityFrameworkCore.PostgreSQL 10.0.4.0; EF Core 10.0.15.0._

| Storage | Create | Read all | Read by id | Delete | File size | Server relations |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PostgreSQL EFCore | 306 µs | 6.66 µs | 156 µs | 157 µs | — | 802.9 MiB |
| SQLite Memory | 4.21 µs | 3.47 µs | 5.12 µs | 2.84 µs | — | — |
| SQLite File | 6.38 µs | 3.45 µs | 6.05 µs | 7.84 µs | 783.2 MiB | — |
| SystemDataSQLite Memory | 3.86 µs (1.09× faster) | 3.31 µs (1.05× faster) | 5.58 µs (1.09× slower) | 2.82 µs (≈ same) | — | — |
| SystemDataSQLite File | 6.32 µs (≈ same) | 3.34 µs (≈ same) | 6.28 µs (≈ same) | 8.24 µs (1.05× slower) | 783.2 MiB | — |
| Doublets United Volatile Cached | 21.2 µs (5.03× slower) | 11.8 µs (3.41× slower) | 6.8 µs (1.33× slower) | 19.9 µs (7.02× slower) | — | — |
| Doublets United Volatile Uncached | 213 µs (50.7× slower) | 325 µs (93.5× slower) | 314 µs (61.3× slower) | 19.8 µs (6.97× slower) | — | — |
| Doublets United NonVolatile Cached | 30.2 µs (4.73× slower) | 12.2 µs (3.53× slower) | 6.91 µs (1.14× slower) | 20.8 µs (2.65× slower) | 640.0 MiB | — |
| Doublets United NonVolatile Uncached | 244 µs (38.3× slower) | 361 µs (105× slower) | 382 µs (63× slower) | 21.6 µs (2.76× slower) | 640.0 MiB | — |
| Doublets Split Volatile Cached | 13.8 µs (3.29× slower) | 13.7 µs (3.94× slower) | 7.04 µs (1.37× slower) | 12.2 µs (4.29× slower) | — | — |
| Doublets Split Volatile Uncached | 131 µs (31.1× slower) | 418 µs (120× slower) | 441 µs (86× slower) | 12.1 µs (4.25× slower) | — | — |
| Doublets Split NonVolatile Cached | 21.4 µs (3.35× slower) | 13.8 µs (4× slower) | 7.12 µs (1.18× slower) | 12.3 µs (1.57× slower) | 800.0 MiB | — |
| Doublets Split NonVolatile Uncached | 140 µs (22× slower) | 411 µs (119× slower) | 445 µs (73.5× slower) | 13.5 µs (1.72× slower) | 800.0 MiB | — |

![C# doublets vs SQLite, 64 bit, objects, linear scale](docs/benchmarks/objects-csharp-64-linear.png)

![C# doublets vs SQLite, 64 bit, objects, log scale](docs/benchmarks/objects-csharp-64.png)

## Conclusions

Each comparison uses SQLite of matching durability and the same noise rule as the tables. Counts span the measured variants, sizes and id widths; they are not an overall speed ranking. RAM usage is not measured.

- Rust, links: 172 faster, 14 slower, 6 approximately equal Doublets operation comparisons with SQLite.
- C#, links: 184 faster, 3 slower, 5 approximately equal Doublets operation comparisons with SQLite.
- Rust, objects: 24 faster, 104 slower, 0 approximately equal Doublets operation comparisons with SQLite.
- C#, objects: 14 faster, 111 slower, 3 approximately equal Doublets operation comparisons with SQLite.
<!-- markdownlint-restore -->
<!--BENCHMARK_RESULTS_END-->
