# §35.4 The infinite dihedral Weyl group

**Label:** 35.4 (unnumbered affine Weyl group verification)

[Source](../../../../ConvertedLatex%28EN%29/GTM021/chapters/ch35-s04-local-fields.tex#L10)

**Status:** Solved

Let $D(a)=\operatorname{diag}(a,a^{-1})$ and $n_0=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$. The monomial subgroup is $N=\{D(a),D(a)n_0:a\in k^\times\}$. A monomial matrix in $B$ must be diagonal, since the diagonal entries of a member of $B$ are units. Thus $T=B\cap N=\{D(a):a\in R^\times\}$. Conjugation by $n_0$ sends $D(a)$ to $D(a^{-1})$, proving normality of $T$ in $N$.

The second printed matrix is to be read as $n_1=\left(\begin{smallmatrix}0&\pi^{-1}\\-\pi&0\end{smallmatrix}\right)$. Both representatives square to $-I\in T$, and neither belongs to $T$. Write $s_i=n_iT$. Then $n_0n_1=D(\pi)$, whose class $r=s_0s_1$ has infinite order, since $D(\pi^m)\in T$ exactly when $m=0$. Every $a\in k^\times$ is $\pi^m u$ with $u\in R^\times$, so every element of $W=N/T$ is uniquely $r^m$ or $r^m s_0$. Uniqueness follows from the valuation for like forms and from diagonal versus antidiagonal representatives for unlike forms.

In the abstract group with relations $s_0^2=s_1^2=1$, cancel adjacent equal letters. The remaining alternating words have precisely the forms $r^m$ or $r^m s_0$. The uniqueness just proved shows that no further relation holds in $W$. Hence $W\cong C_2*C_2\cong\mathbb Z\rtimes C_2$, with the involution acting by inversion.

The reduction map in the source paragraph has target $\mathrm{SL}_2(\overline k)$, where $\overline k=R/P$ is the residue field. Its inverse image of the upper triangular subgroup is exactly the stated $B$.
