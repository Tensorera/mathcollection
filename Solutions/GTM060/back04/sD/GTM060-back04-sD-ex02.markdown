# GTM060 · App. 4 D, 2

- **Statement:** [back04-ss04-d-the-manifold-of-contact-elements.tex](../../../../ConvertedLatex%28EN%29/GTM060/chapters/back04-ss04-d-the-manifold-of-contact-elements.tex)
- **Status:** Solved
- **Check:** contact elements are not oriented; $n\ge2$

No. Suppose that $\alpha$ is a differential 1-form on the manifold of all contact elements of $M^n$ whose zero space at every point is the contact hyperplane; in particular $\alpha\neq0$ everywhere.

Fix a point $q\in M$ and consider the contact elements at $q$. A contact element is the set of zeros in $TM_q$ of a covector $p\ne0$, determined up to a factor. Let $\pi$ be the projection of the manifold of contact elements onto $M$. The contact hyperplane at the element $[p]$ is the set of zeros of $\xi\mapsto p(\pi_\ast \xi)$. Two linear forms with the same zeros are proportional, so

```math
\alpha_{[p]}(\xi)=f(p)\,p(\pi_*\xi)
```

with a number $f(p)\ne0$, a continuous function of $p\in T^\ast M_q\setminus0$. The left side depends only on $[p]$. For $p$ and $-p$ we get the same contact element, so $f(-p)(-p)=f(p)p$, i.e. $f(-p)=-f(p)$.

The set $T^\ast M_q\setminus0=\mathbb R^n\setminus0$ is connected for $n\ge2$. A continuous function on it that takes values of opposite signs at $p$ and $-p$ vanishes somewhere. This contradicts $f\neq0$. The argument uses only one point $q$, so it applies to every manifold, also to $\mathbb R^n$ and the ordinary plane. (On the manifold of oriented contact elements such a form exists: $\alpha=p(\pi_\ast \cdot)$ with $|p|=1$ in some riemannian metric.) $\blacksquare$
