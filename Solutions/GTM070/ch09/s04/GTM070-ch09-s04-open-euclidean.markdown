# Theorem 4.1. Case 4, open subsets of Euclidean space

**Label:** Theorem 4.1. Case 4, open subsets of Euclidean space

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch09-s04-statement-and-proof-of-the-poincare-duality-theorem.tex#L220-L235)

A nonempty open convex subset $W$ of $\mathbb R^n$ is homeomorphic to $\mathbb R^n$. Translate an interior point to zero and put $p(x)=\inf\{t>0:x\in tW\}$. Convexity gives subadditivity and positive homogeneity. An interior ball bounds $p(x)$ by a constant times $\|x\|$, so $p$ is continuous, and openness gives $W=\{p<1\}$. The map $x\mapsto x/(1+p(x))$ is a homeomorphism onto $W$ with inverse $y\mapsto y/(1-p(y))$. Thus duality holds on open convex sets, and also on the empty set.

Induct on the size of a finite family of open convex sets. Intersecting its last member with the union of earlier members gives a union of fewer open convex sets. Consequently Case 2 applies by induction to the two pieces and their intersection. Finally any open subset of Euclidean space is a countable union of open balls by second countability. Its increasing finite unions satisfy duality, and Case 3 gives the result.
