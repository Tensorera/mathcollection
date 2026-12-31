# 14.2 — Subgroups corresponding to Cartan and Borel subalgebras

**Label:** 14.2 (unnumbered reader check)

[Source](../../../../ConvertedLatex%28EN%29/GTM021/chapters/ch14-s02-subgroups-of-a-semisimple-group.tex#L10)

**Status:** Solved

Let $G$ be the connected semisimple group in characteristic zero and let $\mathfrak a$ be either a Cartan or a Borel subalgebra of $\mathfrak g$. Put $S=\{g\in G:\operatorname{Ad}(g)\mathfrak a=\mathfrak a\}$. It is a closed subgroup, being a point stabilizer for the action on the Grassmannian. The differential of its orbit map at the identity is $X\mapsto(Y\mapsto[X,Y]\bmod\mathfrak a)$ on $\mathfrak a$. In characteristic zero the orbit map is separable, so its kernel equals $\mathcal L(S)$. Hence $\mathcal L(S)=\mathfrak n_{\mathfrak g}(\mathfrak a)=\mathfrak a$ by the self-normalizing property in the question. The required connected subgroup is $S^\circ$.

For a Cartan subalgebra $\mathfrak t$, use the root decomposition of $\mathfrak g$. The connected subgroup $S^\circ$ fixes $\mathfrak t$ pointwise by the characteristic-zero invariant-vector theorem since $\mathfrak t$ is abelian. It consequently preserves every one-dimensional root space. Its adjoint image is diagonal and its kernel is finite because the center of a semisimple group is finite. A unipotent element would have unipotent diagonal adjoint image, hence identity image, and would then have finite order, impossible for a nonidentity unipotent in characteristic zero. The subgroup is commutative by §13.4, and its commuting semisimple elements are simultaneously diagonalizable. It is a torus and is maximal since a larger torus would have Lie algebra centralizing $\mathfrak t$, whose centralizer is $\mathfrak t$ itself.

For a Borel subalgebra $\mathfrak b$, Lie's theorem triangularizes its action in a faithful finite-dimensional representation. The resulting flag is stable under $S^\circ$ by the characteristic-zero invariant-subspace theorem. Thus $S^\circ$ is contained in an upper triangular group and is solvable. Any connected solvable closed overgroup has solvable Lie algebra containing $\mathfrak b$, hence the same Lie algebra by maximal solvability of $\mathfrak b$, and equals $S^\circ$ by dimension and connectedness. This gives the Borel subgroup.
