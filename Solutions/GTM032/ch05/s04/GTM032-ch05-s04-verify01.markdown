# Chapter V, §4 — Convergent sequences are Cauchy

**Label:** Chapter V, §4, verification that convergent sequences are Cauchy

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch05-ex02-exercises.tex#L148)

**Status:** Solved

If $a_n\to a$, choose $N$ so that $\varphi(a_n-a)<\epsilon/2$ for $n\ge N$. Then $\varphi(a_n-a_m)\le\varphi(a_n-a)+\varphi(a_m-a)<\epsilon$ for $m,n\ge N$. For failure of the converse, take the decimal truncations of $\sqrt2$ in the rational field with ordinary absolute value. They are Cauchy since the tail after $n$ digits is at most $10^{-n}$, but a rational limit would also be their real limit $\sqrt2$, which is irrational.
