# Chapter 12 · O.

**Label:** O.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex02-problems.tex#L192-L196)

**Status:** Solved

(i) On a nonzero Banach space a bounded operator with $N^p=0$ has $\sigma(N)^p=\{0\}$ by polynomial spectral mapping, hence $\sigma(N)=\{0\}$. Conversely in dimension $d>0$ the characteristic polynomial of a quasinilpotent operator has only the root zero, so it is $t^d$. Cayley–Hamilton gives $Q^d=0$.

The boundedness convention matters here. If arbitrary algebraic linear maps are allowed, choose a discontinuous linear functional $f$ on an infinite-dimensional Banach space and a nonzero $u\in\ker f$. Then $Nx=f(x)u$ is unbounded and $N^2=0$, so it falls outside the given definition of quasinilpotence. Such an $f$ can be obtained by prescribing unbounded values on linearly independent unit vectors and extending along a Hamel basis.

(ii) The coefficient taking coordinate $j$ to coordinate $j+k$ in $Q^k$ is $j!/(j+k)!$. Its maximum is $1/k!$, attained at $j=0$. The coordinate norm estimate and testing $e_0$ therefore give $\|Q^k\|=1/k!$ for every allowed $p$, including infinity. The $k$th roots tend to zero, since at least half the factors in $k!$ are at least $k/2$. Problem M gives spectral inclusion in $\{0\}$, and zero belongs to the spectrum because the range misses $e_0$. Every power sends $e_0$ to a nonzero vector, so $Q$ is not nilpotent.
