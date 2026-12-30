# Reproduction from source · v0.5

[Home](../README.md) · [v0.5](../BIPARTITE19.md) · [简体中文](order19.zh-CN.md) · [Research records](../RESULTS.md) · [Geometry and formulas](../proofs/thetas.md)

## Choose the scope

| Option | What a successful run checks | Requires |
|---|---|---|
| `--classify19` (default) | 64 candidates, 16 bipartite cores and the diagrams | Python |
| `--audit19` | Rebuild and audit 31 inputs, shard coverage and symmetries | Python |
| `--bipartite19` | Solve and check 31 proofs, combine with H18 and W22 | Python, Lake, CaDiCaL |
| `--independent19` | Solve all lower-order bipartite candidates and all 16 cases at order 19, including the eight W22 cases | Same |
| `--independent19 --audit19` | Audit 100 inputs without solving (67 at lower orders and 33 at order 19) | Python |
| `--cache-only` | Replay a specified cache with either route, fail on a missing file | Python, Lake |

This distribution provides source and historical records. No private archive is required. An end-to-end run of the independent route remains pending. Its resource requirements are unconfirmed. Review the [geometric argument](../proofs/thetas.md) as well.

## 1. Tools

1. Download the v0.6 source ZIP or the historical v0.5 source ZIP. Use a separate writable directory. Older tags can include large proofs. Start in the root containing `reproduce.py`.
2. Use 64-bit Python 3.12. The standard library is sufficient. Keep assertions enabled, without `-O`, `-OO` or `PYTHONOPTIMIZE`. Substitute `python3` if necessary.
3. Install [Lean 4.36.0](https://github.com/leanprover/lean4/releases/tag/v4.36.0) with Lake and native build tools. With elan, preinstall the toolchain specified by `lean/lean-toolchain`. Initial installation may require network access.
4. Install [CaDiCaL](https://github.com/arminbiere/cadical) supporting `--lrat --no-binary`. The research runs used 2.1.2. The driver searches the explicit `--solver PATH`, PATH and the Lean toolchain in that order. It prints the version. Once provisioned, the project can run offline.

~~~sh
python --version
cd lean
lake env lean --version
lake --version
cd ..
cadical --version
~~~

## 2. Inspect the inputs

~~~sh
python -B reproduce.py --classify19 --out runs/census19
python -B reproduce.py --audit19
python -B reproduce.py --classify19 --lean
python -B -m unittest discover -v
~~~

The export destination must be new. Without `--out` the driver rebuilds the census in memory and compares the JSON, tables, SVGs, HTML and Lean roster. `--audit19` additionally checks 12 JSON files, reconstructs the T04–T06 27-bit states, orbits and shard ownership, then audits the physical formulas. The expected last line is `AUDIT 19 PASS  31 inputs  no solving or proof replay`. This alone does not establish any UNSAT result. The final two commands compile the discrete checks and run regression tests.

To check every input of the independent route, run the following command. Keep `--audit19` in place. Using `--independent19` alone starts a solver.

~~~sh
python -B reproduce.py --independent19 --audit19
~~~

Expect `AUDIT 19 PASS  100 inputs  no solving or proof replay`. These 100 inputs include the 31 above. A single graph may need several shards, so the input count differs from the graph count.

## 3. Start small

~~~sh
python -B reproduce.py --audit19 --only T05
python -B reproduce.py --bipartite19 --only t_4_4_12-g03 --cache proof-cache
python -B reproduce.py --bipartite19 --only T07 --cache proof-cache
~~~

`--only` accepts any [uppercase graph ID](../certificates/CASES19.md), a [theta stream ID](../certificates/THETAS19.md) or `base`. T07 first checks two order-17 supports. Each local dumbbell selection also checks the four dumbbell supports. Selecting a W22 case attempts its original graph directly. `base` processes only the bipartite subset through order 18. A successful partial solve prints `PARTIAL PASS`.

## 4. Full runs

**Original finite premises.** Check six direct supports, four dumbbell inputs and 21 theta inputs. This uses the bipartite bound through 18 (H18) and [W22 with doubling](../REFERENCES.md). D06 and T02 already belong to the W22 subset and count only once.

~~~sh
python -B reproduce.py --bipartite19 --cache proof-cache
~~~

Require exit code 0 and a final line beginning with `BIPARTITE 19 PASS  31 local proofs` and ending with `16/16 conditional on H18 and W22`.

**Replace the two finite premises.** Reconstruct all lower-order candidates. Cross-check actual two-colouring against cycle parity and solve the bipartite subset in increasing order. This includes the six supports exactly once. Then solve the 25 local target inputs and a direct four-edge formula for each of the eight W22 cases. D06 and T02 have known input hashes. The other six inputs are generated and audited on the spot. See the [scope of the induction](../proofs/thetas.md).

~~~sh
python -B reproduce.py --independent19 --cache proof-cache
~~~

Require exit code 0 and a final line beginning with `INDEPENDENT 19 PASS`. A missing case, the solver alone reporting UNSAT, a timeout, resource exhaustion, corrupted cache or rejected proof leaves the result incomplete. A satisfying assignment also does not establish a drawing. Identify outstanding cases separately.

## 5. Cache and restart

- Both new solving routes default to `proof-cache` in the repository. Each input is regenerated and audited. CaDiCaL must return exit code 20. The separate compiled checker then round-trips the DIMACS bytes and checks the text LRAT derivation of the empty clause. A proof enters the gzip cache only after acceptance. Its hash, action count and runtime may differ from historical records.
- Cache keys combine the graph name and input SHA-256. Reusing the directory avoids repeated search for accepted proofs. Every hit undergoes fresh replay. Partly solved instances have no saved solver state. Use distinct cache directories for concurrent writers. Reissue the command to resume or choose a new empty cache to start over.
- Create a file called `STOP` at the project root to request a stop at a checkpoint. An external solver may still finish its current call. Move the file away before resuming. Use a standalone copy.
- To require a complete local cache, run the command below. Replace `--bipartite19` with `--independent19` for the independent route. Missing files cause failure.

~~~sh
python -B reproduce.py --bipartite19 --cache proof-cache --cache-only
~~~

## 6. Resources and failure handling

The research reference machine ran Windows 11 on a Ryzen 9 9950X3D with 32 GB RAM and NVMe storage. Historical logs show roughly 949 seconds of solving and 35 seconds of replay for T04 g03. The T07 target alone took about 16,508 seconds of solving and 415 seconds of replay. The v0.4 time of 4 minutes 55 seconds refers to a workflow with existing proofs. Full v0.5 fresh timings are unknown. Plan for hours to days, potentially longer for the independent run.

A modern 64-bit CPU, 16–32 GB RAM and SSD are suggested. No discrete GPU is required. The 31 historical compressed proofs occupy about 17.70 GB. Fresh proof sizes vary. Allow at least 60 GB free for the original route. For the independent run start with 150 GB or more and monitor usage. Keep space for compilation, one text proof and compression staging. These figures are estimates, without measured minima or upper bounds.

| Symptom | Response |
|---|---|
| Missing Lake or CaDiCaL, unsupported LRAT mode | Check versions, installation and options on one shard |
| Ledger or input hash mismatch | Get a clean copy, preserve original line endings and check the Python version. Keep the expected hashes intact |
| Cache decompression or replay failure | Preserve the suspect file for diagnosis and solve this input with a new cache |
| Solver status other than 20 | Check resources and solver compatibility. Leave the case unresolved |
| Low disk space | Move work to a larger volume and allow for both the cache and current temporary files |

## 7. Earlier computations

~~~sh
python -B reproduce.py --fresh-dumbbells19 --cache proof-cache
python -B reproduce.py --cross19 --cache proof-cache
python -B reproduce.py --original --cache proof-cache
python -B reproduce.py --through 18 --cache proof-cache
python -B -m verification audit --case w_6_13
python -B -m verification solve --case w_6_13 --cache proof-cache
~~~

`--original` regenerates the historical 49 + 51 proofs under H16 and W22. `--through 18` targets all 291 general inputs including non-bipartite cases, a broader scope than the bipartite induction. Users with historical proofs can optionally pass `--archive DIR` to import files matching the historical digests. Legacy `--dumbbells19` and `--sample` require an explicit archive. No online proof download is involved.
