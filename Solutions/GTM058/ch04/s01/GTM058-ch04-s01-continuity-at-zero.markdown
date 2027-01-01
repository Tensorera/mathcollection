# Chapter IV, §1, embedded verification of continuity at zero in Lemma 2

**Label:** Chapter IV, §1, embedded verification of continuity at zero in Lemma 2

[Source](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch04-s01-elementary-functions.tex#L72)

**Status:** Solved

Let $f(X)=\sum_{n\ge0}a_nX^n$ converge on the stated disc $D$ centered at zero. If $D=\{0\}$ there is nothing to prove. Otherwise choose a nonzero $y\in D$. Since $|a_ny^n|_p\to0$, the number $B=\sup_{n\ge1}|a_ny^n|_p$ is finite.

For $x\in D$ with $|x|_p\le|y|_p$, every $n\ge1$ satisfies $|a_nx^n|_p\le B(|x|_p/|y|_p)^n\le B|x|_p/|y|_p$. Taking the strong triangle inequality on partial sums and passing to the limit gives $|f(x)-f(0)|_p\le B|x|_p/|y|_p$. This tends to zero as $x\to0$, proving continuity there, including the constant-function case $B=0$.
