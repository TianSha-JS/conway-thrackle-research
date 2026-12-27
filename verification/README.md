# Reproduction guide · v0.2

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

On a digest mismatch first check the parts, JSON files and line endings in a clean copy. If the solver returns 10, no proof is produced or the checker rejects a file, preserve the case ID, versions, command and output. Diagnose that case separately in a new `--out` directory. A failure leaves the case unresolved. A satisfying Boolean model alone does not exhibit a geometric counterexample. See [trust boundaries](../lean/README.md) and [resource estimates](../README.md).
