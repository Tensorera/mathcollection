# Chapter 11 · Proposition 11.17.

**Label:** Proposition 11.17.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-part-iibanach-spaces.tex#L561-L563)

**Status:** Solved

Let $Z=\{x:\sigma(x)=0\}$. Absolute homogeneity and the triangle inequality make it a linear manifold. It is closed by continuity of $\sigma$. A point belongs to the closure of $\{0\}$ precisely when every pseudometric ball about it contains zero, equivalently when $\sigma(x)=0$. Thus $Z=\overline{\{0\}}$. The proof's symbol $\mathcal L$ denotes the same zero space called $\mathcal Z$ in the statement.

If $x-y\in Z$, then $|\sigma(x)-\sigma(y)|\le\sigma(x-y)=0$. Hence $N(x+Z)=\sigma(x)$ is well-defined. Its value is zero exactly on the zero coset, and $N(\lambda(x+Z))=|\lambda|N(x+Z)$ and $N((x+Z)+(y+Z))\le N(x+Z)+N(y+Z)$ follow from the corresponding pseudonorm identities. Thus it is a norm. The pseudometric equivalence relation $d(x,y)=0$ is precisely equality of the two cosets, and the induced metric is $N((x+Z)-(y+Z))=\sigma(x-y)=d(x,y)$. This proves the final identification.
