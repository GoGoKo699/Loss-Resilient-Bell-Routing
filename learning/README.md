# Learning route · Bell routing after the hub leaves

## From the source to the problem

Michael A. Nielsen and Isaac L. Chuang, [*Quantum Computation and Quantum Information*](https://assets.cambridge.org/97811070/02173/toc/9781107002173_toc.pdf), 10th anniversary edition.

Use §§1.3.6 and 10.5 to pass from a Bell state to signed Pauli constraints. A row and a column meeting at just one site anticommute. Adding one shared helper gives a second overlap and restores commutation. The critical calculation reverses this reasoning locally. Two global checks must still anticommute *at* the selected sites, while all other sites admit compatible measurements. Track these signs before considering a lost qubit.

## Thirty milestones

The measurement rule and separability test rest on local Pauli signs. The larger part of the map explains how a whole family of grids protects those signs. The first 10 build the background. The remaining 20 develop the argument. Read each step after the one above it. The links give the derivations and any additional dependencies.

### Background and preliminaries

**M01 · What survives setup?** Count one leaf qubit from each initial Bell pair. [One request on a damaged star](../science/star.md)

**M02 · Who knows the request?** Place the choice strictly after loss and broadcast. [One request on a damaged star](../science/star.md)

**M03 · What costs communication?** Separate the setup alphabet from survivor messages. [One request on a damaged star](../science/star.md)

**M04 · How does a hub projector act remotely?** Transfer the transpose across maximally entangled halves. [One request on a damaged star](../science/star.md)

**M05 · What is a stabilizer projector?** Intersect signed eigenspaces of commuting Pauli strings. [One request on a damaged star](../science/star.md)

**M06 · How many signs matter?** Compute rank from independent constraints. [One request on a damaged star](../science/star.md)

**M07 · Which correlations survive loss?** Trace out identity factors on erased sites. [One request on a damaged star](../science/star.md)

**M08 · When do bystanders share a basis?** Test local Pauli commutation. [One request on a damaged star](../science/star.md)

**M09 · How do two signs force entanglement?** Identify the unique signed Bell eigenspace. [One request on a damaged star](../science/star.md)

**M10 · What design problem remains?** Seek a commuting family with surviving check pairs. [One request on a damaged star](../science/star.md)

### Narrative and innovation

**M11 · How are users indexed?** Interpret two field vectors as a physical leaf label. [Commuting grids over an even field](../science/grids.md)

**M12 · Which linear maps define rows?** Group users by a common affine residue. [Commuting grids over an even field](../science/grids.md)

**M13 · Which maps define columns?** Shift the diagonal slopes cyclically. [Commuting grids over an even field](../science/grids.md)

**M14 · Why is each grid complete?** Invert the row-column slope difference. [Commuting grids over an even field](../science/grids.md)

**M15 · Where do grids intersect?** Count the free coordinate across distinct indices. [Commuting grids over an even field](../science/grids.md)

**M16 · What does transversality guarantee?** Exclude repeated incidences of two users in like directions. [Commuting grids over an even field](../science/grids.md)

**M17 · What is the helper for?** Repair odd within-grid overlaps. [Commuting grids over an even field](../science/grids.md)

**M18 · Why use an even field?** Verify the cross-grid commutation parity. [Commuting grids over an even field](../science/grids.md)

**M19 · How does setup scale?** Count independent signs and controlled additions. [Commuting grids over an even field](../science/grids.md)

**M20 · Which grids can a lost user disable?** Test four differences against direction spaces. [Surviving arbitrary flagged losses](../science/proof.md)

**M21 · How are helper losses counted?** Charge the associated grid once. [Surviving arbitrary flagged losses](../science/proof.md)

**M22 · Why is one choice left?** Compare four times the losses with the number of grids. [Surviving arbitrary flagged losses](../science/proof.md)

**M23 · How are two checks formed?** Cross a target row with the other target column. [Surviving arbitrary flagged losses](../science/proof.md)

**M24 · What if the users share a row?** Evaluate the symmetric difference including the helper. [Surviving arbitrary flagged losses](../science/proof.md)

**M25 · How is the pair delivered?** Combine the clean supports and measured signs. [Surviving arbitrary flagged losses](../science/proof.md)

**M26 · What data describes local anticommutation?** Encode each site by generator-pair indicators. [Surviving arbitrary flagged losses](../science/proof.md)

**M27 · Which cuts forbid routing?** Diagonalize commuting restrictions in two block bases. [Surviving arbitrary flagged losses](../science/proof.md)

**M28 · Why must many generators remain?** Force binary independence on any n−1 users. [Surviving arbitrary flagged losses](../science/proof.md)

**M29 · How does rank price a message?** Compare the branch eigenvalue to the unconditional mixture. [Surviving arbitrary flagged losses](../science/proof.md)

**M30 · How general is optimality?** Combine the fixed-loss family with the restricted converse. [Surviving arbitrary flagged losses](../science/proof.md)

[Overview](../README.md) · [Research sources](../references/RELATED_WORK.md) · [Finite checks](../verification/check.py)
