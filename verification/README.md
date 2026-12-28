# Reproduction guide · v0.3

[Home](../README.md) · [简体中文](README.zh-CN.md) · [Results](../RESULTS.md) · [Order 19](../proofs/nineteen.md) · [16 cases](../certificates/CASES19.md)

## Reproduce the complete classification at order 19

Extract the full repository and enter the directory containing `reproduce.py`. Use Python 3.12 with assertions enabled. Avoid `-O` and `-OO`. Substitute `python3` if needed. No third-party Python packages are required. Choose the first command for a read-only run or the second to export the regenerated files.

~~~sh
python -B reproduce.py --classify19
python -B -S reproduce.py --classify19 --out runs/census19
~~~

The `-S` flag skips Python site initialization to help check that the standard library suffices. With no arguments, the script defaults to the first command. It builds the candidates from integer lengths before comparing the result with the bundled figures, table, JSON and Lean roster. A successful classification exits with code zero and ends with

~~~text
CLASSIFICATION 19 PASS  64 candidates  16 bipartite  W=3 D=6 Theta=7
~~~

The export directory must be new. It will contain 20 files.

| Relative path | Contents |
|---|---|
| `certificates/L19b.json` | Edges, branch orders, color classes, cycles and W22 targets for each graph |
| `certificates/CASES19.md` | Parameters, IDs, evidence and links to individual figures |
| `diagrams/19/index.html` | Filterable offline gallery with expandable vertex classes and cycle lengths |
| `diagrams/19/index.svg` and 16 individual SVGs | Overview and vector diagrams with vertices numbered 0 through 18 |

If you see `published output differs` or a failed check, preserve the mismatch and compare the files with a clean copy. Check for missing files or local edits. The induction route still ends at order 18, so `--through 19` is unavailable.

## Optional checks

**Lean parameter proof.** Install Lean 4.36.0 and Lake as in §1 below. From the root, run

~~~sh
python -B reproduce.py --classify19 --lean
~~~

A successful build exits with code zero and prints `LEAN CLASSIFICATION 19 PASS`. The earlier `CLASSIFICATION 19 PASS` line covers Python checks only. The [geometric reasoning](../proofs/nineteen.md) and W22 lemmas require separate review.

**Formula audit for D06 and T02.** Python alone can regenerate both inputs and check their encoding of necessary conditions. Expect `AUDIT PASS  2 cases`. This step produces no proof.

~~~sh
python -B -m verification audit --case d_8_10_2 t_2_6_12
~~~

**Fresh solves for D06 and T02.** Install Lean and CaDiCaL 2.1.2 as in §§1–2 below. The cache is optional. Starting with an empty cache requires no private files.

~~~sh
python -B reproduce.py --cross19 --cache proof-cache
~~~

Expect `CROSS-CHECK 19 PASS  2 proofs within the W22 subset`. The script checks the package, rebuilds and audits each formula, invokes the solver and replays each proof. New proofs may have different action counts. To check the historical record with your own copies of the original streams, place `d_8_10_2.lrat.gz` and `t_2_6_12.lrat.gz` in `archive/` and use `python -B -m verification replay --case d_8_10_2 t_2_6_12 --archive archive` instead. Those two archives are omitted. All these checks are optional for the classification.

## Time and hardware

An ordinary computer with Python suffices for the classification. The reference PC used 64-bit Windows 11, a Ryzen 9 9950X3D (16 cores, 32 threads), 32 GB RAM and NVMe storage. Classification including export took about 0.1 seconds. The two older proof examples account for most of the download. No dedicated GPU or large memory is needed for the classification.

The following estimates apply to long solver runs only. Cases are processed sequentially, mostly using a single core. Historical figures are for planning.

- **Two order-19 checks.** The original solves took about 2 h 32 min and 8 h 36 min, roughly 11 h 8 min in total. The latest replay of both archives took about 6 minutes of checker time excluding audit and decompression.
- **Through order 18.** The 51 historical order-18 cases took about 98 hours of solving and 2 h 36 min of replay. Allow about 20 more hours for order 17, roughly five days combined. The full induction route also needs the 188 lower-order inputs, 3 additional inputs, compilation and audits.
- **Planning.** For long solves consider a modern 64-bit CPU, 16 GB RAM or more and an SSD with at least 30 GB free after installation. For a complete cache through 18, budget at least 150 GB and monitor usage. Neither minima nor peak limits have been measured.

---

# Reproduction through order 18 (v0.2 route)

[Home](../README.md) · [简体中文](README.zh-CN.md) · [Checks performed](../RESULTS.md) · [Argument](../proofs/eighteen.md) · [54 cases](../certificates/CASES18.md)

Run the commands below from the root of a complete, writable checkout. Keep all 14 parts of the two examples unchanged. Fresh computation needs no private directory, account, historical proofs or separate v0.1 checkout.

## 1. Check the download and environment

Use 64-bit Python 3.12 with the standard library. Substitute `python3` if necessary. Assertions are required. Do not use `-O`, `-OO` or `PYTHONOPTIMIZE`.

~~~sh
python --version
python -B -m verification
python -B -m unittest discover -v
~~~

`INDEX PASS` covers two enumerations, reverse reconstruction from edge lists, ledgers, receipts, proof parts and reconstructed gzip digests. At this stage Python reads the Lean rosters as text. The tests also simulate corrupt inputs, rejected replays and missing files. These checks do not prove unsatisfiability.

