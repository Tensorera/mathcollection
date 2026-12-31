# Appendix A, §5, (5.9), remaining multiplication cases

**Label:** Appendix A, §5, (5.9), remaining multiplication cases

[Source](../../../../ConvertedLatex%28EN%29/GTM061/chapters/back01-s05-automorphisms-of-k.tex#L168)

**Status:** Solved

Let $L=\langle1,a,b,ab\rangle$ be the quaternion subalgebra and let $c$ be the unit imaginary vector perpendicular to $L$. Multiplication by $c$ is an isometry. The composition-algebra adjoint identity gives $\langle cy,x\rangle=\langle c,x\bar y\rangle=0$ for $x,y\in L$. Thus $K=L\oplus cL$ orthogonally. This also avoids the incorrect intermediate suggestion that every unit quaternion $y$ has square $-1$.

The multiplication rules in these coordinates are
$$x(cy)=c(\bar x y),\qquad (cx)y=c(yx),\qquad (cx)(cy)=-y\bar x\qquad(x,y\in L).$$
For the first two, it suffices by bilinearity to take $x,y$ in $1,a,b,ab$. If either is one, use $xc=c\bar x$. For equal imaginary units use alternativity and $xc=-cx$. For distinct imaginary units use the orthogonal-triple identity of (5.5), which gives $(cx)y=-c(xy)=c(yx)$, and its anticommuted version $x(cy)=-c(xy)$. For the third rule write $cy=\bar y c$ and use the Moufang identity $(cx)(\bar y c)=c(x\bar y)c=-\overline{x\bar y}=-y\bar x$.

Hence $(x+cu)(y+cv)=xy-v\bar u+c(\bar x v+yu)$. The same formulas hold for the initial quaternion subalgebra and its distinguished perpendicular unit $\mathbf e_7$. The quaternion isomorphism carrying $\mathbf e_1,\mathbf e_2$ to $a,b$ preserves conjugation. Extending it by $\mathbf e_7u\mapsto c\tau(u)$ therefore preserves every product by the displayed formula. Its values on the eight standard vectors are exactly the prescribed octuple. This proves all the remaining multiplication cases simultaneously.
