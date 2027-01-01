# Definition 16.45 and Lemma 16.46 — Total multiplication and its zero law

**Label:** Definition 16.45. and Lemma 16.46.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch16-s16-some-undecidable-theories.tex#L556) · [Zero law](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch16-s16-some-undecidable-theories.tex#L569)

**Status:** Solved

If a witness for $\pi(x,y,z)$ exists, its output $z$ is unique by 16.42. Otherwise the three default cases are mutually exclusive and exhaustive. When $\Omega x$ the output is $\{1\}$. When $\neg\Omega x$ it is $0$ for $y=0$ and $\{1\}$ for $y\ne0$. All these outputs are already defined objects. Thus the new binary operation exists uniquely at every input pair, justifying the definitional expansion.

For $y=0$, if $\Omega x$ then 16.41 gives $\pi(x,0,0)$, so the multiplication output is zero. If $\neg\Omega x$, no multiplication graph can satisfy the first conjunct of 16.40, and the last default clause again gives zero. Hence $x\cdot0=0$ for every $x$.
