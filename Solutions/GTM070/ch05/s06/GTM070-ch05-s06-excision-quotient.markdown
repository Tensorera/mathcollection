# §6. The free quotient complex in the alternative proof of excision

**Label:** §6. The free quotient complex in the alternative proof of excision

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch05-s06-ex01-exercises.tex#L41-L79)

Let $D=C(X\setminus W,A\setminus W)$ and $C=C(X,A)$. The basis of $D_n$ consists of nondegenerate cubes avoiding $W$ whose images are not contained in $A\setminus W$. Their images in $X$ are exactly the members of the relative basis of $C_n$ avoiding $W$. Changing the codomain by inclusion preserves degeneracy and distinguishes different cubes. Thus $D_n\to C_n$ is a coordinate inclusion.

The quotient $Q_n=C_n/D_n$ is free on the complementary basis, namely relative basis cubes meeting $W$. Lifting these basis elements gives a homomorphism section of $C_n\to Q_n$ in every degree. Hence $0\to D\to C\to Q\to0$ is degreewise split. The section need not respect the differential.

Integral excision under $\overline W\subset\operatorname{int}A$ makes $H_n(D)\to H_n(C)$ an isomorphism, so the long exact sequence gives $H_n(Q)=0$ for all $n$. The universal coefficient theorem for the free complex $Q$ yields $H_n(Q\otimes G)=0$. Tensoring the split sequence remains exact, and its long exact sequence gives the required isomorphism $H_n(D\otimes G)\to H_n(C\otimes G)$.
