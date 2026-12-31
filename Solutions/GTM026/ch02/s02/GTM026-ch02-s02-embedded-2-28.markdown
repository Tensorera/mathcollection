# Chapter 2, Section 2, 2.28 Example (J. R. Isbell).

**Label:** 2.28 Example (J. R. Isbell).

[Source, line 339](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch02-s02-free-objects.tex#L339)

**Status:** Solved

For $U(G)=\prod_\alpha\operatorname{Hom}(S_\alpha,G)$, each coordinate with $\alpha>|G|$ is forced to be the trivial homomorphism, since a nontrivial homomorphism from a simple group is injective. Thus the class-indexed notation can be implemented by the set of coordinates $\alpha\le|G|$ with the unique trivial tail understood.

For a small family $G_i$, a homomorphism $S_\alpha\to\prod_iG_i$ is uniquely a tuple of homomorphisms to the $G_i$. Applying this in every coordinate gives a bijection $U(\prod_iG_i)\to\prod_iU(G_i)$ induced by the projections. Conversely a tuple of families determines at each $\alpha$ the unique homomorphism with those coordinates. This also proves preservation of the empty product.

For parallel $f,g:G\to H$ let $e:E\hookrightarrow G$ be their equalizer. A family $(p_\alpha)$ belongs to the equalizer of $Uf,Ug$ exactly when $fp_\alpha=gp_\alpha$ for every $\alpha$. Each $p_\alpha$ then factors uniquely through $e$, and the factors give a unique element of $U(E)$. This is the equalizer property. Hence $U$ preserves products and equalizers and therefore all small limits.
