# 13.7

**Label:** 13.7

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch13-s09-ex01-exercises.tex#L51)

## Solution

Fix $n\ge1$. By Dirichlet's theorem there are infinitely many primes $\ell\equiv1\pmod{p^n}$. Omit $p$ and all primes ramified in the given number field $K$. Since $(\mathbb Z/\ell)^\times$ is cyclic, $\mathbb Q(\zeta_\ell)$ has a unique cyclic subfield $E_\ell$ of degree $p^n$. It is totally ramified at $\ell$ and unramified at all other finite primes.

Every nontrivial subfield of $E_\ell$ ramifies at $\ell$, whereas $K$ is unramified there. Thus $E_\ell\cap K=\mathbb Q$, and $KE_\ell/K$ is cyclic of degree $p^n$. At any prime of $K$ above $\ell$ the local base change is unramified on the $K$ side, so the total ramification degree $p^n$ persists on the $E_\ell$ side. These extensions are distinct as $\ell$ varies, since no other prime away from $\ell$ can ramify in $KE_\ell/K$.

Every $\mathbb Z_p$-extension is unramified away from $p$ at finite primes. Indeed at a prime of residue characteristic $\ell\ne p$ the wild inertia dies in a pro-$p$ quotient, and in an abelian quotient the tame inertia image is killed by the residue cardinality minus one. Torsion-freeness of $\mathbb Z_p$ makes that image trivial. Consequently none of the constructed extensions is contained in any $\mathbb Z_p$-extension of $K$. Taking $K=\mathbb Q$ proves the first assertion as well.
