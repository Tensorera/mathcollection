# Remark after Theorem 2.2 — homomorphisms

**Label:** Remark after Theorem 2.2 — homomorphisms

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch02-s01-point-maps-and-set-maps.tex#L34-L44)

Let $\Phi$ be a measure-preserving Boolean sigma-homomorphism from the target measure algebra to the source measure algebra of two Polish Borel probability spaces. By the standard Borel representation theorem identify the target measurably with a Borel subset $Y$ of the Cantor space $\{0,1\}^{\mathbb N}$ via a Borel isomorphism $e$. Let $C_j$ be the set of sequences with $j$th coordinate one. Choose measurable representatives $A_j$ of $\Phi([e^{-1}C_j])$ and define $F(x)=(\chi_{A_j}(x))_j$.

The map $F$ is measurable. The collection of Borel sets $C$ in the Cantor space satisfying $[F^{-1}C]=\Phi([e^{-1}C])$ is a sigma-algebra, because inverse images and $\Phi$ preserve complements and countable unions. It contains every coordinate set and hence all Borel sets. Taking $C=Y$ shows $F\in Y$ almost everywhere. Define $\phi=e^{-1}F$ there and assign a fixed target point on the exceptional null set. This is measurable and realizes $\Phi$ on all Borel sets, hence preserves measure.

If two realizations exist, their coordinate tests agree outside a countable union of null sets. The coding is injective, so the realizations agree almost everywhere. The construction never requires surjectivity of $\Phi$.
