# 5.1.1. Examples. (II). Long division of p-adic numbers

**Label:** 5.1.1. Examples. (II). Long division of p-adic numbers

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch02-s05-ss01-definitions.tex#L152)

**Status:** Solved

Let $x,y$ be the displayed Laurent expansions with $y\ne0$. If $x=0$, return zero. Otherwise write $x=p^r u$ and $y=p^s v$ by removing their lowest nonzero powers, so $u,v$ are integral expansions and $v_0\ne0$. It suffices to find $q$ with $vq=u$ and shift its digits by $r-s$.

Start with $q^{(0)}=0$. Suppose $u-vq^{(n)}$ is divisible by $p^n$ and $q^{(n)}$ has digits only in positions $0,\ldots,n-1$. Choose $c_n\in\{0,\ldots,p-1\}$ by

```math
c_n\equiv v_0^{-1}\left(\frac{u-vq^{(n)}}{p^n}\right)\pmod p.
```

Division inside the parentheses just removes $n$ zero digits. The inverse of $v_0$ exists because $p$ is prime. Set $q^{(n+1)}=q^{(n)}+c_np^n$. The new error is divisible by $p^{n+1}$ by construction. Thus each step determines exactly one more digit.

The compatible truncations define $q$ satisfying $vq=u$ modulo every $p^n$, hence exactly, since an expansion divisible by every $p^n$ is zero. The unique digit choice proves uniqueness. The quotient is $p^{r-s}q$, with only finitely many negative positions. Taking $x=1$ supplies inverses for all nonzero Laurent expansions, establishing the field property together with the inherited ring laws.
