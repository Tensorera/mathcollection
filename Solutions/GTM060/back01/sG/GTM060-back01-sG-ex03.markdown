# GTM060 · App. 1 G, 3

- **Statement:** [back01-ss07-g-covariant-differentiation.tex](../../../../ConvertedLatex%28EN%29/GTM060/chapters/back01-ss07-g-covariant-differentiation.tex)
- **Status:** Solved

**First identity.** $\Omega$ depends only on the values at the point, so extend $\xi,\eta,\zeta$ to coordinate fields with constant components; all brackets are zero. By Problem 1, property 4, $\nabla_\xi\eta=\nabla_\eta\xi$, etc. Then

```math
\Omega(\xi,\eta)\zeta+\Omega(\eta,\zeta)\xi+\Omega(\zeta,\xi)\eta=-\nabla_\xi\nabla_\eta\zeta+\nabla_\eta\nabla_\xi\zeta-\nabla_\eta\nabla_\zeta\xi+\nabla_\zeta\nabla_\eta\xi-\nabla_\zeta\nabla_\xi\eta+\nabla_\xi\nabla_\zeta\eta=0,
```

because $\nabla_\eta\zeta=\nabla_\zeta\eta$ cancels the first and last terms, and similarly the others.

**Second identity.** Put $(\xi\eta\alpha\beta)=\langle\Omega(\xi,\eta)\alpha,\beta\rangle$. It is skew-symmetric in $\xi,\eta$ ($\Omega$ is a 2-form) and in $\alpha,\beta$ ($\Omega(\xi,\eta)$ is a skew-symmetric operator), and by the first identity the sum over cyclic permutations of the first three arguments is zero. Write this sum for four quadruples:

```math
(\xi\eta\alpha\beta)+(\eta\alpha\xi\beta)+(\alpha\xi\eta\beta)=0,
```

```math
(\eta\alpha\beta\xi)+(\alpha\beta\eta\xi)+(\beta\eta\alpha\xi)=0,
```

```math
(\alpha\beta\xi\eta)+(\beta\xi\alpha\eta)+(\xi\alpha\beta\eta)=0,
```

```math
(\beta\xi\eta\alpha)+(\xi\eta\beta\alpha)+(\eta\beta\xi\alpha)=0 .
```

Take the first minus the second minus the third plus the fourth. By skew symmetry in the last two arguments: $(\eta\alpha\xi\beta)-(\eta\alpha\beta\xi)=2(\eta\alpha\xi\beta)$; $(\xi\eta\alpha\beta)+(\xi\eta\beta\alpha)=0$; $-(\alpha\beta\eta\xi)-(\alpha\beta\xi\eta)=0$; $-(\beta\xi\alpha\eta)+(\beta\xi\eta\alpha)=2(\beta\xi\eta\alpha)$; $(\alpha\xi\eta\beta)-(\xi\alpha\beta\eta)=(\alpha\xi\eta\beta)-(\alpha\xi\eta\beta)=0$; $-(\beta\eta\alpha\xi)+(\eta\beta\xi\alpha)=-(\beta\eta\alpha\xi)+(\beta\eta\alpha\xi)=0$. So

```math
2(\eta\alpha\xi\beta)+2(\beta\xi\eta\alpha)=0,\qquad\text{i.e.}\qquad(\eta\alpha\xi\beta)=-(\beta\xi\eta\alpha)=(\xi\beta\eta\alpha).
```

As the letters are arbitrary, this is $\langle\Omega(\eta,\alpha)\xi,\beta\rangle=\langle\Omega(\xi,\beta)\eta,\alpha\rangle$, which after renaming is the second identity $\langle\Omega(\xi,\eta)\alpha,\beta\rangle=\langle\Omega(\alpha,\beta)\xi,\eta\rangle$. $\blacksquare$
