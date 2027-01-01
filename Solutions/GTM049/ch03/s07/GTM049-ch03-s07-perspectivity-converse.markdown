# Conversely, it is quite easy to show that if two distinct hyperplanes $M$, $M'$ in $V$ are given, together with a point A not on $M$ or $M'$ and a hyperplane $H$ through $M \cap M'$ but distinct from $M$ and $M'$, then there is a unique central collineation $\pi$ with center A, hyperplane $H$ and such that $M\pi = M'$.

**Label:** Conversely, it is quite easy to show that if two distinct hyperplanes $M$, $M'$ in $V$ are given, together with a point A not on $M$ or $M'$ and a hyperplane $H$ through $M \cap M'$ but distinct from $M$ and $M'$, then there is a unique central collineation $\pi$ with center A, hyperplane $H$ and such that $M\pi = M'$.

[Source](../../../../ConvertedLatex%28EN%29/GTM049/chapters/ch03-s07-central-collineations.tex#L67)

**Status:** Solved

Write $K=M\cap M'$, choose $u\in M\setminus K$ and $0\ne a\in A$. Since $A$ lies outside $M'$, there is a unique scalar $t$ such that $u'=u+ta\in M'$, obtained by applying a nonzero defining functional of $M'$. Here $t\ne0$ and $u'\notin K$, since otherwise $a\in M$. We have $M\cap H=M'\cap H=K$ by dimension, so $u,u'$ are outside $H$.

Define $f$ to fix $H$ pointwise and send $u$ to $u'$. It is invertible since $V=H\oplus Fu=H\oplus Fu'$. It sends $M=K+Fu$ onto $M'=K+Fu'$, and $V(f-1)=Fa$ shows that its projectivity has center $A$. It is nonidentity since it moves $M$.

For uniqueness normalize any competing representative $g$ to fix $H$ pointwise. Then $V(g-1)=F(ug-u)$ gives its center, which must be $A$. Hence $ug=u+sa\in M'$ for some $s$, forcing $s=t$. The representatives agree on $H$ and $u$, so are equal.
