# Chapter 2 · U.

**Label:** U.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex02-problems.tex#L200) · [Tensor product universal property](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex01-problems.tex#L467)

**Status:** Solved

For the fixed independent family $x_1,\ldots,x_n$, extend it to a basis of $\mathcal E$ and take its coordinate functionals $f_k$ with $f_k(x_i)=\delta_{ki}$. The bilinear map $(u,v)\mapsto f_k(u)v$ induces a linear map $L_k$ on the tensor product. Thus $L_k(t)=y_k$, recovering each coefficient vector uniquely for this fixed family. Interchanging the roles of the factors and using $(u,v)\mapsto g_k(v)u$ proves the other assertion. The independence hypothesis does not give uniqueness if the chosen independent family itself may change.

Bilinearity makes $x\otimes y=0$ if either factor vanishes. If $x\ne0$, apply the one-vector recovery map to $x\otimes y=0$ to obtain $y=0$.

If $x\otimes y=x'\otimes y'\ne0$, all four vectors are nonzero. Independence of $x,x'$ would force both coefficients $y,-y'$ of the zero tensor to vanish. Thus $x=\lambda x'$ for some nonzero scalar $\lambda$. Substitution gives $x'\otimes(\lambda y-y')=0$, hence $y'=\lambda y$.
