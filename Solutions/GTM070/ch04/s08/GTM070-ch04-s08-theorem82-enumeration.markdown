# Theorem 8.2. Enumeration of the top-dimensional cells

**Label:** Theorem 8.2. Enumeration of the top-dimensional cells

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch04-s08-homology-groups-of-a-pseudomanifold.tex#L60-L64)

Form a finite graph whose vertices are the top cells and whose edges are the codimension-one faces, joined to the two top cells incident with them. Multiple edges are allowed. Condition (3) of Definition 8.1 makes this graph connected. Choose a spanning tree and a root, and list its vertices in nondecreasing distance from the root. Every vertex $E_i$ other than $E_1$ has a parent $E_{p(i)}$ with $p(i)<i$. Let $F_i$ be the face corresponding to that tree edge. These are distinct and give the required enumeration and common faces.

Choose the root orientation. Since the incidence numbers on each $F_i$ are nonzero and have absolute value one, exactly one orientation of $E_i$ is coherent with its already oriented parent. Induction determines all orientations uniquely. If a global coherent orientation exists, reverse it everywhere if necessary to match the root. Its restriction to the tree satisfies these same unique choices, so the resulting orientations are globally coherent.
