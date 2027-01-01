# v0.8 · Reproduce both direct order-20 theta exclusions from source

[Home](../README.md) · [简体中文](order20.zh-CN.md) · [Proof](../proofs/thetas20.md) · [29 shards](../certificates/THETAS20.md) · [Census and atlas](census20.md) · [Evidence](../RESULTS20.md)

The complete source ZIP contains all project-specific inputs and programs. Install the general tools below. No step downloads the author's proofs or requires Git history, earlier tags or the research workspace.

| Goal | Option | Tools |
|---|---|---|
| Rebuild the 19-case census and offline atlas | `--classify20` | Python |
| Rebuild the two bases, coverage and 29 final inputs | `--audit20` | Python |
| Solve and replay all 29 proofs from scratch | `--thetas20` | Python, Lean, Lake, CaDiCaL |
| Recheck a complete cache of your own proofs | `--thetas20 --cache DIR --cache-only` | Python, Lean, Lake and the cache |

## 1. Tools and working directory

1. Extract to a separate writable directory with room for proof files. Keep the full tree intact. Start a terminal at the root containing `reproduce.py`. Prefer short paths on Windows. Substitute `python3` if appropriate.
2. Use 64-bit Python 3.12 and the standard library. `-B` suppresses bytecode files and `-S` skips site initialization. Keep assertions enabled. Avoid `-O`, `-OO` and `PYTHONOPTIMIZE`. The no-argument entry point still selects order 19 for compatibility.
3. For replay, install [Lean 4.36.0](https://github.com/leanprover/lean4/releases/tag/v4.36.0), Lake and native build tools. With elan, preinstall the version in [lean-toolchain](../lean/lean-toolchain). Initial installation may need network access.
4. For new proofs, install [CaDiCaL](https://github.com/arminbiere/cadical) supporting `--lrat --no-binary`. Historical runs used 2.1.2. The driver checks an explicit `--solver PATH`, PATH and the Lean toolchain in that order. Once provisioned, the computations can run offline.

~~~sh
python --version
cd lean
lake env lean --version
lake --version
cd ..
cadical --version
~~~

The last line checks only the solver on PATH. Append `--solver "path to executable"` to a solving command to use a separate installation.

## 2. Check the inputs

~~~sh
python -B -S reproduce.py --audit20
~~~

The driver checks [16 JSON digests](../SHA256SUMS), derives the 27-bit states from the graphs, checks unique ownership of all 978 states per graph and regenerates each base. It writes each shard as temporary DIMACS, checks the physical base clauses and selector assignments for every representative and compares final digests. Look for the two coverage lines.

~~~text
ORBIT COVER PASS  20-T06  978 states  489 orbits  12 parents  18 leaves
ORBIT COVER PASS  20-T07  978 states  251 orbits  8 parents  11 leaves
~~~

The full audit ends with `AUDIT 20 PASS  29 inputs  no solving or proof replay`. This alone proves no unsatisfiability claim. For a smaller check choose either command below. Both graphs' state partitions are still checked, with physical formula generation restricted to the selection.

~~~sh
python -B -S reproduce.py --audit20 --only 20-T07
python -B -S reproduce.py --audit20 --only 20-T06-g04_c27
~~~

## 3. Full reproduction

Start in a clean extraction without a cache. Section 2 is optional. The following runs `lake build MathProof replay` and `lake env lean Check.lean` automatically, audits inputs and solves and replays 18 then 11 shards.

~~~sh
python -B -S reproduce.py --thetas20
~~~

Each job uses the seed in its [record](../certificates/thetas20.json) and writes text LRAT. The driver omits historical conflict limits. Solver exit 20 plus a proof file triggers the independent compiled checker. It must confirm the canonical DIMACS byte for byte and report exactly one `LRAT ACCEPTED` line. The driver checks the formula digest before and after replay. Only accepted proofs enter the compressed cache.

**Complete success** requires process exit zero and a final line beginning with the following text.

~~~text
THETAS 20 PASS  20-T06 + 20-T07  29/29 proofs
~~~

The actual checked action count follows. New proofs may have different counts, sizes and digests. The input digests must agree. The 118,558,852 historical actions are a reference value. Review the [drawing-to-formula implication](../proofs/thetas20.md) as well.

## 4. Select a graph or shard and resume

~~~sh
python -B -S reproduce.py --thetas20 --only 20-T06
python -B -S reproduce.py --thetas20 --only 20-T07
python -B -S reproduce.py --thetas20 --only 20-T06-g10_a
~~~

The first two check 18 and 11 proofs respectively. The third covers one shard only. The final line begins with `GRAPH 20 PASS` or `SHARD 20 PASS`. See the [final shard IDs](../certificates/THETAS20.md). A superseded parent is invalid. The atlas menu uses the same IDs.

The default cache is `proof-cache/` at the repository root. A shared directory of your choice also works. Keys contain the graph name and full input SHA-256. The sequence below checks one graph, fills the remaining cache and checks both graphs, then replays the entire cache without solving.

~~~sh
python -B -S reproduce.py --thetas20 --only 20-T07 --cache runs/cache20
python -B -S reproduce.py --thetas20 --cache runs/cache20
python -B -S reproduce.py --thetas20 --cache runs/cache20 --cache-only
~~~

`--cache-only` requires an existing directory, fails on a missing proof and rejects `--solver`. For the default location use `--cache proof-cache --cache-only`. Every run regenerates the inputs and replays each cached proof it uses. Use only your own cache. The two order-20 modes do not accept `--archive`.

## 5. Resources and recovery

- Historical compressed proofs totalled 19,473,233,060 bytes. The single `20-T06-g04_c27` archive was about 2.33 GB. Reported replay times sum to 3,325,836 ms, about 55.4 minutes. This excludes solving and compression. It cannot predict total time for a fresh run. Allow tens of GB of free space for the cache, one uncompressed proof, formulas, logs and builds. Compression levels and proof sizes may vary.
- The driver processes shards serially on the CPU. End-to-end memory, elapsed time and minimum hardware for a fresh solve are unmeasured. Try one shard to check the environment. See [input audit measurements](../RESULTS20.md).
- Temporary `.check20-*/` directories are normally removed on exit. Save terminal output separately. Stop between shards or create `STOP` at the root for the next checkpoint. This does not immediately interrupt a running solver or checker. Move `STOP` aside before resuming with the same cache. A shard without an accepted cache entry starts over.
- If a cache entry is damaged, preserve it outside the cache and rerun in normal solve mode. For a digest mismatch check for mixed releases, altered line endings or incomplete extraction. Timeout, memory failure, missing proof, rejection or partial completion cannot support a full pass. Even a satisfying assignment alone would not establish a drawing.

## 6. Classification and regression checks

~~~sh
python -B -S reproduce.py --classify20 --lean
python -B -S -m verification
python -B -S -m unittest discover -v
~~~

These compile the discrete theorems, check the index and run regression tests respectively. Tests use mocks for solving and caching. See also [blind export and byte comparison](census20.md), [order 19 and earlier](order19.md) and the [bound through 22](bound22.md).
