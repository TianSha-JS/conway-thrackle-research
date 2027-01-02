# Reproducing v1.0 from source

[简体中文](global.zh-CN.md) · [Home](../README.md) · [Proof](../proofs/global.md) · [Evidence](../RESULTS.md) · [Lean](../lean/README.md)

Extract the ZIP to a writable location. Run everything below from the folder containing `reproduce.py`. No Git clone, previous release, proof archive or private directory is needed. Use 64-bit CPython 3.12, with assertions enabled. The quick check needs only the standard library. All project data is local. External tools must be installed separately and can be prepared before going offline.

## 1. Check the finite tables

~~~sh
python -B -S reproduce.py --audit-global
python -B -S reproduce.py --audit-global --out runs/global
~~~

Require exit code zero and `GLOBAL AUDIT PASS`. The first command writes no table files. The second needs a **new** directory and exports a standalone HTML atlas, the two small tables, `rows.csv` and its SHA-256. When following links to other files, open the [atlas in the original tree](../diagrams/global/index.html). The exported copy has the same relative links.

- [long-faces.csv](../certificates/long-faces.csv) reports the number of rows, minimum right-minus-left margins for (G)'s and (C)'s row inequalities, and the number of zero first margins at each length.
- In `rows.csv`, `d` is length. `hex,oct,dec` are sorted segment multisets with `+` separators and `-` for empty. `A` counts sides facing a 12-face. `g,p,q,W,N,R` follow [§§2–5](../proofs/global.md). The last two columns are the margins. Compare its digest with [rows.sha256](../certificates/rows.sha256). The digest covers the uncompressed ASCII CSV with LF endings.
- [octagons.csv](../certificates/octagons.csv) lists the 22 partitions of 8. Treat every length-three segment as facing a 16-face to minimize the rebate.
- [face_rows.py](../algorithms/face_rows.py) builds nondecreasing partitions. [global_bound.py](global_bound.py) checks the rows and compares the summaries, full-table digest and atlas bytes. [Tests](../tests/test_global.py) count multisets a second way via multiplicities. The 39,911 rows are **not** drawings. For lengths at least 28 see the uniform estimate in §5.

## 2. Check the Lean arithmetic

Install the [pinned Lean toolchain](../lean/lean-toolchain) and Lake. The first use may require a download. Run

~~~sh
python -B -S reproduce.py --audit-global --lean
~~~

This adds `lake build MathProof` and `lake env lean Check.lean` in `lean/`. Require `GLOBAL LEAN PASS` followed by `GLOBAL AUDIT PASS` and zero exit. Inspect the theorem statements and their printed axioms. The two final theorems are `ThrackleGlobal.globalBound` and `ThrackleGlobal.withoutTwelve`. They take a count assembly with explicit census hypotheses. Building them neither constructs the embedding nor checks any LRAT proof.

## 3. Audit finite input generation without solving

~~~sh
python -B -S reproduce.py --audit-global --inputs
~~~

This runs the following source audits in order. They overlap, so the counts cannot be added to measure distinct proofs.

| Stage | Coverage |
|---|---|
| [`--audit22`](bound22.md) | 296 inputs including all 291 general inputs through 18 and five additional inputs |
| [`--audit19`](order19.md) | 31 local inputs for B19 |
| [`--audit20`](order20.md) | 29 shards for the two required theta graphs |
| [`--audit21`](README.md) | 16 leaves plus the direct T03 input |

Require `GLOBAL INPUTS PASS` and a successful exit. Each audit can be run separately. The package CI splits these checks into jobs. A formula digest or coverage check does not establish unsatisfiability.

## 4. Recompute the local finite proofs

**This is the expensive route.** Install Lean 4.36.0, Lake, a native toolchain and CaDiCaL with text LRAT output (2.1.2 recommended). Check `lake env lean --version` inside `lean/` and `cadical --version` on PATH, or supply `--solver PATH`. See [order 21](README.md) for setup and troubleshooting. The wrapper accepts the cited H16 and W22 results.

~~~sh
python -B -S reproduce.py --rebuild-global --cache proof-cache
~~~

The wrapper runs the arithmetic checks, builds the compiled replay tool and executes these four commands in order. They can also be run individually to resume work.

~~~sh
python -B -S reproduce.py --original --cache proof-cache
python -B -S reproduce.py --bipartite19 --cache proof-cache
python -B -S reproduce.py --thetas20 --cache proof-cache
python -B -S reproduce.py --theta21 --cache proof-cache
~~~

These cover 49 + 51, 31, 29 and 16 local proof inputs respectively. Success requires a zero exit and `GLOBAL FINITE PASS` from the wrapper. It stops at the first failed stage. Old cache hits must pass replay again. Preserve the cache between runs. Creating a file named `STOP` at repository root requests a cooperative stop at a checkpoint. A running third-party solver may take longer to return.

The ZIP contains no solver, compiled objects or large proof volumes. A fresh solver run may need substantial RAM, disk space and time. The full sequence has no measured v1.0 runtime or hardware guarantee. A failed or interrupted run supplies no mathematical conclusion. Keep generated outputs outside the files you distribute.

**Scope of independence.** [Alternative lower-order commands](bound22.md) and [direct T03](README.md) can test individual dependencies. Neither eliminates all uses of W22 in the face-distance argument. Direct T03 has no confirmed full solve and replay here. The shared wrapper makes no claim of verifying external proof archives. Review the [written proof](../proofs/global.md), including the geometric lemmas, separately.

## 5. Regression checks

~~~sh
python -B -S -m verification
python -B -S -m unittest discover -v
~~~

The unit suite exercises failure paths and mocks expensive dispatch. It does not start a real solver. To study the earlier 21-vertex result, see [the two routes](README.md).
