# Reproduction guide · v0.4

[Home](../README.md) · [简体中文](README.zh-CN.md) · [Results](../RESULTS.md) · [Argument](../proofs/dumbbells.md) · [Eight proofs](../certificates/DUMBBELLS19.md)

## Full check of D01, D02, D03 and D05

1. Extract the entire repository into a writable directory. Enter the directory containing `reproduce.py`. Keep all 120 parts in `certificates/` and [SHA256SUMS](../SHA256SUMS). The eight proofs use 110 parts. The integrity check also reads the ten parts of the earlier W(6,13) example.
2. Install 64-bit Python 3.12 and [Lean 4.36.0 with Lake](https://github.com/leanprover/lean4/releases/tag/v4.36.0). For elan, run `elan toolchain install leanprover/lean4:v4.36.0` first. After installation the check works offline with no proof or package downloads. Keep assertions enabled. Avoid `-O`, `-OO` and `PYTHONOPTIMIZE`. Substitute `python3` for `python` as needed.
3. Check the versions and start the full replay. On WSL use the same Linux environment throughout.

~~~sh
python --version
cd lean
lake env lean --version
cd ..
python -B reproduce.py --dumbbells19
~~~

The command builds the checker from source, runs [Check.lean](../lean/Check.lean), reconstructs all 16 candidates and all splice positions, and checks ten JSON files and nine compressed streams. It checks the formulas, proof digests and LRAT derivations for the four 17-vertex prerequisites before the four 19-vertex targets. Each case uses a separate temporary directory that is discarded after use.

| Checkpoint | What it confirms |
|---|---|
| `DEPENDENCIES PASS  56 windows  16 C4  40 direct order-17 targets` | Every splice has an identified shorter graph |
| `SUPPORT PASS  4 proofs  8814117 checked actions` | All four direct prerequisites passed |
| `SPLICE PASS` and `ORBIT PASS` on each target | The splice clauses and symmetry representatives passed their audits |
| Eight occurrences of `LRAT ACCEPTED` | The checker accepted all eight derivations |

Require exit code zero and this final line to count the computational verification as complete.

~~~text
DUMBBELLS 19 PASS  4 support + 4 target proofs  19582879 checked actions
~~~

**What to review separately.** The [argument](../proofs/dumbbells.md) explains the 4-cycle obstruction, why a real drawing gives a satisfying assignment and why symmetry selection is valid. The four cases require no W22 reduction, full order-17 bound, order-18 result, private paths or external certificates. See the [Lean notes](../lean/README.md) for the division between machine checks and mathematical reasoning.

### Time, storage and troubleshooting

See [results](../RESULTS.md) for a timed run. The repository is about 2.92 GB. All eight proofs together occupy about 7.02 GB uncompressed. The default checks one at a time. Allow 10 GB of free space beyond the installed tools and 8–16 GB RAM. Consider 20 GB or more free if keeping intermediate files for every case. These are planning estimates. Minimum requirements have not been measured.

| Task | Run in the root | Expected output |
|---|---|---|
| Check the download and inventories | `python -B -m verification` | `INDEX PASS` |
| Verify uncompressed digests and action counts only | `python -B -m verification unpack --dumbbells19` | `UNPACK PASS  8 cases` |
| Rebuild and audit just the formulas | `python -B -m verification audit --dumbbells19` | `AUDIT PASS  8 cases` |
| Inspect D03 alone | `python -B -m verification replay --case d_6_10_4` | `REPLAY PASS  1 proof` |
| Keep all eight inputs, proofs and replay reports | `python -B -m verification replay --dumbbells19 --out runs/inspect` | `DUMBBELLS 19 PASS` |

The first three checks use Python alone and skip LRAT replay. Selecting a single `--case` omits its shorter graphs. With `--out` each case subdirectory must be new. The top-level `reproduce.py --dumbbells19` command rejects `--out`, `--lean`, `--cache` and `--solver`.

For a checksum mismatch, missing part or `published output differs`, preserve the error and check extraction, line endings and local edits. Keep the published digests intact. If Lake is missing, check the toolchain from `lean/`. An interrupted replay without the final marker is incomplete. Restarting the main command checks all eight proofs again.

### Optional fresh solves

To generate new proofs, install CaDiCaL 2.1.2 with text LRAT support as in §2 below. Start with an empty cache.

~~~sh
python -B reproduce.py --fresh-dumbbells19 --cache proof-cache
~~~

This rebuilds the same eight inputs, solves them and checks the new proofs. It still verifies the integrity of the repository. Expect `DUMBBELLS 19 PASS` on success. Action counts may differ. The four 19-vertex targets alone took about 3 h 45 min of solver time historically. Allow additional time for the four shorter graphs, audits and replay. The separate `--cross19` option below concerns only the two older W22 cross-checks.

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

The export directory must be new. It will contain 21 files.

| Relative path | Contents |
|---|---|
| `certificates/L19b.json` | Edges, branch orders, color classes, cycles and W22 targets for each graph |
| `certificates/windows19.json` | All 56 splice positions and the resulting shorter graphs |
| `certificates/CASES19.md` | Parameters, IDs, evidence and links to individual figures |
| `diagrams/19/index.html` | Filterable offline gallery with expandable vertex classes and cycle lengths |
| `diagrams/19/index.svg` and 16 individual SVGs | Overview and vector diagrams with vertices numbered 0 through 18 |

If you see `published output differs` or a failed check, preserve the mismatch and compare the files with a clean copy. Check for missing files or local edits. The induction route still ends at order 18, so `--through 19` is unavailable.

## Optional classification and older cross-checks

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

## Time and hardware for the classification and earlier computations

An ordinary computer with Python suffices for the classification. The reference PC used 64-bit Windows 11, a Ryzen 9 9950X3D (16 cores, 32 threads), 32 GB RAM and NVMe storage. Classification including export took about 0.1 seconds. The eight dumbbell proofs account for most of the download. No dedicated GPU or large memory is needed for the classification.

The following estimates apply to long solver runs only. Cases are processed sequentially, mostly using a single core. Historical figures are for planning.

- **D06 and T02 in v0.3.** The original solves took about 2 h 32 min and 8 h 36 min, roughly 11 h 8 min in total. The v0.3 replay of both archives took about 6 minutes of checker time excluding audit and decompression.
- **Through order 18.** The 51 historical order-18 cases took about 98 hours of solving and 2 h 36 min of replay. Allow about 20 more hours for order 17, roughly five days combined. The full induction route also needs the 188 lower-order inputs, 3 additional inputs, compilation and audits.
- **Planning.** For long solves consider a modern 64-bit CPU, 16 GB RAM or more and an SSD with at least 30 GB free after installation. For a complete cache through 18, budget at least 150 GB and monitor usage. Neither minima nor peak limits have been measured.

---

# Reproduction through order 18 (v0.2 route)

[Home](../README.md) · [简体中文](README.zh-CN.md) · [Checks performed](../RESULTS.md) · [Argument](../proofs/eighteen.md) · [54 cases](../certificates/CASES18.md)

Run the commands below from the root of a complete, writable checkout. Keep all 120 proof parts unchanged. Fresh computation needs no private directory, account, historical proofs or separate v0.1 checkout.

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
