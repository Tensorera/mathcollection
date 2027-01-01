# Theorem 4.1

**Label:** Theorem 4.1

**Status:** Partial

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s02-entropy-of-a-partition.tex#L22-L44) · [Conditional experiment formula](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s02-entropy-of-a-partition.tex#L6-L16)

**What the source establishes.** Physical PDF page 83 gives (i)–(iv). The upper limit on the union is indistinct, but (ii)–(iv) each require the restriction to every $\Delta_k$, $k\ge1$. On page 84, (vi) shows a trailing zero on the left and another $H$ on the right. The earlier OCR reading $1/2$ has no support as a normalization. Some arguments are lost. In (v) the sign looks like a minus, while the paragraph below explicitly says “plus.” The conditional separators are unclear. Thus the following two readings must be distinguished.

**Subtraction.** If (v) means $H(\xi\vee\eta)=H(\xi)-H(\eta/\xi)$ with the conditional experiment described before (*), take $\xi$ trivial and $\eta$ a fair binary experiment. The join is $\eta$ and conditioning on the sole outcome leaves its law unchanged. By (i), $H(\eta)=-H(\eta)$ although $H(\eta)>0$. No such function exists, irrespective of (vi). The implication would be vacuous.

Even adding $H(p,0)=H(p)$ to (i)–(iv) without (v) would be insufficient. The function $1-\sum_i p_i^2$ is continuous, symmetric and unchanged by zero padding. It equals $\sum_i p_i(1-p_i)$, nonnegative and zero exactly at point masses, and is maximal at uniformity by Cauchy–Schwarz. Its uniform values are bounded, unlike $\lambda\log k$ for $\lambda>0$.

**Addition.** We prove the characterization using just (i)–(iv) and the additive rule described at line 42 for arbitrary finite experiments. Precisely, take any positive $k\times l$ probability table $(a_{ij})$, row sums $p_i$, and conditional rows $q_i=(a_{ij}/p_i)_{j=1}^l$. On the finite space of cells with these masses, let $\xi$ record the row and $\eta$ the column. Their join records the cell. Using the full conditional vector in lines 6–10 with the experiments interchanged, the rule is
$$
H((a_{ij})_{i,j})=H(p)+\sum_i p_i H(q_i).
$$
Here the cells are listed row by row. This formulation requires no assumption about conditioning on null events. Indeed, replace a nonnegative table by its mixture with weight $\varepsilon$ of the uniform table and let $\varepsilon\downarrow0$. By (ii) the joint and marginal terms converge, as do the conditional terms for positive limiting row sums. For a vanishing row sum the product tends to zero by (i) and the finite upper bound in (iv) on $\Delta_l$. Hence we may omit such rows from the sum.

**Zero padding.** On a $k\times l$ grid put probabilities $p_i$ in column one and zeros elsewhere. Take rows first and columns second. Every positive row has deterministic conditional law, so (i) and additivity give $H(p,0,\ldots,0)=H(p)$ at length $kl$, using symmetry. All grid cells are nonempty as sets, even those of measure zero. Padding both $p$ and $(p,0)$ this way to length $k(k+1)$ gives identical vectors up to permutation. Hence adding one zero preserves $H$, and iteration handles any number.

**Uniform laws.** Let $L(n)=H(1/n,\ldots,1/n)$. Two independent uniform experiments of sizes $m,n$ give $L(mn)=L(m)+L(n)$ by the chain rule. Expansibility and maximality imply $L(n)\le L(n+1)$. Also $L(1)=0$ and $L(2)>0$. For $n\ge2$ and $r\ge1$ choose $s=\lfloor r\log n/\log2\rfloor$. Then $2^s\le n^r<2^{s+1}$, so $sL(2)\le rL(n)\le(s+1)L(2)$. Dividing by $r$ and taking the limit gives $L(n)=\lambda\log n$ with $\lambda=L(2)/\log2>0$.

**General laws.** For rational probabilities $p_i=n_i/N$, take a uniform experiment with $N$ outcomes and first record the group containing the outcome, using groups of sizes $n_i$. For clarity, use $k$ rows and $N$ columns, with $n_i$ cells of mass $1/N$ in row $i$ and all other cells null. The joint vector reduces to the uniform $N$-vector by deleting zeros. Each positive row similarly reduces to a uniform $n_i$-vector. The chain rule gives $L(N)=H(p)+\sum_{i:n_i>0}p_iL(n_i)$. Substitution gives $H(p)=-\lambda\sum_i p_i\log p_i$. Here $0\log 0=0$. Rounding the first $k-1$ entries down to multiples of $1/N$ and assigning the remainder to the last gives rational laws converging to any given law. By (ii) and $\lim_{t\downarrow0}t\log t=0$, the formula follows on every simplex.

**Converse.** For any $\lambda>0$ this formula is continuous, symmetric and unchanged by zero padding. Each summand $-\lambda t\log t$ is nonnegative on $[0,1]$ and vanishes precisely at $0,1$, giving (i). Jensen's inequality for the convex function $t\log t$ (second derivative $1/t>0$ in the interior, continuous extension at zero) with equal weights gives $\sum_i p_i\log p_i\ge k(1/k)\log(1/k)$, proving (iv). On positive cells expand $\log a_{ij}=\log p_i+\log q_{ij}$, where $q_{ij}$ is entry $j$ of $q_i$. Summing with weights $-\lambda a_{ij}$ gives the displayed additive rule since $\sum_j a_{ij}=p_i$. Zero cells contribute zero, so discarding empty intersections also leaves the identity unchanged.

Thus the additive characterization requires no reconstruction of (vi). The exact printed hypotheses remain uncertain, in particular the conflict over the sign in (v).
