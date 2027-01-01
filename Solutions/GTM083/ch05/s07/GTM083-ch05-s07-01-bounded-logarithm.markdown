# 5.1

**Label:** 5.1

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch05-s07-ex01-exercises.tex#L5)

## Solution

Normalize $v_p(p)=1$. Let $e,f$ be the ramification index and residue degree, so $ef=n$. For $x\ne0$, write $k=ev_p(x)\in\mathbb Z$ and $u=x^ep^{-k}$. Then $u$ is a unit and $u^{p^f-1}=1+y$ with $v_p(y)\ge1/e\ge1/n$. Since $\log_p p=0$,

$$e(p^f-1)\log_p x=\sum_{j\ge1}(-1)^{j-1}y^j/j.$$

The absolute value of the right side is at most $\sup_{j\ge1}j p^{-j/n}\le\sup_{j\ge1}j2^{-j/n}$, a finite number. Moreover $|1/e|_p\le e\le n$ and $p^f-1$ is a unit. Thus $C=n\sup_{j\ge1}j2^{-j/n}$ works simultaneously for all such fields.

## Source note

The logarithm is defined on $K^\times$. The quantifier in the question must exclude zero.
