# Chapter 15 · R.

**Label:** R.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex05-problems.tex#L206-L215)

**Status:** Solved

(i) Direct the finite-dimensional subspaces $D$ of $E$ by inclusion. The restriction of an arbitrary algebraic functional $F$ to $D$ is continuous, so Hahn–Banach gives $f_D\in E^*$ extending it. For each $x$, every stage containing $\operatorname{span}\{x\}$ gives $f_D(x)=F(x)$. The net is pointwise eventually constant and therefore weak-star Cauchy. Weak-star completeness would make $F$ continuous. In infinite dimension choose independent unit vectors $u_n$, prescribe $F(u_n)=n$ and extend on a Hamel basis to obtain a contradiction. In finite dimension the pointwise limit of any weak-star Cauchy net exists by scalar completeness, is linear by passage to limits, and is automatically continuous.

(ii) Direct the finite-dimensional subspaces $D\subset E^*$ by inclusion. For a basis $f_1,\ldots,f_m$ of $D$, the map $x\mapsto(f_1(x),\ldots,f_m(x))$ is onto $\mathbb C^m$. Otherwise a nonzero scalar functional annihilating its range would give a linear dependence. Choose $x_D$ whose image is $(\varphi(f_1),\ldots,\varphi(f_m))$, taking zero for the zero stage. Then $f(x_D)=\varphi(f)$ eventually for each $f\in E^*$. When $\varphi\in E^{**}$ this proves weak-star density of $j(E)$. In general the net is weakly Cauchy. If $E$ were weakly complete, every algebraic functional on $E^*$ would equal evaluation at a vector of $E$, hence be bounded. For infinite-dimensional $E$, its separating dual is infinite dimensional, and the Hamel-basis construction of (i) on $E^*$ contradicts this. In finite dimension coordinatewise Cauchy nets converge coordinatewise and hence weakly.

(iii) If $\|f_\lambda\|\leq C$ and the net is weak-star Cauchy, define $f(x)=\lim_\lambda f_\lambda(x)$. This is linear with $|f(x)|\leq C\|x\|$, giving the required weak-star limit. A Banach space is weakly boundedly complete if every norm-bounded weakly Cauchy net has a weak limit in the space. For $1<p<\infty$, identify $\ell_p=(\ell_q)^*$ with $q$ conjugate to $p$. Its weak-star tests are precisely the $\ell_q$ coefficient pairings, which are all its weak tests by Example 14C. The assertion just proved gives the result.

(iv) For a weak-star Cauchy sequence on a Banach space, every scalar evaluation sequence is bounded. Uniform boundedness supplies a common norm bound, so (iii) gives convergence. Weak sequential completeness means that every weakly Cauchy sequence has a weak limit in the space. In $c_0$ the vectors $s_n=\sum_{j=0}^ne_j$ are weakly Cauchy because their evaluations by elements of $\ell_1$ are convergent partial sums. Any weak limit would have all coordinates equal to one, which is impossible in $c_0$.
