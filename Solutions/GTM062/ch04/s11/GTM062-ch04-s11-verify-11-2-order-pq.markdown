# 11.2. Groups of order pq and (1)

**Label:** 11.2. Groups of order pq and (1)

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch04-s11-ss02-an-application-to-groups-of-order-pq.tex#L6) · [Verification prompt](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch04-s11-ss02-an-application-to-groups-of-order-pq.tex#L22)

**Status:** Solved

For primes $p<q$, Sylow's theorem gives $n_q\mid p$ and $n_q\equiv1\pmod q$, so the order-$q$ subgroup $\langle b\rangle$ is normal. Choose a Sylow $p$-subgroup $\langle a\rangle$. Their intersection is trivial and their product has size $pq$, so every element is uniquely $a^m b^n$ with exponents modulo $p,q$ respectively.

Write $a^{-1}ba=b^r$. Iterating this automorphism gives $a^{-m}b^na^m=b^{nr^m}$, and $a^p=1$ implies $r^p\equiv1\pmod q$. If $r=1$ modulo $q$, the two generators commute and the group is cyclic of order $pq$. Otherwise $r$ has order $p$ in $\mathbf F_q^*$, requiring $p\mid q-1$.

**Source defect.** Lines 10 and 13 replace $r^m$ by $rm$, and line 19 similarly uses $rs$ in place of $r^s$. In particular the printed product fails the right identity test at $s=t=0$. The corrected product is

```math
(m,n)(s,t)=(m+s,nr^s+t)
```

with coordinates reduced modulo $p,q$. This is well defined since $r^p=1$. For third factor $(u,v)$ either bracketing gives $(m+s+u,nr^{s+u}+tr^u+v)$. The identity is $(0,0)$ and the inverse of $(m,n)$ is $(-m,-nr^{-m})$. Thus it defines a group of order $pq$, nonabelian when $r\ne1$.

The cyclic group $\mathbf F_q^*$ has a unique subgroup of order $p$ if $p\mid q-1$. All its nonidentity members have the form $r^i$ with $1\le i<p$. Replacing $a$ by $a^i$ realizes the corresponding parameter and preserves generation, giving isomorphic groups. Thus there is one cyclic type and exactly one additional nonabelian type when $q\equiv1\pmod p$.
