# Example 6.3

**Label:** Example 6.3

[Source](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch04-s07-examples.tex#L47)

**Status:** Solved

Write $P=\langle a,b\mid a^3=b^2\rangle$ and $Q=\langle x,y\mid xyx=yxy\rangle$. The latter equality is equivalent to the given relator $xyxy^{-1}x^{-1}y^{-1}$.

In $Q$, set $a=xy$ and $b=xyx$. Then $(xy)^3=(xyx)(yxy)=(xyx)^2$, so these substitutions define a homomorphism $P\to Q$.

In $P$, set $x=a^{-1}b$ and $y=b^{-1}a^2$. Their product is $xy=a$, giving $xyx=b$. Also $yxy=ya=b^{-1}a^3=b$ by the defining relation. Thus these substitutions define a homomorphism $Q\to P$.

The composite on $P$ fixes $a$ and $b$ by the computations $xy=a$ and $xyx=b$. The composite on $Q$ fixes $x$ because $(xy)^{-1}(xyx)=x$, and fixes $y$ because $(xyx)^{-1}(xy)^2=y$. Hence the homomorphisms are inverse isomorphisms.
