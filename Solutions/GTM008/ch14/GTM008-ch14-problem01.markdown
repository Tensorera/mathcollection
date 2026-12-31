# Problem.

[ZF proof request](../../../ConvertedLatex%28EN%29/GTM008/chapters/ch14-another-interpretation-of-v-b.tex#L822) · [Theorem 14.24](../../../ConvertedLatex%28EN%29/GTM008/chapters/ch14-another-interpretation-of-v-b.tex#L781) · [Canonical filter](../../../ConvertedLatex%28EN%29/GTM008/chapters/ch14-another-interpretation-of-v-b.tex#L127)

**Status:** Solved

Use the ground code of a name, distinguishing $\check u$ from the name $u$ it codes. Internally, given a ground name code $w$ and the canonical filter $F$, let $E_F(w)$ be its well-founded evaluation. It is defined recursively by collecting $E_F(z)$ for $z\in\operatorname{dom}w$ whose coefficient $w(z)$ belongs to $F$. This recursion takes place on the set of subnames of $w$, with the ground rank function as a decreasing ordinal labeling. In particular it is a set recursion in ZF. The class $M[F]$ contains the code, this labeling and $F$, and its transitive ZF construction therefore contains the unique evaluation. The evaluation computed there agrees with the ambient one by induction on the labeling, since the recursion uses only the given domains and membership in $F$.

We claim $[E_F(\check u)=u]=1$ for every ground name $u$. Induct on name rank. For every $x$, the evaluation rule and bounded quantification over the checked domain give

```math
[x\in E_F(\check u)]=\bigvee_{z\in\operatorname{dom}u}([\check{u(z)}\in F]\wedge[x=E_F(\check z)])=\bigvee_{z\in\operatorname{dom}u}u(z)[x=z]=[x\in u].
```

The middle equality uses the canonical filter coefficients and the induction hypothesis. Extensionality proves the claim, including the empty name. Thus every name has value $1$ for belonging to $M[F]$. Taking the universal meet gives $[V=M[F]]=1$. All recursions used a set of subnames for each given code, and no generic filter, countable model or choice of representatives was needed.
