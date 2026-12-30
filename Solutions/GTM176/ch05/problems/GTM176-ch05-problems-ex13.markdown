# GTM176 · Problem 5-13

- **Statement:** [ch05-s17-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch05-s17-ex01-problems.tex)
- **Status:** Solved

**(a)** $(\nabla_X\eta)(Y)-(\nabla_Y\eta)(X)=X(\eta(Y))-\eta(\nabla_XY)-Y(\eta(X))+\eta(\nabla_YX)$. By the symmetry of $\nabla$, $\nabla_XY-\nabla_YX=[X,Y]$, so this is $X(\eta(Y))-Y(\eta(X))-\eta([X,Y])=d\eta(X,Y)$.

**(b)** Both sides are $(k+1)$-forms defined independently of coordinates. Let $p\in M$ and take normal coordinates centered at $p$. At $p$ the Christoffel symbols vanish, so $\nabla\eta$ has at $p$ the components $\eta_{i_1\dots i_k;m}=\partial_m\eta_{i_1\dots i_k}$, i.e. with $\eta=\frac1{k!}\sum\eta_{i_1\dots i_k}dx^{i_1}\wedge\dots\wedge dx^{i_k}$, regarded as a tensor,

```math
\nabla\eta|_p=\sum\partial_m\eta_{i_1\dots i_k}\,dx^{i_1}\otimes\dots\otimes dx^{i_k}\otimes dx^m .
```

Now $\mathop{\mathrm{Alt}}(dx^{i_1}\otimes\dots\otimes dx^{i_k}\otimes dx^m)=\frac1{(k+1)!}dx^{i_1}\wedge\dots\wedge dx^{i_k}\wedge dx^m$ in the convention of the book, and moving $dx^m$ to the front gives the sign $(-1)^k$. So

```math
\mathop{\mathrm{Alt}}(\nabla\eta)|_p=\frac{(-1)^k}{(k+1)!}\sum\partial_m\eta_{i_1\dots i_k}dx^m\wedge dx^{i_1}\wedge\dots\wedge dx^{i_k}=\frac{(-1)^kk!}{(k+1)!}\,d\eta|_p=\frac{(-1)^k}{k+1}d\eta|_p .
```

So $d\eta=(-1)^k(k+1)\mathop{\mathrm{Alt}}(\nabla\eta)$. (For $k=1$: $-2\mathop{\mathrm{Alt}}(\nabla\eta)(X,Y)=-\big((\nabla\eta)(X,Y)-(\nabla\eta)(Y,X)\big)=-(\nabla_Y\eta)(X)+(\nabla_X\eta)(Y)$, in agreement with (a).) $\blacksquare$
