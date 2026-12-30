# GTM176 · Exercise C.13

- **Statement:** [ch12-s34-group-actions-on-manifolds.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch12-s34-group-actions-on-manifolds.tex)
- **Status:** Solved

$\theta:H\times N\to N$ is a left action by automorphisms: $\theta_h\theta_{h'}=\theta_{hh'}$, $\theta_e=\mathrm{Id}$, $\theta_h(nn')=\theta_h(n)\theta_h(n')$.

*Associativity:*

```math
\big((n,h)(n',h')\big)(n'',h'')=(n\theta_h(n')\theta_{hh'}(n''),hh'h''),
```

```math
(n,h)\big((n',h')(n'',h'')\big)=(n\theta_h(n'\theta_{h'}(n'')),hh'h'')=(n\theta_h(n')\theta_{hh'}(n''),hh'h'').
```

*Identity:* $(e,e)(n,h)=(e\thinspace \theta_e(n),h)=(n,h)$, $(n,h)(e,e)=(n\theta_h(e),h)=(n,h)$.

*Inverse:* with $m=\theta_{h^{-1}}(n^{-1})$:

```math
(n,h)(m,h^{-1})=(n\theta_h\theta_{h^{-1}}(n^{-1}),e)=(nn^{-1},e)=(e,e),
```

```math
(m,h^{-1})(n,h)=(\theta_{h^{-1}}(n^{-1})\theta_{h^{-1}}(n),e)=(\theta_{h^{-1}}(e),e)=(e,e).
```

*Smoothness:* the multiplication $((n,h),(n',h'))\mapsto(n\cdot\theta(h,n'),hh')$ and the inversion $(n,h)\mapsto(\theta(h^{-1},n^{-1}),h^{-1})$ are compositions of the multiplications and inversions of $N$ and $H$ and of the smooth map $\theta$. So $N\rtimes_\theta H$ is a Lie group. $\blacksquare$
