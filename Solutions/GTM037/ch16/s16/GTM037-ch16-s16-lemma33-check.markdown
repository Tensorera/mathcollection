# Lemma 16.33. — Uniqueness of addition values

**Label:** Lemma 16.33.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch16-s16-some-undecidable-theories.tex#L452) · [Final graph equality](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch16-s16-some-undecidable-theories.tex#L470)

**Status:** Solved

Suppose $f,g$ witness $\sigma(x,y,z)$ and $\sigma(x,y,w)$. They are functions on $Uy$. Since $Jf$, their intersection $h=f\cap_f g$ exists. Since $Df$ and $h\subseteq f$, its domain $t$ exists. We have $t\subseteq Uy$ and $0\in t$ because both graphs contain $(0,x)$.

By 16.20, $\Omega Uy$, so the difference $A=Uy\mathbin{\sim}t$ exists with its ordinary meaning. If nonempty, choose its least member $u$ by $WUy$. Then $u\ne0$ and $\Omega u$ by 16.22. Lemmas 16.23 and 16.20 give $u=Ur$ with $\Omega r$. Since $r\in u$ and $u\in y$ or $u=y$, transitivity gives $r\in y$. If $r\in A$, leastness forces $u=r$ or $u\in r$, contradicting the exclusion of self-membership and two-cycles. Hence $r\in t$.

Choose $(r,q)\in h$. Both recursions give $(Ur,Uq)$ in their respective graphs, hence in $h$. This puts $u$ in $t$, a contradiction. Thus $t=Uy$. The common subgraph has the full domain of both functions. At each input its common output is the unique output of each, so $f=h=g$ by extensionality. Their terminal values are equal, giving $z=w$. The occurrence of $f\cap_f q$ in the source should be $f\cap_f g$.
