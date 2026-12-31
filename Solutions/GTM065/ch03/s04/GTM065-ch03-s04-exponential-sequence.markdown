# Chapter III, §4 — exponential sequence and Bockstein cocycle

**Label:** Chapter III, §4 — exponential sequence and Bockstein cocycle

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch03-s04-complex-line-bundles.tex#L158) · [Logarithmic lifts](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch03-s04-complex-line-bundles.tex#L215)

The exponential here is $u\mapsto e^{2\pi iu}$. Its kernel consists of locally constant integer-valued functions. Every nonvanishing holomorphic function has a holomorphic logarithm near each point, proving surjectivity on stalks. This gives the short exact sequence with kernel $\mathbf Z$.

Refine to trivializing sets whose nonempty finite intersections are contractible. For each transition choose $\sigma_{\alpha\beta}=(2\pi i)^{-1}\log g_{\alpha\beta}$. The alternating difference $n_{\alpha\beta\gamma}=\sigma_{\beta\gamma}-\sigma_{\alpha\gamma}+\sigma_{\alpha\beta}$ has exponential one by the cocycle identity, hence is integer-valued. It satisfies $\delta n=0$ because $\delta^2=0$. Replacing the logarithms changes $n$ by an integer coboundary. Replacing $g$ by a cohomologous cocycle allows changing $\sigma$ by a coboundary of local logarithms plus an integer cochain, again leaving $[n]$ unchanged. Lifting and taking the coboundary is precisely the construction of the connecting map, so $[n]$ represents the Bockstein image.
