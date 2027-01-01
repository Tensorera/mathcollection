# Chapter III, §2, embedded verification of integrality of the minimal polynomial

**Label:** Chapter III, §2, embedded verification of integrality of the minimal polynomial

[Source](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch03-s02-extension-of-norms.tex#L254) · [Extended norm](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch03-s02-extension-of-norms.tex#L163)

**Status:** Solved

Suppose $\alpha$ satisfies a monic $G\in\mathbb Z_p[X]$. Its minimal polynomial $P$ over $\mathbb Q_p$ divides $G$, so every root $\beta$ of $P$ satisfies $G(\beta)=0$. Work in a finite splitting field with its extended norm. If $|\beta|_p>1$, the leading power of $G(\beta)$ has strictly larger norm than every lower term, because their coefficients have norm at most one. The strong triangle inequality then prevents the sum from vanishing. Thus every root has norm at most one.

The coefficients of $P$ are signed elementary symmetric sums of its roots. Each product and each sum has norm at most one. Since the coefficients lie in $\mathbb Q_p$, they belong to $\mathbb Z_p$.

**Scope qualification.** For an arbitrary domain $R$ in the parenthetical generalization on line 252, this conclusion about minimal-polynomial coefficients requires $R$ to be integrally closed in its fraction field. For example $2i$ is integral over $\mathbb Z[2i]$, but the element $i$ is also integral over that ring and has minimal polynomial $X-i$ over its fraction field $\mathbb Q(i)$, whose constant coefficient is outside $\mathbb Z[2i]$. The argument above proves the asserted $\mathbb Z_p$ case.
