# 12.2.4. Theorem (Jordan-Dickson). (iv)

**Label:** 12.2.4. Theorem (Jordan-Dickson). (iv)

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch04-s12-ss02-the-projective-special-linear-groups.tex#L90)

**Status:** Solved

Write $E_{ij}=e_i e_j^T$ using the standard column vectors. If $a$ commutes with every $I+E_{ij}$ for $i\ne j$, then $a_{ri}\delta_{js}=\delta_{ri}a_{js}$ for every $r,s$. Taking $s=j$ and $r\ne i$ kills every off-diagonal entry, and taking $r=i,s=j$ equates all diagonal entries. Thus a nonscalar $a$ fails to commute with some such transvection. Relabel the coordinates so that it is $I+E_{21}$.

Put $E=E_{21}$ and $y=a^{-1}$. Since $E^2=0$, the commutator is

$$x=y(I-E)a(I+E)=I+E-yEa-yEaE.$$

Here $(yEa)_{rs}=y_{r2}a_{1s}$ and $(yEaE)_{rs}=y_{r2}a_{12}\delta_{s1}$. Consequently

$$x_{rs}=\delta_{rs}+\delta_{r2}\delta_{s1}-y_{r2}(a_{1s}+a_{12}\delta_{s1}).$$

For $s\ge2$ this is the displayed formula in the source, and the same computation supplies the omitted first column. Normality gives $x\in H$, while the choice of transvection gives $x\ne I$.
