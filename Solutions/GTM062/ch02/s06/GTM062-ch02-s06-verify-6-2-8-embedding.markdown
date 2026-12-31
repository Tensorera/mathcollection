# 6.2.8. Theorem (Kalužnin–Krasner). The embedding

**Label:** 6.2.8. Theorem (Kalužnin–Krasner). The embedding

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch02-s06-ss02-wreath-products.tex#L117) · [Definition of the map](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch02-s06-ss02-wreath-products.tex#L111)

**Status:** Solved

Let $q:G\to B=G/A$ be the quotient and write $s(b)=b\tau$, so $q(s(b))=b$. Set $f_g(b)=s(q(g)b)^{-1}g s(b)$. Applying $q$ gives $(q(g)b)^{-1}q(g)b=e$, so each $f_g$ takes values in $A$.

For $g,h\in G$ insert $s(q(h)b)s(q(h)b)^{-1}$ between $g$ and $h$ to obtain

```math
f_{gh}(b)=s(q(g)q(h)b)^{-1}g s(q(h)b)\,s(q(h)b)^{-1}h s(b)=f_g(q(h)b)f_h(b).
```

Thus $f_{gh}=f_g^{q(h)}f_h$, precisely the product required for $g\mapsto q(g)f_g$ to be a homomorphism under the extension law of §6.1. This calculation also confirms that the final factor in (8) must be $f'$.

If the image is trivial, $q(g)=e$ and $f_g(b)=s(b)^{-1}gs(b)=e$ for every $b$. Evaluating at any one $b$, for example $e$, forces $g=e$. Hence the map is a monomorphism. No normalization of the section at $e$ was needed.
