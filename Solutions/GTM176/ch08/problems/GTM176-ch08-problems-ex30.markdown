# GTM176 · Problem 8-30

- **Statement:** [ch08-s12-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch08-s12-ex01-problems.tex)
- **Status:** Solved

$\mathbb R^{n+1}$ is flat, so by the Gauss equation $Rm(x,v,w,y)=h(x,y)h(v,w)-h(x,w)h(v,y)$. Take the trace over $x,y$ with an orthonormal basis $(b_i)$ of $T_pM$:

```math
Rc(v,w)=\sum_iRm(b_i,v,w,b_i)=(\mathop{\mathrm{tr}}s)\,h(v,w)-\sum_ih(b_i,w)h(v,b_i)=nH\langle sv,w\rangle-\sum_i\langle sw,b_i\rangle\langle sv,b_i\rangle .
```

The last sum is $\langle sv,sw\rangle=\langle s^2v,w\rangle$. So $Rc(v,w)=\langle nHsv-s^2v,w\rangle$. $\blacksquare$