Install [Lean 4.36.0 with Lake](https://github.com/leanprover/lean4/releases/tag/v4.36.0) and put `lake` on PATH. With [elan](https://github.com/leanprover/elan), run `elan toolchain install leanprover/lean4:v4.36.0`. The [toolchain file](../lean/lean-toolchain) pins the version. The project uses only the Lean standard library. Initial tool installation may require network access.

~~~sh
cd lean
lake env lean --version
cd ..
python -B reproduce.py --sample
~~~

This builds the rosters and checker, runs [Check.lean](../lean/Check.lean), reconstructs and audits the 562,325 clauses of W(6,13), joins ten parts and checks the 674,210,814-byte proof. Expect `REPLAY PASS  1 proof  2538184 checked actions` at the end. No solver is needed for this step.

## 2. Solve from scratch and check every proof

Use [CaDiCaL 2.1.2](https://github.com/arminbiere/cadical/releases/tag/rel-2.1.2) with `--lrat --no-binary` support. To build from source on a supported system, follow upstream instructions to run `./configure` and `make`, then put `build/cadical` on PATH or pass its path with `--solver`. On WSL, use the same Linux environment for all tools. The entry point searches the explicit path, PATH and the Lean toolchain's bin directory in that order. Some toolchains include a compatible solver.

Try a small run first. These commands share a cache. The second includes all cases from the first.

~~~sh
python -B reproduce.py --through 10 --cache proof-cache
python -B reproduce.py --through 18 --cache proof-cache
~~~

- Expect `THROUGH 10 PASS  28 proofs` for the trial. For a complete run require **`THROUGH 18 PASS  291 proofs`** and exit code zero. The number of actions can vary.
- `--through N` accepts 5 through 18. At full scope the program checks 188 lower-order inputs, 49 at order 17 and 54 at order 18 in increasing order. No cores survive through order four. It also computes the three original literature cases locally. Checking order 18 alone still relies on a lower-order bound.
- Every input must match the clause count and SHA-256 digest and pass an audit of the physical DIMACS clauses. After solver exit 20 the checker must verify a byte-for-byte formula round trip and accept the LRAT derivation of the empty clause. Any failure aborts the run. A solver's `UNSAT` message is insufficient.
- Omit `--cache` to conserve space. Temporary files are removed after each case. Cached proofs are keyed by case and formula digest. The program regenerates, audits and replays on every restart. If a cache entry fails, preserve the file outside the cache before retrying. Use one writer per cache.

### Recomputing the original argument with its external premises

~~~sh
python -B reproduce.py --original --cache proof-cache
~~~

This regenerates and checks proofs for all 49 cases at order 17 followed by the 51 historical local cases at order 18. It uses no archived proofs. Expect `ORIGINAL COMPUTATIONS PASS  49 + 51 proofs  H16 and W22 remain external`. The [bound through 16 and the three W22 reductions](../REFERENCES.md) remain assumptions of this argument. You can reuse the cache with `--through 18` to include the missing computations.

## 3. Select layers and preserve evidence

~~~sh
python -B -m verification generate --case w_6_13 --out runs/formulas
python -B -m verification audit --through 18
python -B -m verification audit --case t_3_3_13 d_6_10_3 d_8_10_1
python -B -m verification solve --case w_3_3 --out runs/first
python -B -m verification solve --level 17 --all
python -B -m verification solve --all
~~~

`generate` reconstructs inputs and checks digests. `audit` also checks semantics and reports `AUDIT PASS  291 cases` for the full range. `solve` adds solving and replay. These lower-level commands default to `cadical` on PATH and `lake exe replay`. Use `--solver PATH` and `--checker PATH` for explicit executables. With `--out`, each case needs a new subdirectory. A fresh solve keeps `input.cnf`, `solver.log`, `proof.lrat` and `replay.txt`.

`--all` selects the 54 cases at order 18 by default. `--level 17 --all` selects only the 49 at order 17. `--case` accepts IDs across orders. `--historical` selects only the 51 cases at order 18 with local proof receipts. A single layer does not verify its lower-order premises.

## 4. Optional historical replay

~~~sh
python -B -m verification unpack --case w_6_13 d_6_6_6
python -B -m verification replay --case w_6_13 d_6_6_6
~~~

Both examples are bundled. `unpack` checks the uncompressed digest and line count. `replay` also audits the formula, checks the proof and compares its action count with the record. The two examples together have **3,505,990** actions.

Only comparison against **other historical originals** needs separate files. Put `CASE_ID.lrat` or `CASE_ID.lrat.gz` in `archive/`, then use the commands below. Bundled examples serve as fallbacks.

~~~sh
python -B -m verification replay --level 17 --all --archive archive
python -B -m verification replay --historical --archive archive
~~~

The three literature reductions have no historical proof streams here. The program therefore rejects `replay --all` at order 18. For the complete independent run, use §2.

## 5. Interruption and diagnostics

A file called `STOP` at the repository root requests a stop at the next checkpoint. A running external process may finish first. Remove the file and reuse your cache to resume. Use a checker built from this checkout.

On a digest mismatch first check the parts, JSON files and line endings in a clean copy. If the solver returns 10, no proof is produced or the checker rejects a file, preserve the case ID, versions, command and output. Diagnose that case separately in a new `--out` directory. A failure leaves the case unresolved. A satisfying Boolean model alone does not exhibit a geometric counterexample. See [trust boundaries](../lean/README.md) and the time and hardware estimates above.
