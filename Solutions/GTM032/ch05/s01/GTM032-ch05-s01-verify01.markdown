# Chapter V, §1, Example 3 — Polynomial and infinity valuations

**Label:** Chapter V, §1, Example 3, verification of the polynomial and infinity valuations

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch05-valuation-theory.tex#L30)

**Status:** Solved

For nonzero $a=f/g\in\Phi(x)$ put $v_\pi(a)=\operatorname{ord}_\pi f-\operatorname{ord}_\pi g$. Unique factorization and cross multiplication make this independent of the fraction, and exponents add under multiplication. For nonzero $a,b$ with $v_\pi(a)\le v_\pi(b)$ write $a=\pi^ku$, $b=\pi^kv$, where $u,v$ have denominators prime to $\pi$ and polynomial numerators. A common denominator shows $v_\pi(u+v)\ge0$ when the sum is nonzero. Thus $v_\pi(a+b)\ge\min(v_\pi(a),v_\pi(b))$, with $v_\pi(0)=\infty$ handling cancellation.

For $0<c<1$ it follows that $\varphi_\pi(a)=c^{v_\pi(a)}$, extended by zero at $0$, is multiplicative, positive on nonzero elements, and satisfies the stronger triangle inequality $\varphi_\pi(a+b)\le\max(\varphi_\pi(a),\varphi_\pi(b))$. Nonzero constant rational functions have value one.

Likewise $v_\infty(f/g)=\deg g-\deg f$ is well-defined by cross multiplication and additive on products. The degree bound $\deg(fk+hg)\le\max(\deg f+\deg k,\deg h+\deg g)$ proves the same minimum inequality for $f/g+h/k$. Hence $c^{v_\infty}$ is also a valuation trivial on $\Phi$. Substituting $z=1/x$ expresses $f/g$ as $z^{\deg g-\deg f}$ times a quotient nonzero and finite at $z=0$, explaining the stated orders at infinity.
