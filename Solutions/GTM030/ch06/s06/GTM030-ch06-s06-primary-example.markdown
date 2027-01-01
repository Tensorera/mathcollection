# Chapter VI §6 — Verification that $(x^2,y^3)$ is primary

**Label:** Unnumbered verification, line 67

[Source, lines 61–67](../../../../ConvertedLatex%28EN%29/GTM030/chapters/ch06-s01-ex03-exercises.tex#L61-L67)

**Status:** Solved

Put $Q=(x^2,y^3)$ in $F[x,y]$ and $\mathfrak m=(x,y)$. Every monomial of total degree at least four has either $x$-exponent at least two or $y$-exponent at least three. Hence $\mathfrak m^4\subseteq Q\subseteq\mathfrak m$. Since $\mathfrak m$ is maximal with quotient $F$, this also gives $\sqrt Q=\mathfrak m$.

In the quotient by $Q$, any polynomial with nonzero constant term has the form $c+u$ with $c\in F^\times$ and $u^4=0$. It is invertible, with inverse $c^{-1}(1-v+v^2-v^3)$ where $v=c^{-1}u$. Thus any zero-divisor in the quotient must have zero constant term and consequently belongs to $\mathfrak m/Q$. All such elements are nilpotent. By the definition of primary ideals this proves that $Q$ is primary.
