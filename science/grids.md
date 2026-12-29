# Commuting grids over an even field

Set s=4t+1 and d=s−1. Take q a power of two with q ≥ s. Label users by (x,y) in V × V with V the d-dimensional vector space over the q-element field. Thus n=q^(2d). Select distinct field elements a₁,…,a_s with indices read cyclically. In grid i use the two direction spaces

    R_i = {(x, a_i x) : x in V},
    C_i = {(x, D_i x) : x in V},
    D_i = diag(a_{i+1},…,a_{i+d}).

The rows are the affine cosets of R_i, and columns the cosets of C_i. A row is labeled by y−a_i x and a column by y−D_i x. Each grid has √n rows and √n columns, each of size √n.

1. In grid i, D_i−a_i I is invertible, so a row and a column meet in one user.
2. For i ≠ j, D_j−a_i I has exactly one zero diagonal entry. Intersecting a row of i with a column of j therefore gives either zero users or q users.
3. For distinct indices the two row directions intersect only at zero, and so do the two column directions. For columns this follows because every diagonal position changes when the cyclic index changes.

Adjoin helper i to every row and every column of its own grid. Place X on every member of an augmented row and Z on every member of an augmented column. All row checks commute with each other, as do all column checks. Within a grid the overlap across types now has size two. Across grids it has size zero or q, since the helpers differ. All overlaps across types are even. This explains both the helper and the even-field condition.

Choose independent generators of the binary Pauli span by elimination. Each original check equals a product of generators up to a known sign. Use the [hub measurement](star.md) on the independent list. It needs at most 2s√n bits. Individual many-site Pauli measurements at the hub can be realized by a fresh parity ancilla, local changes of basis and one controlled addition per checked site, followed by ancilla measurement. Selecting a subset of the original checks gives at most 2s√n(√n+1) controlled additions. This is an upper bound on setup work, not a shallow circuit claim.

---

[One request on a damaged star](star.md) · [Surviving arbitrary flagged losses](proof.md) · [References](../references/RELATED_WORK.md)
