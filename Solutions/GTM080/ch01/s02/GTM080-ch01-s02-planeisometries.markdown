# (v) Isometries of $E^2$

**Label:** (v) Isometries of $E^2$

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch01-s07-isometries-of-e-2.tex#L6-L10)

For an isometry $f$ put $b=f(0)$ and $T(x)=f(x)-b$. Polarization of squared distances shows $\langle T(x),T(y)\rangle=\langle x,y\rangle$. The images of the standard basis are orthonormal, and the coordinates of $T(x)$ in that basis are $x_1,x_2$. Thus $T$ is an orthogonal linear map.

An orthogonal plane matrix of determinant $1$ is a rotation, since its second column is the positive quarter-turn of its first. If $T=I$, then $f$ is a translation. Otherwise $I-T$ is invertible and $f$ rotates about $(I-T)^{-1}b$. For determinant $-1$ the second column is the negative quarter-turn of the first, giving a symmetric matrix with eigenvalues $1,-1$. In the corresponding orthonormal coordinates $f(u,v)=(u+a,-v+c)$, a reflection in $v=c/2$ followed by translation along that line.

A nonzero translation has unbounded forward orbits. The square of the last map translates by $(2a,0)$. Thus preservation of a nonempty bounded set excludes nonzero translations and forces $a=0$ in the reflection case. The identity counts as a zero-angle rotation. The nonemptiness qualification matters at line 8 because every translation preserves the empty set.
