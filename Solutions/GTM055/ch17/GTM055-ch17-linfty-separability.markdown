# Chapter 17 · Separability of L-infinity

**Label:** It is unrealistic to expect $\mathcal{L}_{\alpha}(X)$ to be separable

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L627)

**Status:** Solved

Interpret the endpoint subscript as $\infty$ and the finite atomic condition modulo null sets. If $X$ is covered modulo null sets by finitely many disjoint atoms, every measurable essentially bounded scalar function is constant almost everywhere on each atom. Indeed, partition a bounded disk containing its essential range into finitely many Borel cells of successively smaller diameters, refining at each stage. Exactly one cell has conull inverse image on each atom at each stage. Outside the countable union of exceptions all function values there have mutual distance zero. Thus $L_\infty$ is a finite-dimensional maximum-norm space, including the zero space if $X$ is null.

Conversely suppose the measure algebra is not a finite union of atoms. Starting with a measurable piece not representable modulo null sets by finitely many atoms, split it into two positive-measure pieces. Such a split exists because the piece is not an atom. At least one child still lacks a finite atomic representation. Retain that child and record the other as $A_1$. Repeat to obtain pairwise disjoint positive-measure $A_n$. For each $D\subset\mathbb N$ form $u_D=\chi_{\cup_{n\in D}A_n}$. Distinct subsets give functions at essential-supremum distance one. A separable metric space cannot contain an uncountable one-separated family, since disjoint open balls of radius $1/3$ would each require a distinct member of a countable dense set. Hence separability forces the finite atomic condition.
