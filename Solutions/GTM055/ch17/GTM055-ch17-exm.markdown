# Chapter 17 · M.

**Label:** M.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L161-L165)

**Status:** Solved

Every continuous linear functional is Borel measurable, so composition proves that a measurable mapping is weakly measurable. For the converse the zero space is immediate. Otherwise choose a dense sequence $(v_n)$ of nonzero vectors in $E$ and norm-one functionals $f_n$ with $f_n(v_n)=\|v_n\|$ by Hahn–Banach. For every $v$,

$$\|v\|\ge\sup_n|f_n(v)|,\qquad |f_n(v)|\ge\|v_n\|-\|v-v_n\|\ge\|v\|-2\|v-v_n\|.$$

Density gives equality in the first bound. If $\Phi$ is weakly measurable, then for each $u\in E$ the function $\|\Phi(x)-u\|=\sup_n|f_n(\Phi(x))-f_n(u)|$ is measurable as a countable supremum. Hence inverse images of open balls are measurable. Balls with centers in a countable dense set and positive rational radii form a countable base. Every open set is therefore a countable union of such balls, and its inverse image is measurable. This proves Borel measurability of $\Phi$.
