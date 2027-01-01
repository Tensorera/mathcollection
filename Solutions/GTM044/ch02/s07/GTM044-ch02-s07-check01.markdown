# Chapter II, Proof of (7.6) — Verification of (26)

**Label:** Proof of (7.6), equation (26)

[Source](../../../../ConvertedLatex%28EN%29/GTM044/chapters/ch02-s07-a-jacobian-criterion-for-nonsingularity.tex#L124) · [Equation (26)](../../../../ConvertedLatex%28EN%29/GTM044/chapters/ch02-s07-a-jacobian-criterion-for-nonsingularity.tex#L105)

**Status:** Solved

Write $f=f_1+if_2$, $X-a=h+ik$, and evaluate all derivatives at $a$. The complex derivative is $f'=f_{1,X_1}+if_{2,X_1}$. Separating real and imaginary parts of $Y-f(a)=f'(a)(X-a)$ gives

```math
Y_1-f_1(a)=f_{1,X_1}h-f_{2,X_1}k,\qquad Y_2-f_2(a)=f_{2,X_1}h+f_{1,X_1}k.
```

The Cauchy–Riemann equations give $-f_{2,X_1}=f_{1,X_2}$ and $f_{1,X_1}=f_{2,X_2}$. Substitution yields exactly the two real tangent equations (26). Hence their common real plane is the underlying real plane of the complex affine tangent line.
