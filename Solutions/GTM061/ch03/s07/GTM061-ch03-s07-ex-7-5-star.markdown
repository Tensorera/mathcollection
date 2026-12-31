# Chapter III, §7, (7.5*)

**Label:** Chapter III, §7, (7.5*)

[Source](../../../../ConvertedLatex%28EN%29/GTM061/chapters/ch03-s08-3-corollary-the-homomorphisms.tex#L47)

**Status:** Solved

The conclusion uses $\Delta^r,D^r$, so the final bound printed as $q<2n$ is read as $r<2n$. Homology of $X$ here is reduced, as in the surrounding discussion.

Use the relative Künneth theorem for $(X,*)\times(X,*)=(X\times X,X\vee X)$ over the chapter's coefficient PID. A tensor summand in degree $j$ requires indices $p+q=j$ with both at least $n$, and a Tor summand requires $p+q=j-1$ with both at least $n$. Hence the relative homology is zero for $j<2n$. The cohomology universal coefficient sequence then gives $H^r(X\times X,X\vee X)=0$ for $r<2n$, since both homology groups in degrees $r$ and $r-1$ vanish. Its image under the diagonal after forgetting relativity is $\Delta^r(X)$, so this image vanishes. As each cup product of reduced classes is the diagonal pullback of a relative cross product, $D^r(X)\subset\Delta^r(X)$ and also vanishes.
