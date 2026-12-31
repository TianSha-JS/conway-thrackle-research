# v0.6 · Reproduce the edge bound through order 22

[Home](../README.md) · [简体中文](bound22.zh-CN.md) · [Proof](../proofs/bound22.md) · [Dependencies](../certificates/BOUND22.md) · [v0.5 and older commands](order19.md)

## Choose a check

| Goal | Options | Tools and scope |
|---|---|---|
| Inspect the new implication | `--classify22` | Python reconstructs both shapes and deletions, checks four SVGs and the order-19 gallery |
| Compile discrete theorems | `--classify22 --lean` | Add Lean and Lake to print statements and dependencies |
| Check every input | `--audit22` | Python generates, parses and audits 296 inputs without solving or proof replay |
| Recompute every finite premise | `--independent22` | Solve and check 296 proofs in order, without citing the finite results H16 and W22 |
| Follow the historical argument | `--original22` | Solve and check 105 proofs, assuming H16, W22 and the doubling lemmas |
| Recheck your own cache | Add `--cache DIR --cache-only` to either solve mode | Audit and replay again, stop if anything is missing, never start a solver |

The claim is $n\le22\Rightarrow m\le n+1$. For an independent check, use the full recomputation and review the [written proof](../proofs/bound22.md) and the geometry it cites. Checksums, classifications, input audits and a successful Lean build alone cannot establish unsatisfiability.

## 1. Start with a clean directory

