# Sources for verification through 18 vertices

[Home](README.md) · [简体中文](REFERENCES.zh-CN.md) · [Order 18](proofs/eighteen.md) · [Order 17](proofs/README.md)

- Ivan Filković, [Conway's thrackle conjecture, an upper bound of 5n/4](https://arxiv.org/abs/2612.01414), arXiv:2612.01414, 2026. Theorem 1.1 supplies the external result through 16 vertices, including the 15-vertex input used by five rows. See also Definition 2.1 and Lemma 3.3 for drawing conventions and parity. The [author's implementation](https://github.com/trivial-si/ctc/tree/80fed7267f0df626ac98b610164c63117e195310) is an external reference for the graph labels.
- Ivan Filković, [arXiv:2612.39642v1](https://arxiv.org/abs/2612.39642v1), 2026. The three W22 rows in the historical ledger rely on Theorem 1.1(b) and Lemmas 4.2 and 4.3. See [§4 of the order-18 argument](proofs/eighteen.md) for the numerical reductions.
- Grace Misereh and Yuri Nikolayevsky, [Thrackles containing a standard musquash](https://dmtcs.episciences.org/articles/4534/download#page=4), §2.1, Lemma 1. Background for shortening a three-edge path. This version spells out the required special case in [§3](proofs/README.md).
- The historical proofs use [CaDiCaL](https://github.com/arminbiere/cadical) with text LRAT output. The checker uses the [Lean 4](https://github.com/leanprover/lean4) standard library. Neither solver binaries nor external source trees are redistributed.

The two external computational results explain the historical argument. The command `reproduce.py --through 18` computes these cases directly without reading third-party certificates. No priority claim is made.
