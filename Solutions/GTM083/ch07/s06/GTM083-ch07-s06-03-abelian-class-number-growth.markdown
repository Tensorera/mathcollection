# 7.3

**Label:** 7.3

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch07-s06-ex01-exercises.tex#L19)

## Solution

**(a)** Let $X$ be the character group of the imaginary abelian field $F$, all of whose characters are of the first kind. Write $Y_n$ for the characters of $\mathbb B_n$. Then $F_n=F\mathbb B_n$ has character group $X\times Y_n$, since the two groups intersect trivially. All members of $Y_n$ are even. Put $D=\{\eta\omega:\eta\in X,\ \eta(-1)=-1\}$. Use a common generator of the cyclotomic direction for the series below.

The relative class number formula, divided by its value at level zero, gives

$$\frac{h^-(F_n)}{h^-(F)}=\frac{w_nQ_n}{w_0Q_0}\prod_{\eta\in X\text{ odd}}\prod_{1\ne\psi\in Y_n}(-B_{1,\eta\psi}/2),$$

where $w_n$ counts roots of unity and $Q_n$ is the CM unit index. Each new character is ramified at $p$, so its Euler factor at zero is one. Theorem 7.10 converts its factor to $f(\zeta_\psi-1,\eta\omega)/2$. The values $\zeta_\psi$ run through the $p^n$th roots of unity. The exceptional series with $\eta\omega=1$ occurs exactly when $F$ contains $\mathbb Q(\zeta_q)$, where $q=p$ for odd $p$ and $q=4$ at two. In this case the $p$-part of $w_n/w_0$ is $p^n$. The product of the exceptional factors has valuation $-n$ by Lemma 7.12 and $\prod_{\zeta^{p^n}=1,\zeta\ne1}(1-\zeta^{-1})=p^n$. Otherwise the $p$-part of $w_n$ stays fixed. Consequently

$$\frac{h^-(F_n)}{h^-(F)}=u_n\frac{Q_n}{Q_0}\prod_{\theta\in D,\theta\ne1}\prod_{\zeta^{p^n}=1,\zeta\ne1}\frac{f(\zeta-1,\theta)}2,$$

with $u_n$ a $p$-adic unit. Keeping the unit-index quotient handles arbitrary CM base fields. It is a unit for odd $p$ and eventually constant for $p=2$. To see the latter, recall that $Q=2$ exactly when some unit $u$ has $u/\bar u$ a nonsquare in the roots of unity. If $i\notin F$, the two-primary roots stay $\{\pm1\}$, so such a witness persists upwards. If $i\in F$, the two-primary roots double at every step, and the relative norm sends a primitive root upstairs to a primitive root downstairs. Thus a witness persists downwards by taking norms. Either monotonicity gives stabilization.

For each nonzero integral series $A=f(T,\theta)/2$, Weierstrass preparation writes $A=\pi^aUP$, with $U$ a unit and $P$ distinguished of degree $b$. For primitive $p^j$th roots $\zeta$ and sufficiently large $j$, $v_p(\zeta-1)=1/\phi(p^j)$ is smaller than the valuations of all nonzero roots of $P$. Hence $v_p(A(\zeta-1))=av_p(\pi)+b/\phi(p^j)$. Summing over the primitive roots and then over $j\le n$ gives $av_p(\pi)p^n+bn+O(1)$ with an eventually constant remainder. No evaluated factor vanishes by the class number formula. The product over $\theta$ is Galois invariant, so one can apply preparation to that product over $\mathbb Z_p$ and obtain integral nonnegative $\mu,\lambda$. This proves the eventual formula $v_p(h^-(F_n))=\mu p^n+\lambda n+\nu$.

**(b)** Project the finite character group $X_K$ onto its first-kind components and let $F$ be the field of the resulting group $X_F$. Write $K\cap\mathbb B_\infty=\mathbb B_e$. Then $K_n=K\mathbb B_{n+e}$ by degrees. For sufficiently large $n$, every second-kind component of a character of $K$ belongs to $Y_{n+e}$. Thus $X_KY_{n+e}=X_FY_{n+e}$, proving $K_n=F_{n+e}$.

**(c)** The field $F$ is imaginary because the second-kind characters are even. Fix $n_0$ beyond the stabilization point in (b) and for the unit index. Dividing the product in (a) at levels $n+e$ and $n_0+e$ gives, up to a $p$-adic unit,

$$\frac{h^-(K_n)}{h^-(K_{n_0})}=\prod_{\theta\in D,\theta\ne1}\prod_{\substack{\zeta^{p^{n+e}}=1\\\zeta^{p^{n_0+e}}\ne1}}f(\zeta-1,\theta)/2,$$

where each pair of indices contributes one factor $f/2$. Substitution of $n+e$ into the growth formula for $F$ gives $v_p(h^-(K_n))=p^e\mu_Fp^n+\lambda_F n+(\nu_F+e\lambda_F)$, as required.
