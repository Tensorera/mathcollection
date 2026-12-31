# Chapter 2, Section 1, 1.68 Inverse Images.

**Label:** 1.68 Inverse Images.

[Source, lines 456–466](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch02-s01-the-base-category.tex#L456)

**Status:** Solved

Use ordinary composition. Let $i:A\hookrightarrow Y$ and $i':A'\hookrightarrow Y$ represent the same subobject, so $i'u=i$ for an isomorphism $u:A\to A'$. Let $(P,j,g)$ and $(P',j',g')$ be pullbacks along $f:X\to Y$, with $j:P\to X$, $g:P\to A$ and likewise for the primed maps.

The pair $(j,ug)$ satisfies $fj=i'ug$. By the second pullback property there is a unique $v:P\to P'$ with $j'v=j$ and $g'v=ug$. Interchanging the two pullbacks and using $u^{-1}$ gives $w:P'\to P$ with $jw=j'$ and $gw=u^{-1}g'$. Then $wv$ has the same two projections as $1_P$, and $vw$ has the same two projections as $1_{P'}$. Uniqueness makes them identities. Thus $v$ is an isomorphism over $X$, so $[j]=[j']$. Taking $i=i'$ and $u=1$ proves independence of the chosen pullback as well.
