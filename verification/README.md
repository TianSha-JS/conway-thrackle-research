# Verification guides

**v1.0** · [Global edge bound and source checks](global.md) · [中文指南](global.zh-CN.md)

## v0.9 · Reproducing the exclusion of Θ(2,10,10)

[Home](../README.md) · [简体中文](README.zh-CN.md) · [Proof](../proofs/theta21.md) · [Inputs](../certificates/THETA21.md) · [Atlas](../diagrams/21/index.html) · [Evidence](../RESULTS.md)

Both routes check the same 16 target inputs for this particular graph. They differ in the justification for the smaller T03 graph used by S09. For an input audit, stop after Section 2. For a complete exclusion, review the written argument and run Section 3 or 4 to completion.

## 1. Setup

- Extract the entire current source ZIP into a writable directory. Preserve hidden files and the directory structure. Start in the folder containing `reproduce.py`. Short paths help on Windows. No Git, previous releases, private files or research datasets are needed.
- Use 64-bit Python 3.12 and its standard library. Substitute `python3` if needed. `-B` suppresses bytecode and `-S` skips site initialization. Assertions must remain enabled. Avoid `-O`, `-OO` and `PYTHONOPTIMIZE`. With no arguments the legacy entry point selects order 19.
- For solver and replay runs install [Lean 4.36.0](https://github.com/leanprover/lean4/releases/tag/v4.36.0), Lake and native build tools. With elan, preinstall the version in [lean-toolchain](../lean/lean-toolchain). The [replay sources](../lean/README.md) are in this tree.
- To generate proofs use a [CaDiCaL](https://github.com/arminbiere/cadical) with text LRAT support, preferably 2.1.2. The driver checks `--solver PATH`, the system PATH and the Lean toolchain in that order. Append `--solver "path to executable"` to a solving command if necessary. Initial tool setup may need network access. Checks can then run offline.

~~~sh
python --version
cd lean
lake env lean --version
lake --version
cd ..
cadical --version
~~~

The last line only checks PATH. Skip it when using a toolchain binary or an explicit path.

## 2. Audit the inputs and atlas without Lean or a solver

~~~sh
python -B -S reproduce.py --audit21
~~~

The driver checks [16 JSON digests](../SHA256SUMS), reconstructs the graph and 52 states, and checks the 14 representatives and 16 windows. It generates T03, the common order-21 formula and all 16 final inputs. It checks physical clauses, wire IDs, selector sets and SHA-256 digests. Look for these lines.

~~~text
ATLAS 21 PASS  SVG + offline HTML + state and proof index
COVER 21 PASS  52 states  14 orbits  16 windows -> T03  10+12=22
PROJECTION PASS  66 + 66 + 57 + 57 extensions  28 literals each
AUDIT 21 PASS  17 inputs  no solving or proof replay
~~~

The count includes T03 and 16 leaves. Neither the common base nor the S09 parent is counted again. This audit does not establish unsatisfiability. These optional commands inspect T03, inspect one leaf, or export the regenerated diagram, atlas and index into a **new** directory after byte comparison with the repository.

~~~sh
python -B -S reproduce.py --audit21 --only T03
python -B -S reproduce.py --audit21 --only 21-S09-01
python -B -S -m verification.order21 runs/atlas21
~~~

## 3. Route A · Historical assumptions

Accept [doubling and W22](../REFERENCES.md) for the reduction of Θ(2,8,10) to a wedge of lengths 10 and 12. No full order-19 run is required.

~~~sh
python -B -S reproduce.py --theta21
~~~

This builds the Lean statements and checker, generates and audits the formulas, solves each input and checks each proof. Require exit status 0 and a final line starting with `THETA 21 PASS  16/16 leaves  conditional on doubling and W22`. This route does not replay the external W22 library.

## 4. Route B · Direct T03 without an external finite exclusion

~~~sh
python -B -S reproduce.py --independent21
~~~

The driver first solves the direct four-edge formula for T03 without shortening, lower-order bounds or W22. Only after a successful T03 replay does it proceed to the same 16 target leaves. Require exit status 0 and a final line starting with `INDEPENDENT 21 PASS  T03 + 16/16 leaves`. Review the [geometric arguments](../proofs/theta21.md) on either route.

**The direct T03 computation remains unconfirmed.** Its input was audited. We have no record of a completed direct solve and accepted replay. To try this potentially expensive part first, use the command below. An incomplete T03 leaves the independent route unverified. There is no automatic fallback to W22.

~~~sh
python -B -S reproduce.py --independent21 --only T03
~~~

## 5. Subsets, cache and restart

Accepted proofs are cached in `proof-cache/` by default. The following sequence runs one leaf with its dependency, attempts a complete independent run, then replays from cache alone. The last step requires all 17 cached files.

~~~sh
python -B -S reproduce.py --independent21 --only 21-S09-01 --cache proof-cache
python -B -S reproduce.py --independent21 --cache proof-cache
python -B -S reproduce.py --independent21 --cache proof-cache --cache-only
~~~

- `--only` takes an [exact leaf ID](../certificates/THETA21.md). S09 has only 00, 01 and 11. On the independent route selecting an S09 leaf also checks T03 first. A single ordinary leaf has no T03 dependency. `PARTIAL 21 PASS` covers the selected subset only. Remove `--only` for a complete check.
- For route A replace `--independent21` with `--theta21` in the last two commands. Both routes share the cache, keyed by graph and CNF digest. Reuse always rebuilds the input and replays the proof. `--cache-only` requires an existing `--cache DIR`, fails on missing proofs and rejects `--solver`. Neither route uses `--archive`.
- Each fresh solve must report UNSAT (exit 20) and produce text LRAT. The checker verifies the CNF byte for byte and replays the proof to contradiction. New proofs may differ from the historical ones. A satisfying assignment, interruption, resource failure, missing file, digest error or failed replay blocks a full pass. A satisfying assignment to necessary conditions alone cannot establish drawability.
- Save terminal output. Stop between leaves or create `STOP` at the repository root. It takes effect at the next check and does not immediately interrupt a running external tool. Remove `STOP` before restarting with the same cache. Preserve corrupt files outside the cache before retrying. Unfinished leaves restart from scratch. Temporary `.check21-*/` directories are normally cleaned on exit.

## 6. Resources and evidence

The driver runs sequentially on a 64-bit CPU. No dedicated GPU is needed. Plan initially for 16–32 GB RAM and at least 60 GB free SSD space for uncompressed proofs, temporary inputs and caches. These are planning suggestions. Minimum requirements are unknown, and the independent route may need more.

The 16 historical replays report about 53.2 minutes in total, excluding solving, building, decompression and compression. The 15 receipts with compressed sizes sum to about 17.79 GB. S04 had a separate uncompressed proof. T03 is excluded from these totals. These times do not predict a full run. See [source acceptance](../RESULTS.md).

~~~sh
python -B -S -m verification
python -B -S -m unittest discover -v
cd lean
lake build MathProof replay
lake env lean Check.lean
cd ..
~~~

These commands check the index, run regressions and build the Lean components. Tests simulate solver and replay dispatch. Compiling the checker by itself accepts no real proof.

[Order-20 exclusions](order20.md) · [Order-20 census](census20.md) · [Order 19 and earlier](order19.md) · [Bound through order 22](bound22.md)
