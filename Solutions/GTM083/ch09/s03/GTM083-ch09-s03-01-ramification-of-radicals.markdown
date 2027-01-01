# 9.1

**Label:** 9.1

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch09-s03-ex01-exercises.tex#L5)

## Solution

Assume $n\ne0$, replacing negative $n$ by $|n|$ and $a$ by $a^{-1}$ if necessary. Let $L=K(\beta)$ with $\beta^n=a$.

**(a)** For every finite prime $P$ of $K$ choose $Q$ above it. With normalized discrete valuations, $n v_Q(\beta)=e(Q/P)v_P(a)$. In an unramified extension $e(Q/P)=1$, so every $v_P(a)$ is a multiple of $n$. The fractional ideal $I=\prod_P P^{v_P(a)/n}$ has $I^n=(a)$.

**(b)** At $P\nmid n$ write $a=\varpi^{nk}u$ with $u$ a local unit. The extension is obtained locally by adjoining a root of $X^n-u$. The reduction of this polynomial is separable because $n$ is invertible and every root is nonzero. All its roots in the algebraic closure of the residue field occur in a finite residue extension. Pass to the corresponding unramified local extension and apply Hensel's lemma to lift each root. Thus the splitting field, and every subextension in question, is unramified at $P$.

## Source note

The radical requires $n\ne0$. The ideal in (a) is fractional for general $a\in K^\times$. The assertion in (b) concerns finite primes, since an even radical can also ramify at real places.
