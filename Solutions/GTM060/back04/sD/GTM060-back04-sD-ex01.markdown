# GTM060 · App. 4 D, 1

- **Statement:** [back04-ss04-d-the-manifold-of-contact-elements.tex](../../../../ConvertedLatex%28EN%29/GTM060/chapters/back04-ss04-d-the-manifold-of-contact-elements.tex)
- **Status:** Solved

No: there are no integral manifolds of dimension greater than $n-1$ (the dimension of the contact element's own base).

Near a point the field of contact hyperplanes on the $(2n-1)$-dimensional manifold of contact elements is given by a 1-form: a contact element near a given one is $\lbrace p_1dq_1+\dots+p_{n-1}dq_{n-1}+dq_n=0\rbrace$ in suitable coordinates $q$ of the $n$-dimensional manifold, and the contact hyperplanes are the zeros of

```math
\alpha=p_1dq_1+\dots+p_{n-1}dq_{n-1}+dq_n .
```

Let $N$ be an integral manifold: $\alpha|_ N=0$, i.e. all tangent spaces of $N$ lie in the contact hyperplanes. Then $d\alpha|_ N=0$ as well. The form $d\alpha=\sum_{i=1}^{n-1}dp_i\wedge dq_i$ is nondegenerate on the hyperplane $\alpha=0$ of dimension $2n-2$: this hyperplane projects isomorphically onto the space of $(dp_i,dq_i)_ {i\lt n}$, because $dq_n=-\sum p_idq_i$ on it. So a tangent space of $N$ is a null plane in a symplectic space of dimension $2(n-1)$, and its dimension is at most $n-1$ (Section 41D). So $\dim N\le n-1$. $\blacksquare$
