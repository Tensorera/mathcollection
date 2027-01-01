# Lemma 3.17.

**Label:** Lemma 3.17.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch05-s04-appendix-the-fundamental-theorem-of-algebra.tex#L14-L18)

By Theorem 3.16 a finite separable extension $F/K$ lies in a finite Galois extension $B/K$. The finite group $\operatorname{Aut}_K B$ has only finitely many subgroups, so finite Galois correspondence gives only finitely many intermediate fields of $B/K$, hence of $F/K$.

Choose $u\in F$ maximizing $[K(u):K]$, possible because these positive integers are bounded by $[F:K]$. If $v\in F\setminus K(u)$ existed, infinitude of $K$ would give distinct $a,b\in K$ with $K(u+av)=K(u+bv)=D$. Their difference $(a-b)v$ belongs to $D$, so $v\in D$ and then $u\in D$. Thus $K(u)\subsetneq D$, contradicting maximality by the tower formula since $D$ is simple. Hence $F=K(u)$.
