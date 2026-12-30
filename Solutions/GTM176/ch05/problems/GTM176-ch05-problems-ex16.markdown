# GTM176 · Problem 5-16

- **Statement:** [ch05-s17-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch05-s17-ex01-problems.tex)
- **Status:** Solved

Define the 1-form $\alpha$ by $\alpha(X)=\langle F\otimes X^\flat,G\rangle$, in components $\alpha_j=F^{i_1\dots i_k}G_{i_1\dots i_kj}$ (indices raised with $g$). Then $\alpha^\sharp$ is a smooth vector field with components $\alpha^j=F_{i_1\dots i_k}G^{i_1\dots i_kj}$. By Problem 5-14 and the product rule for $\nabla$ (which commutes with contractions and with raising of indices)

```math
\mathop{\mathrm{div}}\alpha^\sharp=\alpha^j{}_{;j}=F_{i_1\dots i_k;j}G^{i_1\dots i_kj}+F_{i_1\dots i_k}G^{i_1\dots i_kj}{}_{;j}=\langle\nabla F,G\rangle+\langle F,\mathop{\mathrm{div}}G\rangle,
```

because $\mathop{\mathrm{div}}G=\mathop{\mathrm{tr}}_ g(\nabla G)$ has the components $G_{i_1\dots i_kj;}{}^j$. By the divergence theorem (Problem 2-22)

```math
\int_M\big(\langle\nabla F,G\rangle+\langle F,\mathop{\mathrm{div}}G\rangle\big)dV_g=\int_{\partial M}\langle\alpha^\sharp,N\rangle dV_{\widehat g},
```

and $\langle\alpha^\sharp,N\rangle=\alpha(N)=F_{i_1\dots i_k}G^{i_1\dots i_kj}N_j=\langle F\otimes N^\flat,G\rangle$. This is the claimed formula. $\blacksquare$
