# Theorem 4.14

**Label:** Theorem 4.14

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s05-properties-of-h-t-a-and-h-t.tex#L150-L162) · [Theorem 4.7](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s04-remarks.tex#L10-L24)

**Source defect.** Both joins in the statement on line 153 repeat $T^{-1}\mathcal A$ independently of $i$. The proof's line 159 instead uses $T^{-i}\mathcal A$. These give different statements.

For the indexed future supported by the proof, put $\mathcal F_j=\bigvee_{i=1}^jT^{-i}\mathcal A$ and $\mathcal F_\infty=\bigvee_{i\ge1}T^{-i}\mathcal A$. For finite $\mathcal A$ and measure-preserving $T$, set $C_n=\bigvee_{i=0}^{n-1}T^{-i}\mathcal A$ for $n\ge1$. Then $T^{-1}C_n=\mathcal F_n$ and $C_{n+1}=\mathcal F_n\vee\mathcal A$. By Theorem 4.3(ii),(x),
$H(C_{n+1})-H(C_n)=H(\mathcal A\mid\mathcal F_n)$, since inverse images preserve atom probabilities even for noninvertible $T$. Summing from $C_1=\mathcal A$ gives

```math
H\left(\bigvee_{i=0}^{n-1}T^{-i}\mathcal A\right)=H(\mathcal A)+\sum_{j=1}^{n-1}H(\mathcal A\mid\mathcal F_j).
```

The finite algebras $\mathcal F_j$ increase to their generated $\sigma$-algebra $\mathcal F_\infty$, so by Theorem 4.3(v) the conditional entropies decrease and are bounded below by zero. Theorem 4.7 identifies their limit with $H(\mathcal A\mid\mathcal F_\infty)$. Divide the identity by $n$ and use convergence of the Cesàro means to obtain $h(T,\mathcal A)=H(\mathcal A\mid\mathcal F_\infty)$.

For a counterexample to the literal line 153, take the four-point space $\{0,1\}^2$ with uniform probability, let $T(x,y)=(y,x)$, and let $\mathcal A$ record the first bit. Since $T^2=I$, every block entropy is at most $\log4$, giving rate zero. But $T^{-1}\mathcal A$ records the independent second bit, so $H(\mathcal A\mid T^{-1}\mathcal A)=\log2$. Repeated joining of this same algebra leaves it unchanged. Thus the printed equality is false, while the indexed version follows completely.
