# 16.1.2. Example. Congruence subgroup modulo a carpet of ideals.

**Label:** 16.1.2. Example. Congruence subgroup modulo a carpet of ideals.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s16-ss01-definition.tex#L80)

**Status:** Solved

Let $R$ be the additive subgroup of $M_n(K)$ consisting of matrices $A$ with $A_{ij}\in\mathfrak a_{ij}$. For $A,B\in R$, each summand $A_{ik}B_{kj}$ lies in $\mathfrak a_{ik}\mathfrak a_{kj}\subseteq\mathfrak a_{ij}$. Thus $R$ is closed under multiplication and under scalar multiplication by $K$.

The required set is $(I+R)\cap\mathrm{SL}_n(K)$. It contains $I$, and $(I+A)(I+B)=I+(A+B+AB)$ proves multiplication closure. For $X=I+A$ in this set, Cayley–Hamilton over the commutative ring $K$ expresses $X^{-1}$ as a polynomial in $X$ with coefficients in $K$, because the constant term of its characteristic polynomial is $(-1)^n\det X=(-1)^n$, a unit. Every polynomial in $X=I+A$ belongs to $KI+R$. Consequently $X^{-1}-I=-X^{-1}A\in R$. The inverse still has determinant one, giving inverse closure.

For $K=\mathbf Z$ and all ideals equal to $(m)$, the defining conditions are precisely entrywise congruence to $I$ modulo $m$, recovering the ordinary principal congruence subgroup.
