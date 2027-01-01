# Theorem 29.20. — Eliminating definite descriptions

**Label:** Theorem 29.20.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch29-s01-the-description-operator.tex#L56)

**Status:** Solved

Construct simultaneously a description-free graph formula $G_t(z)$ for each term and a translation $\varphi^*$ for each formula. All auxiliary variables are fresh, with bound variables renamed before substitution. For a variable $u$ put $G_u(z)=(z=u)$. For $t=F(t_1,\ldots,t_r)$ use $\exists\bar w(\bigwedge_iG_{t_i}(w_i)\land z=F(\bar w))$, including constants when $r=0$.

For $t=\tau u\,\theta$, let $D(w)$ be $\theta^*$ with $w$ substituted for free $u$. Write $U(w)=D(w)\land\forall y(D(y)\to y=w)$. Set $G_t(z)=U(z)\vee(z=O\land\neg\exists w\,U(w))$. If the defining set is a singleton this picks its sole member. If it is empty or has several members the second disjunct picks exactly the default $O$.

Translate a relation atom by $\exists\bar w(\bigwedge_iG_{t_i}(w_i)\land R(\bar w))$ and an equation $s=t$ by $\exists w(G_s(w)\land G_t(w))$. Commute the translation with each Boolean connective and quantifier. Simultaneous structural induction shows that $G_t(z)$ holds exactly at the term value and that the translated formulas agree with the originals under every assignment. The graph has no extra free variables except $z$, and the formula translation introduces none. These equivalences hold in every structure, hence also relative to $\Gamma$.
