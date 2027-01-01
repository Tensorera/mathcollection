# Chapter III, §3, embedded verification of the valuation group and uniformizer decomposition

**Label:** Chapter III, §3, embedded verification of the valuation group and uniformizer decomposition

[Source](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch03-s03-the-algebraic-closure-of-q-p.tex#L12)

**Status:** Solved

Write $v=\operatorname{ord}_p$ and $n=[K:\mathbb Q_p]$. The norm formula gives $nv(x)=v(N_{K/\mathbb Q_p}(x))\in\mathbb Z$ for $x\ne0$. Multiplicativity makes $H=v(K^\times)$ an additive subgroup of $\frac1n\mathbb Z$, and $v(p)=1$ gives $\mathbb Z\subseteq H$. Consequently $nH=d\mathbb Z$ for a positive divisor $d$ of $n$. Setting $e=n/d$ gives $H=\frac1e\mathbb Z$ and $e\mid n$.

Choose $\pi$ with $v(\pi)=1/e$. For $x\in K^\times$ put $m=ev(x)$ and $u=x\pi^{-m}$. Then $m\in\mathbb Z$ and $v(u)=0$, so $x=\pi^mu$ with $|u|_p=1$. Taking valuations forces $m$ in every such representation, and division then forces $u$.

**Source correction.** Line 12 says every $x\in K$. The displayed representation requires $x\ne0$, since a product of two nonzero factors cannot be zero.
