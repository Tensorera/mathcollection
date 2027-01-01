# Theorem 5.2(a)–(c)

**Label:** Theorem 5.2(a)–(c)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s05-elliptic-complexes.tex#L75)

Let $L$ be the total differential, so $L^2=(L^*)^2=0$ and $\Delta=LL^*+L^*L$. Theorem 4.12 applies degreewise to the self-adjoint elliptic Laplacians. Denote their harmonic projections and Green operators collectively by $H,G$.

(a) The identity $I=H+\Delta G$ gives $u=Hu+LL^*Gu+L^*LGu$. The last two terms lie in $\operatorname{im}L$ and $\operatorname{im}L^*$, which are orthogonal because $(La,L^*b)=(L^2a,b)=0$. For $h\in\ker\Delta$, the energy identity $0=(\Delta h,h)=\|Lh\|^2+\|L^*h\|^2$ shows orthogonality to both images. This proves the direct orthogonal decomposition.

(b)(1)–(2) The inverse of $\Delta$ on the harmonic complement, extended by zero on harmonics, satisfies $\Delta G=G\Delta=I-H$ and $HG=GH=H\Delta=\Delta H=0$.

(3) Expanding $L\Delta$ and $\Delta L$ gives $LL^*L$ in both cases. The adjoint calculation gives $L^*\Delta=\Delta L^*$.

(4) Both $LGu$ and $GLu$ are orthogonal to harmonics. The first satisfies $\Delta LGu=L(I-H)u=Lu$ and the second satisfies $\Delta GLu=(I-H)Lu=Lu$. Uniqueness on the harmonic complement proves equality. Replace $L$ by $L^*$ to obtain the other commutation relation.

(c) The finite sum of elliptic kernels is finite dimensional. A closed $u$ is orthogonal to $\operatorname{im}L^*$, so (a) reduces to $u=Hu+LL^*Gu$. It is cohomologous to $Hu$. A harmonic exact form lies in two orthogonal summands and is zero. Thus $h\mapsto[h]$ is the claimed canonical isomorphism in every degree.
