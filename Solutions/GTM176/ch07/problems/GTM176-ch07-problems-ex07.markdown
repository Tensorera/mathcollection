# GTM176 · Problem 7-7

- **Statement:** [ch07-s08-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch07-s08-ex01-problems.tex)
- **Status:** Solved

Write $u_i=u_{;i}$. By (5.29)

```math
\Delta\big(\tfrac12|\mathop{\mathrm{grad}}u|^2\big)=\tfrac12(u_iu^i)_{;j}{}^j=(u_{i;j}u^i)_;{}^j=u_{i;j}u^{i;j}+u^iu_{i;j}{}^j .
```

The first term is $|\nabla^2u|^2$. In the second, $u_{i;j}=u_{j;i}$ (the Hessian is symmetric), so $u_{i;j}{}^j=u_{j;i}{}^j=g^{jk}u_{j;ik}$. By (7.21) for $\beta=du$: $u_{j;ik}-u_{j;ki}=R_{ikj}{}^mu_m$. Contracting with $g^{jk}$:

```math
u_{j;i}{}^j=u_{j;}{}^j{}_i+g^{jk}R_{ikj}{}^mu_m=(\Delta u)_{;i}+g^{jk}R_{ikjm}u^m .
```

By the symmetries (a), (b), $g^{jk}R_{ikjm}=g^{jk}R_{kimj}=R_{im}$. So $u^iu_{i;j}{}^j=u^i(\Delta u)_ {;i}+R_{im}u^iu^m=\langle\mathop{\mathrm{grad}}\Delta u,\mathop{\mathrm{grad}}u\rangle+Rc(\mathop{\mathrm{grad}}u,\mathop{\mathrm{grad}}u)$. $\blacksquare$
