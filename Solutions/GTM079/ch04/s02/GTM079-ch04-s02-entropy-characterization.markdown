# Theorem 4.1

**Label:** Theorem 4.1

**Status:** Partial

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s02-entropy-of-a-partition.tex#L22-L44) · [Conditional experiment formula](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s02-entropy-of-a-partition.tex#L6-L16)

**Source defect.** Line 22 gives an unspecified finite-looking upper index $r$, while lines 26–30 quantify over every positive integer. Lines 35 and 39 are garbled. In particular the displayed minus sign conflicts with the additive explanation of property (v) at line 42. The displayed constant $1/2$ is not accompanied by a recoverable argument or quantifier. A literal universal equation $H(p)=1/2$ would contradict (i). The exact missing axioms cannot be recovered from the displayed statement.

Here is a conditional derivation for the usual all-finite-vectors characterization. Assume (i)–(iv), the additive chain rule $H(\xi\vee\eta)=H(\xi)+H(\eta\mid\xi)$ explained on line 42, and invariance on adding zero-probability entries. The latter is the usual expansibility condition and is stated explicitly here because the damaged display does not establish its intended wording.

Let $L(n)=H(1/n,\ldots,1/n)$. Two independent uniform experiments of sizes $m,n$ give $L(mn)=L(m)+L(n)$ by the chain rule. Expansibility and maximality imply $L(n)\le L(n+1)$. Also $L(1)=0$ and $L(2)>0$. For $n\ge2$ and $r\ge1$ choose $s=\lfloor r\log n/\log2\rfloor$. Then $2^s\le n^r<2^{s+1}$, so $sL(2)\le rL(n)\le(s+1)L(2)$. Dividing by $r$ and taking the limit gives $L(n)=\lambda\log n$ with $\lambda=L(2)/\log2>0$.

For rational probabilities $p_i=n_i/N$, take a uniform experiment with $N$ outcomes and first record the group containing the outcome, using groups of sizes $n_i$. Given the group, its outcomes are uniform. The chain rule gives $L(N)=H(p)+\sum_{i:n_i>0}p_iL(n_i)$. Substitution gives $H(p)=-\lambda\sum_i p_i\log p_i$. Rational vectors are dense in every simplex, so continuity extends the formula to all finite probability vectors.

Conversely this formula is continuous, symmetric and nonnegative, and it vanishes exactly for point masses. Strict convexity of $t\log t$ gives the uniform maximum. The identity $\log(p_iq_{j\mid i})=\log p_i+\log q_{j\mid i}$ on positive entries gives the additive chain rule after summation. Zero entries contribute zero. Thus the conditional theorem is established, while the exact damaged normalization remains unresolved.
