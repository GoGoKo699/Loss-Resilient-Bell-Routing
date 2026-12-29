# One request on a damaged star

Let N=n+s be the number of leaves, including s assistants who can be lost but cannot be endpoints. Initially each leaf and the hub share (|00⟩+|11⟩)/√2. The hub operates on its N halves only and broadcasts a label from a fixed alphabet, charged by the ceiling of its log₂ size. Before losses the leaves retain exactly their one qubit each. There is no private setup side channel. The hub exits. An adversary may erase up to t leaves and specify any two distinct surviving users. Survivors know the erasure set and request and may use local operations and classical communication. They must deliver a perfect Bell state deterministically on the requested pair. No simultaneous or subsequent request is promised.

For a collection of independent commuting Pauli checks G₁,…,G_r, let P be their joint eigenspace projector for a given sign pattern. Measuring the transposed checks on the hub yields these signs and prepares the leaves in P/tr P. Indeed the initial state is maximally entangled across the hub cut, so the unnormalized leaf density after projector Pᵀ is P/2ᴺ. Independence implies tr P = 2^(N−r), by expanding the product of signed projectors and taking the trace. Broadcast the r signs. Dependent checks need no extra bits because their signs follow from known Pauli multiplication.

## Two checks suffice for a chosen pair

Suppose two signed stabilizers are identity on all erased qubits. Their correlations survive tracing out those qubits. If they anticommute locally at exactly the two selected sites u,v, their local factors commute everywhere else. Each other survivor measures the common Pauli axis there, ignoring identities, and communicates the result. Conditional on any nonzero outcome the remaining pair obeys two signed two-qubit checks with anticommuting axes on each site. Local Clifford changes send these to XX and ZZ and a one-site Pauli fixes both signs. Their joint eigenspace has rank one, so the pair is a Bell state even from a highly mixed initial subspace.

The design problem is to provide enough redundant choices of these two checks without making the hub announce a separate pair for each request.

---

[Overview](../README.md) · [Commuting grids over an even field](grids.md) · [References](../references/RELATED_WORK.md)
