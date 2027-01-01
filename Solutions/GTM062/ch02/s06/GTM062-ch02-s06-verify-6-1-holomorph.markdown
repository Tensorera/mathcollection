# 6.1. The holomorph (1)–(4)

**Label:** 6.1. The holomorph (1)–(4)

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch02-s06-ss01-the-holomorph.tex#L4) · [Verification prompt](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch02-s06-ss01-the-holomorph.tex#L10)

**Status:** Solved

Write pairs as $(\phi,g)$ with product $(\phi,g)(\psi,h)=(\phi\psi,g^\psi h)$, using the right-action convention. The two bracketings of a triple with third factor $(\theta,k)$ both give $(\phi\psi\theta,g^{\psi\theta}h^\theta k)$, since each operator is an automorphism. The identity is $(1,e)$ and a two-sided inverse is $(\phi^{-1},(g^{-1})^{\phi^{-1}})$ by substitution into the product formula.

The assignments $\phi\mapsto(\phi,e)$ and $g\mapsto(1,g)$ preserve products and are injective by equality of pairs. Their images intersect only in the identity and every pair is $(\phi,e)(1,g)$. Moreover

```math
(\phi,e)^{-1}(1,g)(\phi,e)=(1,g^\phi).
```

Thus the embedded $G$ is normalized by the embedded automorphism group and by itself, hence is normal in the whole group. Equivalently it is the kernel of projection onto the first coordinate. Taking $\Phi=\operatorname{Aut}G$ realizes every automorphism of $G$ as the restriction of an inner automorphism of this larger group, answering the opening question affirmatively.
