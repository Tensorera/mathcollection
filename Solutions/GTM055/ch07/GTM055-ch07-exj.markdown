# Chapter 7 · J.

**Label:** J.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex07-problems.tex#L62) · [Almost-everywhere convention](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L472)

**Status:** Solved

For an everywhere measurable integrable representative $h$ of $f$, set $E_n=\{x:|h(x)|\ge1/n\}$. Then $\chi_{E_n}\le n|h|$, so

```math
\mu(E_n)\le n\int_X|h|\,d\mu<\infty.
```

The support $\{h\ne0\}=\bigcup_n E_n$ is therefore sigma-finite. If the given $f$ is itself everywhere measurable, use $h=f$. More generally the book allows functions defined or measurable only almost everywhere. The support of such an $f$ is contained in $\bigcup_nE_n$ together with a measurable null set on which it may differ from $h$. Thus it is contained in a measurable sigma-finite set and is sigma-finite in the completed measure space. If its support is measurable already, intersect this countable cover with that support to obtain the precise assertion in the original space. Without completeness, an arbitrary modification on a nonmeasurable subset of a null set can have nonmeasurable support, so literal measurability of the support requires this qualification.

A measurable subset of a sigma-finite set inherits a countable cover by finite-measure intersections, and a countable union of sigma-finite sets has a countable cover obtained by combining those covers. This proves the sigma-ideal assertion. Null sets form a sigma-ideal by countable subadditivity, and finite-measure sets form an ideal by monotonicity and finite subadditivity.
