# Theorem 4.12(a)–(d)

**Label:** Theorem 4.12(a)–(d)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s04-a-parametrix-for-elliptic-differential-operators.tex#L168)

(a) Let $K=\ker L$ on smooth sections. Theorem 4.8 gives a finite orthonormal basis $h_1,\ldots,h_d$ of smooth sections. Define $Hu=\sum_j(u,h_j)h_j$. This projects onto $K$ and extends boundedly between any two Sobolev orders because pairing with each smooth $h_j$ is continuous on every $W^s$.

(b) Define $Gu$ as the unique solution in $K^\perp$ of $Lv=(I-H)u$, supplied for smooth $u$ by Theorem 4.11 and self-adjointness. Uniqueness implies linearity. Then $LG=I-H$. Also $(I-H)u$ is orthogonal to $K$ and solves $Lv=Lu$, proving $GL=I-H$. The construction gives $GH=HG=LH=HL=0$.

(c) For any $s$ put $M_s=(I-H)W^s$. The restriction $L_{s+m}:M_{s+m}\to M_s$ is injective by regularity of the kernel and has closed range by the Fredholm argument. Its range contains every smooth element of $M_s$ by Theorem 4.11. These are dense in $M_s$ by boundedness of $I-H$, hence the range is all of $M_s$. The bounded inverse theorem gives $G:W^s\to W^{s+m}$ bounded after composition with $I-H$. Since the differential order $m$ is nonnegative, this implies $G\in\mathrm{OP}_0$ and includes $L^2$ boundedness.

(d) Both $GL$ and $LG$ equal $I-H$, whose image on smooth sections is precisely the smooth part of $K^\perp$. The identity $u=Hu+(I-H)u$ therefore gives both stated orthogonal decompositions.
