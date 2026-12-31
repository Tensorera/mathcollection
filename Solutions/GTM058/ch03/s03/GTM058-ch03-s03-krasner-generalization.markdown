# Chapter III, §3, embedded generalization of Krasner's Lemma

**Label:** Chapter III, §3, embedded generalization of Krasner's Lemma

[Source](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch03-s03-the-algebraic-closure-of-q-p.tex#L104) · [Krasner's Lemma](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch03-s03-the-algebraic-closure-of-q-p.tex#L86)

**Status:** Solved

Let $K$ be a finite extension of $\mathbb Q_p$ and choose a finite Galois extension $E/K$ containing $a,b$. Every $K$-automorphism $\sigma$ of $E$ preserves the extended absolute value by uniqueness of its extension from $\mathbb Q_p$. For $\sigma\in\operatorname{Gal}(E/K(b))$, we have $|\sigma(a)-b|_p=|a-b|_p$. Hence

```math
|\sigma(a)-a|_p\le\max(|\sigma(a)-b|_p,|b-a|_p)=|b-a|_p.
```

If $\sigma(a)\ne a$, it is a distinct conjugate over $K$, contradicting the assumed strict inequalities. Thus every such $\sigma$ fixes $a$. The fixed-field theorem gives $a\in K(b)$ and consequently $K(a)\subseteq K(b)$.

The conjugates in line 104 must be read as those over $K$ other than $a$. In the original statement at line 86 the algebraic-closure notation is needed for the ambient field of $a,b$.
