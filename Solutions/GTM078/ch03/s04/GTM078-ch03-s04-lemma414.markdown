# III§4 Lemma 4.14 (Exercise)

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch03-s04-finite-state-acceptors.tex#L259-L266)

**Label:** III§4 Lemma 4.14 (Exercise)

**Status:** Solved

Since all symbols of $\mathcal F$ are unary, a term over one variable is either $x$ or uniquely of the form $f(t)$ with $f\in\mathcal F$ and $t$ a shorter term. Induction on formation therefore gives a unique word $w=f_1\cdots f_k$ such that the term is $w(x)=f_1(\cdots f_k(x)\cdots)$. The empty word corresponds to $x$. Thus $\tau:w\mapsto w(x)$ is bijective.

Term composition $s\circ t$ substitutes $t$ for $x$ in $s$. For words $u,v$, concatenation satisfies $(uv)(x)=u(v(x))$, so $\tau(uv)=\tau(u)\circ\tau(v)$. Also $\tau(1)=x$, the identity for composition. Hence $\tau$ is a monoid isomorphism.
