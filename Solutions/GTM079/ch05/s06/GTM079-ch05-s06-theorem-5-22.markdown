# Theorem 5.22

**Label:** Theorem 5.22

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch05-s06-expansive-homeomorphisms.tex#L62-L76)

Suppose $c>0$ is expansive. By compactness finitely many open balls of radius $c/2$ cover $X$. The closure of each ball has diameter at most $c$. If $x,y$ have their $n$th images in the closure of the same selected ball for every integer $n$, then $d(T^nx,T^ny)\le c$ for all $n$, so $x=y$. The cover is a generator.

A generator is a weak generator because each open member is contained in its closure. Conversely suppose $\alpha$ is a weak generator and let $L>0$ be a Lebesgue number. If $d(T^nx,T^ny)\le L/2$ for every integer $n$, the two images at each time lie in some common $A_n\in\alpha$. Both points then lie in $\bigcap_nT^{-n}A_n$, which has at most one point. Hence $L/2$ is expansive. This proves all three equivalences.
