# Chapter V, Section 7 — Clearing poles and counting independent functions

**Label:** (7.8)–(7.10)

[Source](../../../../ConvertedLatex%28EN%29/GTM044/chapters/ch05-s07-the-riemann-roch-theorem.tex#L149) · [Inequality (31)](../../../../ConvertedLatex%28EN%29/GTM044/chapters/ch05-s07-the-riemann-roch-theorem.tex#L167)

**Status:** Solved

Put $A=\operatorname{div}_0(f)$, $a=\deg A$ and $w=1/f$. For the $a$ functions $z_i$ independent over $\mathbb C(f)$, take a monic algebraic equation for each over $\mathbb C(w)$ and clear the denominators of its coefficients by a common nonzero polynomial $b_i(w)$. If the equation has coefficients $c_j$ in descending order, $y_i=b_i z_i$ satisfies a monic equation with coefficients $b_i^jc_j\in\mathbb C[w]$. The new elements remain independent over $\mathbb C(f)$.

At a point outside $|A|$, $w$ is regular. A pole of $y_i$ would give the leading power of its monic equation strictly smaller order than all the other terms, impossible. Conversely any function with poles only in $|A|$ belongs to $L((1+N)A)$ for sufficiently large $N$, by comparing its finitely many pole orders with the positive coefficients of $A$. Choose one $N$ working for all $i$.

The $na$ products $w^jy_i$ for $0\leq j<n$ lie in $L((n+N)A)$. A complex linear relation groups into a relation $\sum_i p_i(w)y_i=0$. Independence forces every $p_i(w)=0$, and transcendence of $w$ forces all coefficients to vanish. Thus $\ell((n+N)A)\geq na$. Reindexing yields $\ell(mA)\geq ma-Na$ for $m>N$, and for $m\leq N$ the right side is nonpositive. This proves (7.7).
