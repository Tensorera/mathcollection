# Equations (1.5)–(1.6) — real and imaginary parts of the Hermitian metric

**Label:** Equations (1.5)–(1.6) — real and imaginary parts of the Hermitian metric

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch05-s01-hermitian-exterior-algebra-on-a-hermitian-vector-space.tex#L105) · [Fundamental form](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch05-s01-hermitian-exterior-algebra-on-a-hermitian-vector-space.tex#L113)

Write $h=S+iA$. Hermitian symmetry gives $S(v,u)=S(u,v)$ and $A(v,u)=-A(u,v)$, and $S(u,u)=h(u,u)>0$ for $u\ne0$. Thus $S$ is the underlying Euclidean metric. The second scalar-linearity rule in the footnote preceding this calculation requires a conjugated scalar in the second argument.

Indeed $h(u,\lambda v)=\overline{h(\lambda v,u)}=\bar\lambda h(u,v)$. Taken literally with $\lambda=i$ and $u=v\ne0$, the footnote contradicts positivity and Hermitian symmetry.

The passage from tensors to wedges just before (1.5) uses the normalized antisymmetrization
$$
j(a\wedge b)=\tfrac12(a\otimes b-b\otimes a).
$$
This is well defined by alternation and is a right inverse to the exterior quotient $a\otimes b\mapsto a\wedge b$. Since $\bar h$ is the transpose of $h$, we get
$$
A=\frac{h-\bar h}{2i}
=\frac1{2i}\sum_{\mu,\nu}h_{\mu\nu}
(z_\mu\otimes\bar z_\nu-\bar z_\nu\otimes z_\mu)
=-2j(\Omega),
\qquad
\Omega=\frac i2\sum_{\mu,\nu}h_{\mu\nu}z_\mu\wedge\bar z_\nu.
$$
Thus (1.6) means $h=S-2i j(\Omega)$. Injectivity of $j$ gives basis independence. Each wedge has type $(1,1)$, and $j$ commutes with conjugation, so reality follows from that of $A$.

Take the dual coframe to an $h$-orthonormal basis and write $z_\mu=x_\mu+i y_\mu$. Expanding $h=\sum z_\mu\otimes\bar z_\mu$ gives $S=\sum(x_\mu\otimes x_\mu+y_\mu\otimes y_\mu)$ and $A=\sum(y_\mu\otimes x_\mu-x_\mu\otimes y_\mu)$. Since $z_\mu\wedge\bar z_\mu=-2i x_\mu\wedge y_\mu$, (1.5) gives $\Omega=\sum x_\mu\wedge y_\mu$, as in (1.8)–(1.9).

For determinant evaluation $(a\wedge b)(u,v)=a(u)b(v)-a(v)b(u)$ the associated tensor is $2j(a\wedge b)$. Hence in this convention $\Omega(u,v)=-A(u,v)$ and $h(u,v)=S(u,v)-i\Omega(u,v)$. Applying the printed factor two directly to determinant evaluation would be false already for $h(u,v)=u\bar v$ on $\mathbf C$, where $h(1,i)=-i$ and $(dx\wedge dy)(1,i)=1$.
