# 13.11

**Label:** 13.11

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch13-s09-ex01-exercises.tex#L95)

## Solution

Write $G_n=\operatorname{Gal}(L/K_n)$ and $X=\operatorname{Gal}(L/K_\infty)$. The quotient map $G\to\Gamma=G/X$ sends $G_n$ onto $\Gamma^{p^n}$.

**(a)** Restriction maps the inertia group $I$ onto the inertia group of $K_\infty/K_0$, which is $\Gamma$ by total ramification. Its kernel is inertia in $L/K_\infty$, trivial by hypothesis. Hence $I\simeq\Gamma$. Inertia for $L/K_n$ is $I\cap G_n$, the inverse image within $I$ of $\Gamma^{p^n}$. The isomorphism identifies this subgroup with $I^{p^n}$.

**(b)** The subgroup fixing a finite field $F$ over $K_0$ is open in $G$. Its intersection with $I\simeq\mathbb Z_p$ contains $I^{p^n}$ for all sufficiently large $n$. Thus the inertia group over $K_n$ fixes $FK_n$ pointwise. The prime below the chosen prime of $L$ is unramified in $FK_n/K_n$. If all primes above the base prime are in question, replace $F$ by its finite normal closure in $L$ and use conjugacy of inertia groups.

**(c)** Let $E/K_\infty$ be finite and suppose $X$ abelian. Choose finitely many generators of $E$ over $K_\infty$ and take their finite normal closure $D$ over $K_0$ inside $L$. Then $E\subseteq DK_\infty$. For sufficiently large $n$, $D\cap K_\infty=D\cap K_n$, since the intersection is finite. Restriction identifies $\operatorname{Gal}(DK_n/K_n)$ with $\operatorname{Gal}(DK_\infty/K_\infty)$, both equal to $\operatorname{Gal}(D/(D\cap K_\infty))$. This group is abelian since it is a quotient of $X$. The subgroup fixing $E$ thus corresponds to an intermediate abelian extension $F/K_n$ with $FK_\infty=E$.

Only finitely many primes of $K_0$ ramify in $D$. For each such prime that is unramified in the tower, inertia already acts trivially in $L$ because $L/K_\infty$ is unramified. For each that ramifies in the tower, its inertia image is a nonzero closed subgroup of $\Gamma$ and hence open. After passing to a finite layer, the prime is totally ramified in the remaining tower. Apply (b) there. Only finitely many primes occur at that layer, so a single further layer suffices for all of them. Any archimedean ramification is likewise absent after a sufficiently high layer, since the inertia groups inject into the torsion-free group $\Gamma$. Consequently $DK_n/K_n$ and its subextension $F/K_n$ may be taken unramified.

**(d)** Let $M$ be the maximal unramified abelian pro-$p$ extension of $K_\infty$. It is Galois over $K_0$ by uniqueness and maximality. Each $L_nK_\infty$ is unramified abelian pro-$p$ over $K_\infty$ by base change, so $\bigcup_n L_n\subseteq M$. Conversely every finite subextension of $M/K_\infty$ descends by (c) to an unramified abelian extension at a finite layer. The preserved Galois-group identification ensures that extension has $p$-power degree. It is therefore contained in the corresponding Hilbert $p$-class field $L_n$. Taking the union gives equality.

## Source note

The quotient defining $\Gamma$ in the question is $G/X$, where $X=\operatorname{Gal}(L/K_\infty)$. The printed $G/K$ is a notation error.
