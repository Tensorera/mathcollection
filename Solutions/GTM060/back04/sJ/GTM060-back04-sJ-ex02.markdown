# GTM060 · App. 4 J, 2

- **Statement:** [back04-ss10-j-computational-formulas.tex](../../../../ConvertedLatex%28EN%29/GTM060/chapters/back04-ss10-j-computational-formulas.tex)
- **Status:** Solved
- **Statement issue:** in the notation of the solution $z_0=z$ should be $q_0=z$; the result refers to the bracket of Section 39

Let $H,H'$ be the homogeneous hamiltonians corresponding to $K,K'$. By the correspondence between contact fields and homogeneous hamiltonian fields, the contact hamiltonian of the bracket of the contact fields is obtained from the hamiltonian of the bracket of the hamiltonian fields, which is $(H,H')$ (Corollary 5 of Section 40B), at the points $p=x$, $p_0=1$, $q=y$, $q_0=z$. ($(H,H')$ is again homogeneous of degree 1 in $\mathbf p$.)

By Section 40A, $(H,H')=H_{\mathbf q}H'_ {\mathbf p}-H_{\mathbf p}H'_ {\mathbf q}=H_qH'_ p-H_pH'_ q+H_{q_0}H'_ {p_0}-H_{p_0}H'_ {q_0}$. With $H_p=K_x$, $H_q=K_y$, $H_{q_0}=K_z$, $H_{p_0}=K-xK_x=EK$ and the same for $K'$,

```math
(H,H')=K_yK'_x-K_xK'_y+K_z\,EK'-K'_z\,EK .
```

The first two terms are the Poisson bracket $(K,K')$ in the variables $x$ (momenta), $y$ (coordinates) for fixed $z$. So the contact hamiltonian is $(K,K')+K_zEK'-K_z'EK$.

*Check.* $K=1$ (field $\partial_z$), $K'=z$: by Problem 1 the field of $K'$ is $\dot x=x$, $\dot y=0$, $\dot z=z$. The bracket of Section 39 is $[X,X']=(X'\nabla)X-(X\nabla)X'=-\partial_z$, with contact hamiltonian $\omega(-\partial_z)=-1$. The formula: $(1,z)=0$, $K_z=0$, $K_z'EK=1$, result $-1$. $\blacksquare$
