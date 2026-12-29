# Surviving arbitrary flagged losses

For users u and v let R(u), C(u), R(v), C(v) denote their augmented rows and columns in one grid. Reject a grid if a lost site belongs to any of these four sets. A lost user w differs from the requested sites. For each of the four families separately, sharing the coset of the target means that the nonzero difference w−u or w−v lies in the corresponding direction. Pairwise trivial intersections within a family allow this in at most one grid. Thus w rules out at most four grids, and a lost helper rules out only its own. At least one grid survives since s=4t+1.

In any surviving grid take the products of checks

    A = X(R(u)) Z(C(v)),      B = X(R(v)) Z(C(u)).

Keep their Hermitian product signs, including phases from overlapping X and Z factors. Their local anticommutation indicators are the symmetric difference of R(u)∩C(u) and R(v)∩C(v). These intersections are {u,helper} and {v,helper}. Thus precisely u and v anticommute. This calculation also covers coincident rows or coincident columns. All erased factors are identities by the grid test. The [two-check procedure](star.md) delivers the requested Bell pair. Only the union of those four lines is needed, so at most 4(√n+1) other measurements suffice. Finding the grid uses just finite-field labels of the endpoints and losses.

## Why stabilizer setup requires many bits

Consider any nonzero broadcast branch whose pre-loss state is a normalized projector for r independent commuting Pauli generators. At each leaf form a binary vector of length binom(r,2) recording whether each generator pair anticommutes locally. Global commutation means these vectors sum to zero over all leaves.

If any nonempty proper subset of users has sum zero, all generator restrictions commute on that subset and also on its complement including helpers. Choosing local Hermitian Pauli factors and absorbing global signs, the generators are simultaneously diagonal in a product of two block eigenbases. The branch projector is then separable across this cut. Classical communication and local operations cannot create a Bell pair across it even without losses, contradicting determinism. A mixture of successful branches cannot repair this since a pure target requires every nonzero branch to give that target.

In particular the vectors of any n−1 users are independent over the binary field. Hence binom(r,2) ≥ n−1. Finally, ignoring the broadcast gives the maximally mixed leaf state by no signalling. A branch of probability p and rank 2^(N−r) contributes eigenvalue p/2^(N−r) to a positive summand of that average. It follows that p ≤ 2^(−r). Even when r varies between messages every message therefore has probability at most 2^(−r_min), with r_min the least integer satisfying the binomial inequality. At least r_min broadcast bits are required.

This lower bound uses only loss-free demands. The construction shows that fixed loss tolerance on the stated family does not change the order of this communication cost.

---

[Commuting grids over an even field](grids.md) · [Learning route](../learning/README.md) · [References](../references/RELATED_WORK.md)
