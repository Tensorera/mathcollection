# Chapter 18 · H.

**Label:** H.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex08-problems.tex#L48)

**Status:** Solved

Take $X=B_{E^*}$ with its weak-star topology. Alaoglu makes it compact and evaluations separate points, so it is Hausdorff. For $x\in E$ define $Jx(f)=f(x)$ on $X$. This is continuous by the topology's definition. The map $J$ is linear, and Hahn–Banach gives $\|Jx\|_\infty=\sup_{\|f\|\le1}|f(x)|=\|x\|$. Thus it is an isometry onto a closed subspace, since $E$ is complete.

If $E$ is separable choose a dense sequence $(x_n)$ in its unit ball. The map $f\mapsto(f(x_n))_n$ is a continuous injection from $X$ into the countable product of closed unit disks. Injectivity follows because bounded linear functionals agreeing on the dense sequence agree on the unit ball and then everywhere. A continuous injection from a compact space into a Hausdorff space is an embedding. The countable product is metrizable, so $X$ is metrizable. Conversely, if $E$ embeds isometrically in some $C(X)$ for compact metrizable $X$, then $C(X)$ is separable by Problem F. Every subspace of a separable metric space is separable, establishing necessity.
