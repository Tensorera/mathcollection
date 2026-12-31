# Remarks after Definition 4.10 (1)

**Label:** Remarks after Definition 4.10 (1)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s04-entropy-of-a-measure-preserving-transformation.tex#L36)

Every finite-partition entropy rate is nonnegative, hence their supremum is nonnegative. To realize infinite entropy, use the two-sided shift on $[0,1]^{\mathbb Z}$ with the product of Lebesgue probabilities. It preserves product measure because shifting finite-coordinate restrictions leaves their product probabilities unchanged.

For each integer $r\ge2$, partition according to which of $r$ equal-length intervals contains coordinate zero, placing the endpoint $1$ in the final interval. The first $n$ iterates of this partition inspect distinct independent coordinates. Their join has $r^n$ equiprobable atoms, so its entropy is $n\log r$ and the rate is $\log r$. Therefore $h(T)\ge\log r$ for every $r$, forcing $h(T)=+\infty$.
