# Lemma 15.26

**Label:** Lemma 15.26, verification of the double-dual isomorphism

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch15-s05-adjoints.tex#L291)

## Solution

Let $D=\mathbb Q_p/\mathbb Z_p$ and write $A^*=\operatorname{Hom}_{\mathbb Z_p}(A,D)$. When $A=\mathbb Z_p$, evaluation at one identifies $A^*$ with $D$. Thus $A^{**}=\operatorname{End}_{\mathbb Z_p}(D)$.

Each endomorphism preserves $D[p^m]=p^{-m}\mathbb Z_p/\mathbb Z_p$, a cyclic group of order $p^m$. It acts there by a unique scalar $a_m$ modulo $p^m$. Compatibility under inclusion gives $a_{m+1}\equiv a_m\pmod{p^m}$. Conversely every such compatible sequence acts on the union of these finite subgroups, which is all of $D$. Hence the endomorphism ring is $\varprojlim_m\mathbb Z/p^m\mathbb Z=\mathbb Z_p$. Under this description evaluation at $a\in\mathbb Z_p$ is exactly multiplication by $a$, proving the natural isomorphism.

For $A\simeq\mathbb Z_p^n$, finite direct sums commute with both dualizations, and the evaluation map is the direct sum of these rank-one maps. It is therefore an isomorphism. In the lemma, nondegeneracy embeds $B$ into $A^*$. Any map $B\to D$ extends to $A^*$ since $D$ is divisible and hence injective over the PID $\mathbb Z_p$. The extension is evaluation at some $a\in A$, and restricting back gives $b\mapsto(a,b)$. Nondegeneracy in the other variable proves uniqueness.
