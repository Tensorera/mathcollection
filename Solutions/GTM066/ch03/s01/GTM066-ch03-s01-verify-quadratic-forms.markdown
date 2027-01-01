# Section 3.1, Binary quadratic forms verification

**Label:** Section 3.1, Binary quadratic forms verification

**Source:** [Actions and Linear Representations, line 37](../../../../ConvertedLatex%28EN%29/GTM066/chapters/ch03-s01-actions-and-linear-representations.tex#L37)

**Status:** Solved

For each $k$-algebra $R$ use the free module of homogeneous quadratic polynomials in two variables, with ordered basis $x^2,xy,y^2$. For a column $v=(x,y)^t$ put $(T_Mq)(v)=q(M^tv)$. Expanding the images of the three basis monomials for $M=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$ gives the columns $(a^2,2ac,c^2)^t$, $(ab,ad+bc,cd)^t$ and $(b^2,2bd,d^2)^t$, exactly the displayed matrix.

Now $(T_MT_Nq)(v)=q(N^tM^tv)=q((MN)^tv)$ and $T_I=1$. In particular $T_{M^{-1}}$ is the inverse of $T_M$. All entries are polynomials over the base, so this is a natural homomorphism $\mathbf{GL}_2\to\mathbf{GL}_3$. The use of formal polynomial coefficients makes the proof valid in characteristic two and over finite rings.
