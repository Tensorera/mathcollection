# 15.5.4(6) (closed graph of the quotient map)

**Label:** 15.5.4(6) (closed graph of the quotient map)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s05-sets-of-type-p-q-and-of-type-lambda-p.tex#L120-L138)

Write $F=\mathbb Z\setminus E$ and $Q=C/C_F$. The subspace $C_F$ is closed because it is the intersection of the kernels of the Fourier coefficient maps indexed by $E$. Therefore $Q$ is Banach. For $n\in E$ the functional $l_n(g+C_F)=\widehat g(n)$ is well defined and satisfies $|l_n(g+C_F)|\leq\inf_{h\in C_F}\|g+h\|_\infty=\|g+C_F\|_Q$.

Assumption (e) gives a coset $Tf$ for each $f\in L^{p'}$. Equality of coefficients on $E$ means that two representatives differ by an element of $C_F$, so the coset is unique and depends linearly on $f$. If $f_j\to f$ in $L^{p'}$ and $Tf_j\to v$ in $Q$, then $l_n(v)=\lim l_n(Tf_j)=\lim\widehat f_j(n)=\widehat f(n)$ for each $n\in E$. Thus $v=Tf$, proving closedness.

The closed graph theorem gives $\|Tf\|_Q\leq A\|f\|_{p'}$. For nonzero $f$ choose a representative within $\|f\|_{p'}$ of the defining infimum. It has norm at most $(A+1)\|f\|_{p'}$. Choose zero for zero input. This justifies the uniform bound without assuming that the infimum is attained.

**Source clarification.** A dot denotes the coset in $Q$. The equality defining its representative at line 125 is the equality of Fourier restrictions $\widehat g|E=\widehat f|E$.
