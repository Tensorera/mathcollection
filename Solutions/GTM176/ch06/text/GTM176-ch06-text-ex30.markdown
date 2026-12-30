# GTM176 · Exercise 6.30

- **Statement:** [ch06-s08-distance-functions.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch06-s08-distance-functions.tex)
- **Status:** Solved
- **Statement issue:** $S$ is nonempty

$d_g(x,S)=\inf_{s\in S}d_g(x,s)$.

**(a)** For $s\in S$: $d_g(x,S)\le d_g(x,s)\le d_g(x,y)+d_g(y,s)$. Take the infimum over $s$.

**(b)** By (a) and the same inequality with $x,y$ interchanged, $|d_g(x,S)-d_g(y,S)|\le d_g(x,y)$. So the function is Lipschitz with respect to $d_g$, hence continuous (Theorem 2.55). $\blacksquare$
