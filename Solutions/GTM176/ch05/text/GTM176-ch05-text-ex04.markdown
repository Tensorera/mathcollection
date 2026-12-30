# GTM176 · Exercise 5.4

- **Statement:** [ch05-s01-the-tangential-connection-revisited.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch05-s01-the-tangential-connection-revisited.tex)
- **Status:** Solved

Let $M\subseteq\mathbb R^{r,s}$ be as in Proposition 5.3. Since the induced metric on $M$ is nondegenerate, $T_p\mathbb R^{r,s}=T_pM\oplus N_pM$ (Lemma 2.60), so the tangential projection $\pi^\top$ is defined, and as in Proposition 5.1

```math
D_t^\top\gamma'(t)=\pi^\top(\overline D_t\gamma'(t))=\pi^\top(\gamma''(t)),
```

where $\overline D_t\gamma'=\gamma''$ because the Euclidean connection has zero coefficients in standard coordinates. (The proof of Proposition 5.1 uses only the decomposition $T\mathbb R^{r,s}=TM\oplus NM$ and an adapted frame, which exists by Proposition 2.72.) So $\gamma$ is a geodesic if and only if $\pi^\top(\gamma''(t))=0$ for all $t$, i.e. $\gamma''(t)\in N_{\gamma(t)}M=(T_{\gamma(t)}M)^\perp$. $\blacksquare$
