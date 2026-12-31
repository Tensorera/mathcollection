# GTM064 · Appendix A · A.4 (upper envelope)

- **Label:** A.4 (upper envelope)
- **Statement:** [§A.4, line 6](../../../../ConvertedLatex%28EN%29/GTM064/chapters/ch11-s04-a-4-lower-semicontinuous-functions.tex#L6)
- **Status:** Solved

Let $g(x)=\sup_{i\in I}f_i(x)$ for a nonempty family of lower semicontinuous functions. For every real $a$,

$$\{x:g(x)>a\}=\bigcup_{i\in I}\{x:f_i(x)>a\}.$$

Indeed if all the values are at most $a$, so is their supremum, and any value greater than $a$ implies the same strict inequality for the supremum. Each set on the right is open, and arbitrary unions of open sets are open. This proves lower semicontinuity even where $g$ is infinite. For an empty family the usual supremum is $-\infty$, outside the stated codomain. If that codomain is enlarged to include it, the same argument gives the empty open superlevel sets.
