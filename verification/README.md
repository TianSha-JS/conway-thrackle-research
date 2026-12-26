# Reproduction guide · v0.1

[Home](../README.md) · [简体中文](README.zh-CN.md) · [Case index](../certificates/CASES.md) · [Lean](../lean/README.md)

Use an independent checkout. All commands below start in the repository root. Use **Python 3.12**, with assertions enabled, and run `python -B -m verification --help` for options. No third-party Python package is needed. Keep all four proof parts and preserve binary files exactly. The program rejects optimized Python because the semantic auditors rely on assertions.

## 1. Check the census and the packaged data

~~~sh
python -B -m verification
python -B -m unittest discover -v
~~~

Expect `CENSUS PASS`, `RECEIPTS PASS` and `FILES PASS` from the first command. It compares two Python enumerations, reconstructs the labelled chains, reads the list in the Lean source, checks the two JSON records, hashes the four proof parts and checks their concatenated gzip digest. Reading the Lean list is a text comparison. For kernel checking see [the Lean instructions](../lean/README.md).

## 2. Regenerate and audit the formulas

~~~sh
python -B -m verification generate --case d_6_6_6 --out runs/formulas
python -B -m verification audit --case d_3_6_9
python -B -m verification audit --all
~~~

`generate` constructs an input and compares its SHA-256 with [L17](../certificates/L17.json). The first command saves `runs/formulas/d_6_6_6/input.cnf` and its wire map. `audit` also checks the physical clauses against the geometric constraints. The second command exercises a shortening case, including an H15 check. The third runs all 49 sequentially. Expect `AUDIT PASS  49 cases` at the end. This step uses neither a solver nor LRAT.

## 3. Replay the bundled 17-vertex proof

Install the [pinned Lean toolchain](../lean/lean-toolchain) and Lake. The first build may download Lean. The package has no Mathlib dependency. To check only the archived bytes, run the first command. The second also regenerates and audits the formula, then calls the Lean checker.

~~~sh
python -B -m verification unpack
python -B -m verification replay
~~~

The default case is `d_6_6_6`. The program joins the four parts in order, decompresses them, matches 224,587,993 bytes to the archived SHA-256 and checks the number of lines. The checker round-trips 350,433 clauses and accepts 967,806 actions. Look for `LRAT ACCEPTED` and a final `REPLAY PASS`. To use a locally built executable, add `--checker PATH_TO_REPLAY`. It must have access to its Lean runtime libraries.

## 4. Replay historical proofs for the full level

This route requires the missing streams. The repository ships one of the 49, with no bundled download credentials or private URLs. A flat `archive/` directory can hold `CASE.lrat` or `CASE.lrat.gz`, for example `archive/w_6_12.lrat`. The original layout is also recognized. For each ordinary row the path is `<source>/proof.lrat.gz`, while each pilot uses `<source>.lrat`, relative to the supplied archive. See the `source` field in [L17.json](../certificates/L17.json).

~~~sh
python -B -m verification replay --all --archive archive
~~~

The preflight checks that every requested proof is present. Missing files stop the run before it processes any case. An external file takes precedence over the bundled example. The digest of the uncompressed proof, byte count and action count must match the historical row. A successful complete run reports **49 proofs and 129,914,097 checked actions**. Use only trusted local executables. The archive is opened for reading.

## 5. Reproduce from scratch without the archive

Use [CaDiCaL](https://github.com/arminbiere/cadical) with text LRAT output. The historical toolchain used version 2.1.2. Put `cadical` on the executable search path or pass `--solver PATH_TO_CADICAL`. Lean and Lake are required for the final check.

~~~sh
python -B -m verification solve --case d_6_6_6 --out runs/fresh
python -B -m verification solve --all
~~~

These are alternative scopes. Each input is regenerated, digest-checked and audited. The solver is invoked with `--lrat --no-binary`. A solver exit status of 20 advances to the independent Lean checker. Only an accepted proof counts. Fresh LRAT bytes and action counts can vary by solver version or settings. The CNF digest must always match. This route does not require the 48 external proofs.

## Resource use and failures

- Every multi-case command runs sequentially. By default each case uses a temporary working directory under the current directory which is removed on exit. Keep a new output directory with `--out runs/NAME` to inspect logs, formulas and uncompressed proofs. Existing case directories are refused.
- The original proof streams total about 43.9 GB before compression. A fresh solve can take substantial CPU time and disk space. Start with one case. Multiple IDs may follow `--case`. No cases are silently skipped.
- A nonzero exit code, assertion failure, missing executable, digest mismatch or timeout means the run did not verify the requested scope. Placing a file named `STOP` in the root requests cancellation at the next Python checkpoint. This does not kill an external process already running.
- When reporting a result, name the case, command, version and last passing stage. A newly generated proof can be checked without claiming it is byte-identical to the historical one. See [evidence limits](../RESULTS.md).
