# Chapter 10 · L.

**Label:** L.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex10-problems.tex#L76-L80)

**Status:** Solved

Every Borel $E$ is inner regular. Its mass is the supremum of the finite sums of its component masses. Within any finite selection approximate the component traces from inside by compact sets using Lebesgue–Borel regularity. Their finite union is compact in $E$ and has mass arbitrarily close to that subsum. This also handles infinite mass.

An infinite-mass set is automatically outer regular. A finite-mass set meeting only countably many components is outer regular by choosing open approximations to its traces with summable errors below a given tolerance and taking their union. If $E$ meets uncountably many components, every open superset has a nonempty relatively open portion in each of those components. Every such portion has positive Lebesgue measure. An uncountable family of positive numbers has infinite indexed sum, since a finite sum bound would allow only finitely many terms at least $1/n$ for each $n$. Thus all open supersets have infinite mass. Exactly the finite-mass Borel sets meeting uncountably many components fail regularity.

Choose one endpoint $p_\gamma$ in each component and let $D=\bigcup_\gamma\{p_\gamma\}$. It is closed by the componentwise topology, has zero mass and meets every component. Set $F=X$ and $U=X\setminus D$. These are respectively closed and open, both have infinite mass and hence are regular by the preceding argument. Yet $F\setminus U=D$ is not regular, proving the claimed failure of closure under nested differences.