1. Extract this source ZIP to a writable directory. Run from the root containing `reproduce.py`. Preserve the directory structure, hidden files and line endings. No Git history, earlier release, proof volume, private manifest or external certificate is needed. For Git, a shallow clone avoids large historical files.
2. Install 64-bit Python 3.12. Only the standard library is needed. Keep assertions enabled. Avoid `-O`, `-OO` and `PYTHONOPTIMIZE`. Substitute `python3` where necessary.
3. Compilation and replay require [Lean 4.36.0 and Lake](https://github.com/leanprover/lean4/releases/tag/v4.36.0) and local compilation tools. With elan, install the version pinned in [lean-toolchain](../lean/lean-toolchain) in advance. The [Lake manifest](../lean/lake-manifest.json) is included. There is no Mathlib dependency.
4. For solving, install [CaDiCaL](https://github.com/arminbiere/cadical) with text LRAT support. The research used 2.1.2. Put the executable on PATH or append `--solver "FULL_PATH"` to a solve command. Without that option the driver tries PATH and then the Lean toolchain. Tool installation may require internet access. Subsequent runs can be offline.

~~~sh
python --version
cd lean
lake env lean --version
lake --version
cd ..
cadical --version
~~~

Use the last line when CaDiCaL is on PATH. None of these tools is bundled as a binary.

## 2. Quick checks

~~~sh
python -B reproduce.py --classify22 --out runs/census22
python -B reproduce.py --classify22 --lean
python -B -m unittest discover -v
~~~

The first line needs only Python. Omit `--out` or give a new directory. After rebuilding the order-19 classification, the program checks the order-22 bounds and the two isomorphism classes. It expands every edge into a four-edge path, verifies all 20 surviving original edges and checks the vertices, endpoints, line styles and bytes of the diagrams. Look for these lines.

~~~text
k4  labelled=1  delete A-01-02-03-B  ->  T06 t_4_8_8
double  labelled=6  delete B-16-17-18-D  ->  D05 d_8_8_4
CLASSIFICATION 22 PASS  m=24 L=4 k=6  2 classes  4 diagrams  T06 + D05
~~~

To regenerate the drawings without reading the existing order-22 SVGs, use `python -B -m verification.extremes runs/redraw`. This export leaves the published diagrams untouched. The second quick check inspects Lean declarations. The third runs regression tests with simulated solving and replay.

## 3. Audit all inputs

~~~sh
python -B reproduce.py --audit22
~~~

Require exit status 0 and the final line `AUDIT 22 PASS  296 inputs  no solving or proof replay`. This checks the 15 JSON ledgers and their digests, then reconstructs and audits physical DIMACS clauses in increasing order. It checks D05 splice dependencies, T06 states, shard coverage and the suffix of each input. Temporary formulas are discarded after use. You can proceed directly to section 4 since solving also includes the audits.

## 4. Independent recomputation and acceptance

Start with an empty cache. Reuse the directory when resuming.

~~~sh
python -B reproduce.py --independent22 --cache proof-cache
~~~

1. The [188 inputs through order 16](../certificates/through16.json) establish the lower-order premises.
2. The [49 inputs at order 17](../certificates/CASES.md) include five shortening cases using the bound through order 15. The [54 inputs at order 18](../certificates/CASES18.md) include eight using the bound through order 16. These stages total 291 inputs, including non-bipartite graphs.
3. The one [D05](../certificates/DUMBBELLS19.md) input uses S02 and S04 from the 49. Finish with [T06](../certificates/THETAS19.md) f00 through f03 for a total of 296. The four shards cover 248, 250, 238 and 242 original states.
4. The program regenerates each formula. Fresh solving requires CaDiCaL exit code 20 and a text proof. The separately compiled [LRAT checker](../lean/README.md) round-trips the DIMACS bytes and checks the derivation of the empty clause. Cached proofs also require replay. Any failure prevents the final success message.

Require exit code 0 and this final line. Review the written geometry separately.

~~~text
INDEPENDENT 22 PASS  296 proofs  general H18 + D05 + T06  review geometry
~~~

**Alternative using the historical premises**

~~~sh
python -B reproduce.py --original22 --cache proof-cache
~~~

This uses [H16 and the W22 reductions](../REFERENCES.md) and recomputes 49 + 51 + 1 + 4 inputs. Expect `ORIGINAL 22 PASS  105 proofs  H16 and W22 remain external  review geometry`. These 105 inputs form a subset of the independent route. The 22 in W22 bounds a sum of cycle lengths. The older command `--independent19` covers only the bipartite subset at lower orders and cannot replace the general order-18 bound.

## 5. Cache, interruptions and failures

~~~sh
python -B reproduce.py --independent22 --cache proof-cache --cache-only
~~~

- Both solve modes default to `proof-cache` at the repository root. Accepted proofs are keyed by graph name and formula SHA-256. Specify `--cache` explicitly for read-only cache replay. To check the historical route replace `--independent22` with `--original22`. Missing files stop the run without starting a solver.
- Use a single writer per cache. Create `STOP` at the repository root to request cancellation at a checkpoint. External programs already running may finish their current call first. Remove `STOP` and repeat the same command to resume. An unfinished individual solve must start again.
- On a digest mismatch check the download, line endings and Python version. Keep the expected hashes unchanged. Preserve a damaged cache for diagnosis and try a new directory. If `--lrat --no-binary` is unsupported, check the solver version and path.
- Timeouts, memory or disk exhaustion, unexpected exit codes and checker rejection leave the corresponding input unverified. A satisfying assignment for necessary conditions alone does not demonstrate a counterexample. Retain console output, the failing input ID and tool versions.

## 6. Hardware and limits of the measurements

The reference machine used Windows 11, a Ryzen 9 9950X3D, 32 GB of RAM and an NVMe SSD. Solving can take much more time and space than an input audit. For recomputation, plan for a modern 64-bit CPU, 32 GB of RAM and ample SSD capacity. No dedicated GPU is needed. A starting allowance of 150 GB free is a planning suggestion. Monitor the cache and the current uncompressed proof, with room to expand. Minimum hardware, total runtime and peak disk usage for a complete rerun are unmeasured.

The [evidence log](../RESULTS.md) separates the input audit from historical LRAT receipts. A successful end-to-end solve and replay of all 296 proofs remains unconfirmed.
