# Permutational wreath product.

**Label:** Permutational wreath product.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch04-s13-ss02-representations-by-permutations-of-cosets.tex#L84)

**Status:** Solved

Write $F=A^X$ with pointwise multiplication. Coordinate permutation gives automorphisms $f^b(x)=f(xb^{-1})$, since $(fh)^b=f^bh^b$ and $(f^b)^c(x)=f(xc^{-1}b^{-1})=f^{bc}(x)$. Both associations of $(bf)(ch)(dk)$ therefore give $bcd\,f^{cd}h^dk$. The identity is $1_B1_F$ and the inverse of $bf$ is $b^{-1}(f^{-1})^{b^{-1}}$. This proves the group axioms.

For the stated standard action, writing $x\cdot b=b^{-1}x$ gives $(x\cdot b)\cdot c=c^{-1}b^{-1}x=x\cdot(bc)$, and the action is regular. Thus $f^b(x)=f(bx)$ in ordinary multiplication notation.

For $X=\{1,\ldots,m\}$ represent $b$ by the permutation matrix $P_b$ with its row $i$ entry one in column $ib$, and $f$ by $D_f=\operatorname{diag}(f(i))$. Then $P_c^{-1}D_fP_c=D_{f^c}$, so $bf\mapsto P_bD_f$ is a homomorphism. Its factorization is unique because the positions determine $b$ and the entries determine $f$. Every monomial matrix with entries in $A$ has this form, yielding the claimed isomorphism. When $H$ is normal the coset action factors through the regular action of $G/H$, giving the standard wreath embedding with active group $G/H$.
