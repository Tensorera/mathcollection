# 24.2. Formula (12).

**Label:** 24.2. Formula (12).

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/back01-s24-ss24-the-language-of-the-predicate-calculus.tex#L60)

**Status:** Solved

Let $C(P;x,y,z)$ be the conjunction

```math
P(x,x)\land((P(x,y)\land P(y,z))\to P(x,z))
\land((P(x,y)\land P(y,x))\to x=y)
\land(P(x,y)\to(P(xz,yz)\land P(zx,zy))).
```

Put $D(P;x,y,z)=C(P;x,y,z)\land(P(x,y)\lor P(y,x))$. The preserved partial-order abbreviation is $\forall x\forall y\forall z\,C(P;x,y,z)$, and the preserved full-order abbreviation uses $D$ instead. The required sentence is

```math
\forall P\bigl((\forall x\forall y\forall z\,C(P;x,y,z))\to
\exists Q\forall x\forall y\forall z\forall u\forall v
(D(Q;x,y,z)\land(P(u,v)\to Q(u,v)))\bigr).
```

For each invariant partial order $P$ the witness $Q$ is an invariant full order and includes every pair ordered by $P$. This is precisely extension of the partial order. The converse follows by choosing a full extension for each prescribed $P$.
