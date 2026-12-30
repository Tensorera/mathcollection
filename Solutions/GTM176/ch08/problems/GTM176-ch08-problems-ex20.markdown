# GTM176 · Problem 8-20

- **Statement:** [ch08-s12-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch08-s12-ex01-problems.tex)
- **Status:** Solved

Let $(E_1,\dots,E_n)$ be a local orthonormal frame on $M$; $(E_1,\dots,E_n,N)$ is an orthonormal frame of $\widetilde M$ along $M$ with $\langle N,N\rangle=-1$. The Ricci tensor is the trace of $\widetilde{Rm}$ on the first and last indices:

```math
\widetilde{Rc}(U,V)=\sum_j\widetilde{Rm}(E_j,U,V,E_j)-\widetilde{Rm}(N,U,V,N).
```

**First equation.** $\widetilde{Rc}(N,N)=\sum_j\widetilde{Rm}(E_j,N,N,E_j)=\sum_j\widetilde{Rm}(N,E_j,E_j,N)$. So

```math
\widetilde S=\sum_i\widetilde{Rc}(E_i,E_i)-\widetilde{Rc}(N,N)=\sum_{i,j}\widetilde{Rm}(E_j,E_i,E_i,E_j)-2\widetilde{Rc}(N,N).
```

By the Gauss equation (8-19(d)) the double sum is $S+(\mathop{\mathrm{tr}}_ gh)^2-|h|_ g^2$. The field equation on $(N,N)$: $\rho=\widetilde{Rc}(N,N)+\frac12\widetilde S-\Lambda$. Hence

```math
2\rho=2\widetilde{Rc}(N,N)+\widetilde S-2\Lambda=S+(\mathop{\mathrm{tr}}_gh)^2-|h|_g^2-2\Lambda .
```

**Second equation.** For $X\in\mathfrak X(M)$, $\langle N,X\rangle=0$, so $J(X)=T(N,X)=\widetilde{Rc}(N,X)=\widetilde{Rc}(X,N)=\sum_j\widetilde{Rm}(E_j,X,N,E_j)=-\sum_j\widetilde{Rm}(E_j,X,E_j,N)$. By 8-19(e) this is

```math
\sum_j(Dh)(E_j,E_j,X)=\sum_j\big(-(\nabla_Xh)(E_j,E_j)+(\nabla_{E_j}h)(E_j,X)\big)=-d(\mathop{\mathrm{tr}}_gh)(X)+(\mathop{\mathrm{div}}h)(X).
```

(The divergence is the trace of $\nabla h$ on the last two indices, and $h$ is symmetric.) $\blacksquare$
