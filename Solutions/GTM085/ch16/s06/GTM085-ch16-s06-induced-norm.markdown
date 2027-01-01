# 16.6 (the induced algebra norm on L¹)

**Label:** 16.6 (the induced algebra norm on L¹)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s06-banach-algebras-applied-to-multipliers.tex#L28)

Put $N(f)=\|\widehat f\|_{p,p}$ on $L^1$. Fourier uniqueness makes this a norm, and $N(f*g)\leq N(f)N(g)$ follows from composition of convolution operators. Also $N(f)\leq\|f\|_1$ and $|\widehat f(n)|\leq N(f)$. Translations act isometrically since convolution by $T_af$ is translation of the output of convolution by $f$. Moreover $N(T_af-f)\leq\|T_af-f\|_1\to0$.

Polynomials are dense for $N$ by their $L^1$ density. For a nontrivial continuous homomorphism $L$ on this normed convolution algebra, the identities $e_n*e_n=e_n$ and $e_n*e_m=0$ for $n\ne m$ show that exactly one $e_n$ has image one. Then $L(f)=L(f*e_n)=\widehat f(n)$. The evaluation is continuous and extends uniquely to the completion, which is $\mathfrak m_p$ under the Fourier map. This verifies the character conclusion directly from the properties of the induced norm.
