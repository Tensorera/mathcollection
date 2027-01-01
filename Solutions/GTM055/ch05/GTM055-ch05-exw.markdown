# Chapter 5 · W.

**Label:** W.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L359)

**Status:** Solved

If $f=u+iv$ is analytic, differentiating the Cauchy–Riemann equations and using equality of mixed derivatives gives $u_{xx}+u_{yy}=v_{xx}+v_{yy}=0$. Thus both $f$ and $\bar f$ are harmonic. Linearity of the Laplacian gives harmonicity of $f+g$ and of $f+\bar g$ for analytic $f,g$.

Conversely write the complex harmonic function as $h=u+iv$. Both real components are harmonic. By [Problem V](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L354), simple connectivity gives analytic functions $U=u+i\widetilde u$ and $V=v+i\widetilde v$. Define

```math
f=\frac{U+iV}{2},\qquad g=\frac{U-iV}{2}.
```

Both are analytic and $f+\bar g=(U+\bar U)/2+i(V+\bar V)/2=u+iv=h$.

If $h=f_1+\bar g_1=f_2+\bar g_2$, then $f_1-f_2=\overline{g_2-g_1}$ is analytic and is also the conjugate of an analytic function. By [Problem B(i)](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L34) it is a constant $c$. Hence $f_1=f_2+c$ and $g_1=g_2-\bar c$. These changes preserve $h$, proving exactly the stated constant ambiguity.
