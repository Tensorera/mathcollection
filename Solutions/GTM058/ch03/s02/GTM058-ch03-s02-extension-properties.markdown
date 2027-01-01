# Chapter III, §2, embedded verification of Properties (1)–(3) in Theorem 11

**Label:** Chapter III, §2, embedded verification of Properties (1)–(3) in Theorem 11

[Source](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch03-s02-extension-of-norms.tex#L173) · [Determinant definition](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch03-s02-extension-of-norms.tex#L84)

**Status:** Solved

Let $n=[K:\mathbb Q_p]$, let $T_x$ be multiplication by $x$ on the underlying $\mathbb Q_p$-vector space, and put $N(x)=|\det T_x|_p^{1/n}$.

(1) If $x\in\mathbb Q_p$, then $T_x=xI_n$, so $N(x)=|x^n|_p^{1/n}=|x|_p$.

(2) Since $T_{xy}=T_xT_y$, multiplicativity of the determinant and the original absolute value gives $N(xy)=N(x)N(y)$.

(3) For $x=0$ the multiplication matrix is zero, hence its determinant vanishes. For $x\ne0$, the inverse linear map is $T_{x^{-1}}$, so the determinant is nonzero and $N(x)>0$. This proves all three claims before the strong triangle inequality is addressed.
