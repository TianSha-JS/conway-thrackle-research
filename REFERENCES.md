# References for the 17-vertex check

[Home](README.md) · [简体中文](REFERENCES.zh-CN.md) · [Mathematical argument](proofs/README.md)

- Ivan Filković, [Conway's thrackle conjecture, an upper bound of 5n/4](https://arxiv.org/abs/2612.01414), arXiv:2612.01414, 2026. Theorem 1.1 supplies the external result through 16 vertices, including the 15-vertex input used by five rows. See also Definition 2.1 and Lemma 3.3 for drawing conventions and parity. The [author's implementation](https://github.com/trivial-si/ctc/tree/80fed7267f0df626ac98b610164c63117e195310) is an external reference for the graph labels.
- Grace Misereh and Yuri Nikolayevsky, [Thrackles containing a standard musquash](https://dmtcs.episciences.org/articles/4534/download#page=4), §2.1, Lemma 1. Background for shortening a three-edge path. This version spells out the required special case in [§3](proofs/README.md).
- The historical proofs use [CaDiCaL](https://github.com/arminbiere/cadical) with text LRAT output. The checker uses the [Lean 4](https://github.com/leanprover/lean4) standard library. Neither solver binaries nor external source trees are redistributed.

This list documents dependencies for v0.1. It does not claim that every individual exclusion first appeared here.
