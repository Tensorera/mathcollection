# Lemma 16.42. — Uniqueness of multiplication values

**Label:** Lemma 16.42.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch16-s16-some-undecidable-theories.tex#L544)

**Status:** Solved

Let $f,g$ witness $\pi(x,y,z)$ and $\pi(x,y,w)$. Both are functions of domain $Uy$ containing $(0,0)$. By $Jf$ their intersection $h=f\cap_f g$ exists with its ordinary meaning. By $Df$ its domain $t$ exists. Then $t\subseteq Uy$ and $0\in t$.

Since $\Omega y$, Lemma 16.20 gives $\Omega Uy$, and the ordinary difference $A=Uy\mathbin{\sim}t$ exists. Suppose it is nonempty. Choose its least member $u$ by $WUy$. We have $u\ne0$, and $\Omega u$ by 16.22. Hence $u=Ur$ for some $r$ by 16.23, with $\Omega r$ by 16.20. Because $r\in u$ and $u\in y$ or $u=y$, transitivity of $y$ gives $r\in y$.

The predecessor $r$ cannot belong to $A$. Otherwise leastness of $u$ would give $u=r$ or $u\in r$, contrary to $r\in u$ and the regularity clauses of $\Omega u$. Therefore $r\in t$. Choose $(r,q)\in h$. The recursion in both multiplication graphs now gives $(Ur,q+x)$ in both graphs. Addition is already a total function by 16.36, so these outputs coincide even if $q$ is outside $\Omega$. Thus $u\in t$, a contradiction.

Consequently $t=Uy$. The common subgraph agrees with both functions at every input, forcing $f=g$ and in particular $z=w$. This argument needs no assumption that the multiplication output satisfies $\Omega$.
