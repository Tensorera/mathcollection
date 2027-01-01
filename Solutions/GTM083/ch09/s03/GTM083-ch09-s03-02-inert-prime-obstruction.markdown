# 9.2

**Label:** 9.2

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch09-s03-ex01-exercises.tex#L16)

## Solution

Write $P=\mathfrak p$, $v=v_P$, $v(\pi)=a$, $v(p)=(p-1)a$ and $\beta=\alpha^{1/p}$. The congruences are local at $P$.

**(a)** For $0\le b<a$ the intermediate terms in $(x+w^by)^p$ have valuation at least $(p-1)a+b\ge pb+1$ when $x,y$ are integral locally. Thus modulo $P^{pb+1}$ the expression is $x^p+w^{pb}y^p$. The residue field is perfect, so choose $y$ whose $p$th power represents $(\alpha-x^p)/w^{pb}$ modulo $P$. This improves the congruence. In particular the maximal $c<pa$ is not a multiple of $p$, giving $c=pd+r$, $0\le d<a$, $0<r<p$.

**(b)** Suppose $P$ is inert and extend $v$ to the unique prime upstairs, still normalized by $v(w)=1$. The residue of $\beta$ lies in the base residue field because its $p$th power does and Frobenius is bijective. Thus the best approximation exponent $g$ is positive. If $v(x-\beta)\ge a$, binomial expansion around $\beta$ gives $v(x^p-\alpha)\ge pa$, impossible. For $g<a$ the term $(x-\beta)^p$ has valuation $pg$ and the other terms have valuation at least $(p-1)a+g>pg$. Hence $pg\le c$, giving $g\le d$. Conversely choose $x_0$ attaining $c$. Since $v(x_0-\beta)<a$, the same valuation calculation gives $v(x_0^p-\alpha)=p v(x_0-\beta)$. In particular $v(x_0-\beta)\ge d$ and $g\ge d$. Thus $g=d$. In fact the equality already contradicts $p\nmid c$.

**(c)** To exhibit the requested norm contradiction take $x=x_0$ attaining $c$, so under the inert hypothesis it attains $g=d$ as well. For $v(z)=-d$ the element $z(x-\beta)$ has valuation zero upstairs at $P$, whereas

$$N_{K(\beta)/K}(z(x-\beta))=z^p(x^p-\alpha)$$

has valuation $c-pd=r>0$. For integral $\alpha$ one can choose $x$ integral by approximation, and $(z)P^d$ integral ensures integrality away from $P$. For general $\alpha$ one may first multiply $\alpha$ by a $p$th power clearing denominators away from $P$, or choose $z$ with enough additional zeros at those primes by weak approximation and ideal arithmetic.

**(d)** In an inert extension the norm valuation of an element is the residue degree times its valuation at the unique prime. A local unit therefore has unit norm, contradicting (c). A nontrivial Kummer extension here is cyclic of prime degree $p$, leaving only complete splitting or total ramification. Complete splitting would supply a local root and arbitrarily accurate approximations, contradicting the finite $c$. Hence $P$ ramifies.

## Source note

The global integrality assertion in (c) requires clearing denominators for general $\alpha\in K^\times$. Also the norm valuation $r$ is obtained by choosing an approximation attaining $c$, rather than relying only on the lower approximation bound $g=d$. The local contradiction in (b) suffices independently.
