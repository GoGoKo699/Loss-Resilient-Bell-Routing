# Bell routing after the hub leaves

A hub shares one Bell pair with every user and helper. It measures its halves, broadcasts a short record and leaves. Up to t leaves then disappear, with their identities reported. Can *any* two surviving users chosen afterward still obtain a perfect Bell pair?

**Yes.** For each fixed t ≥ 1 and n = q^(8t) users, where q is a power of two at least 4t+1, use 4t+1 additional helpers. The hub needs at most 2(4t+1)√n broadcast bits. For protocols whose conditional leaf states are normalized stabilizer projectors, this order is optimal.

| Resource | Cost and guarantee |
|---|---|
| Initial entanglement | One ideal hub link per user and helper |
| Setup | Measure commuting Pauli checks on a family of grids |
| Loss and request | Up to t flagged erasures before selecting one surviving user pair |
| Recovery | Single-site Pauli measurements, free classical communication and local corrections |

Each lost user can disable at most four candidate grids for the requested pair. A surviving grid supplies two correlations that force a Bell state. The setup cost counts broadcast bits, with no gate-depth restriction at the hub. The lower bound does not cover arbitrary nonstabilizer protocols or imply a cost for every possible star size.

## Read the argument

1. [One request on a damaged star](science/star.md)
2. [Commuting grids over an even field](science/grids.md)
3. [Surviving arbitrary flagged losses](science/proof.md)

[Learning route and 30 milestones](learning/README.md) · [Sources and scope](references/RELATED_WORK.md) · [Reading guide](llms.txt)

## Reproduce the checks

Run [the test program](verification/check.py) from the repository root with Python 3.10 or later and the standard library.

~~~sh
python3 -B verification/check.py
~~~

The program tests the five grids for one loss over the eight-element field, checks every slope relation and counts forbidden grids for sample erasures. It also exhausts local anticommutation on a small square including shared rows and columns.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
