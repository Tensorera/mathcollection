# Proposition 3.4 (ii)

[Source](../../../../ConvertedLatex%28EN%29/GTM076/chapters/ch03-s05-some-properties-of-projective-schemes.tex#L8)

**Label:** Proposition 3.4 (ii)

**Status:** Solved

The nilradical of a nonnegatively graded ring is homogeneous. Indeed the highest component of a nilpotent element is nilpotent by inspecting its power of highest degree. Subtract that component and repeat, using closure of the nilradical under subtraction. Thus $I=A_+\cap\sqrt{0}$ is homogeneous and $\bar A=A/I$ retains $A_0$ and the images of a finite set of homogeneous algebra generators. The quotient preserves degrees.

Every homogeneous prime contains $I$, so the induced map on Proj is a homeomorphism. On a homogeneous chart of positive degree $\alpha$ the induced map is $A_{[\alpha]}\to\bar A_{[\bar\alpha]}$. It is surjective by lifting homogeneous numerators. Its kernel consists of nilpotents, by localization of the nil ideal $I$. Conversely, if $a/\alpha^m$ is nilpotent, then $\alpha^s a^q=0$ for some $s,q$. Choose $t\ge1$ with $tq\ge s$. The element $\alpha^ta$ is nilpotent of positive degree, so lies in $I$, and the original fraction becomes zero in the quotient. Thus the kernel is the entire nilradical of the chart ring. The identifications commute with restriction, proving that the resulting scheme is the reduction of $\operatorname{Proj}A$. This also handles nilpotents of degree zero by multiplying their representatives by a positive power of $\alpha$.
