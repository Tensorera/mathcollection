# Chapter V, §4 — Extending an isometry

**Label:** Chapter V, §4, verification of the isomorphism between completions

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch05-ex02-exercises.tex#L208)

**Status:** Solved

Choose $a_n\to A,b_n\to B$ in the dense subfield. The triangle inequality gives convergence of sums, and $a_nb_n-AB=a_n(b_n-B)+(a_n-A)B$ gives convergence of products since $a_n$ is bounded. Applying these facts in both fields gives $\bar s(A+B)=\lim(s(a_n)+s(b_n))=\bar s(A)+\bar s(B)$ and $\bar s(AB)=\bar s(A)\bar s(B)$. Constant sequences show that $\bar s$ extends $s$ and preserves $1$. Continuity of the absolute values gives $\varphi_2(\bar s(A))=\lim\varphi_2(s(a_n))=\varphi_1(A)$. The extension of $s^{-1}$ sends $\lim s(a_n)$ back to $\lim a_n$, and the same calculation in reverse proves the other composition is the identity. Any two isometric extensions are continuous and agree on the approximating sequences, hence agree everywhere by uniqueness of limits.
