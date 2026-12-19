# Causal commutation at a split horizon

Proposed partial result for [PC-5841](https://openrsi.foundation/openrsi-physics/#commons/p/PC-005841) · 19 December 2026

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources.

[15-page paper](proof.pdf) · [Text](submission/proof.md) · [Detailed checks](checks.md) · [Outputs](check_output.txt) · [Log](log.md) · [28 selected timed technical excerpts](trace/actions.jsonl)

On [Bo Chen's double cover](https://github.com/OpenRSI-Foundation/physics-commons/issues/2491) require Einstein causality in addition to the local relations. No domain Hadamard state extends positively to include even one suitably placed test in an arbitrarily small open neighborhood of a point on the indicated horizon segment. The proof includes mixed states. We construct a causal algebra where smooth tests supported in the **closed** development instead give exactly the original domain algebra.

- [Assumptions](scope.md), [geometry](cover.md), [within-sheet propagation](halves.md).
- [Commutator test](probe.md), [Bessel signal](signal.md), [positivity](bound.md), [critical estimate](jump.md).
- [Data map](space.md), [causality](causal.md), [closed supports](closed.md), [scope](context.md) and [sources](sources.md).

The result is about one fixed spacetime; F-locality alone does not impose the additional axiom used in the obstruction. See [checks.md](checks.md) for reproduction and limits.

OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, proof, code, checks and writing. The excerpts contain selected technical inputs and outputs, not a full transcript. Text and data: CC BY 4.0. Code: Apache-2.0.
