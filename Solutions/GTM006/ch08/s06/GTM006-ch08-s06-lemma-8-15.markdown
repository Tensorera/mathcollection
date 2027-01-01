# Lemma 8.15, unnumbered exercise, line 70

[Source](../../../../ConvertedLatex%28EN%29/GTM006/chapters/ch08-s06-on-the-solubility-of-the-autotopism-group.tex#L42-L70)

**Status:** Solved

Here $D$ is finite. Its three semi-nuclei are finite skewfields, hence fields. For an autotopism in $\Delta_1$ all three companion automorphisms are trivial, so Lemma 8.13 makes the six indicated maps linear over their respective fields. Use the indices $l,m,r$ from that lemma to resolve the inconsistent $t,s$ in the determinant list.

Define a map on $\Delta_1$ by taking the ordered tuple

```math
(\det_{N_l} P,\det_{N_m}P,\det_{N_m}Q,\det_{N_r}Q,\det_{N_r}R,\det_{N_l}R).
```

The target is the product of the six corresponding multiplicative field groups. Composition of autotopisms is componentwise, so multiplicativity of determinants makes this a homomorphism. Its kernel is exactly $\Delta_2$, the elements for which all six determinants are one. Thus $\Delta_2$ is normal and the quotient is isomorphic to a subgroup of an abelian group. It is therefore abelian, in particular soluble.
