# Theorem 28.6, assertion (1) — Adding a fresh witness

**Label:** (1)

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch28-saturated-structures.tex#L97)

**Status:** Solved

For the consistency-family argument include the fixed background theory in the consistency test. Thus suppose $\Delta$ is consistent over the background together with $\Theta$. The source needs this combined assumption unless $\Theta$ already contains the background. The support of $\Theta$ in $C$ has size below $n$, and $|B|<m\le n$, so their union leaves a fresh constant $c$ in a reserve of size $n$. For each finite $D\subseteq\Delta$ take a model of the background, $\Theta$ and $\exists v_0\bigwedge D$. Reinterpret $c$ by a witness. Freshness ensures all previous requirements still hold and the new instances $\varphi(c)$ for $\varphi\in D$ hold. Compactness proves consistency of the entire extension. Its support is contained in the old support together with $B\cup\{c\}$, still of size below $n$.

Without the combined assumption the printed implication can fail. For example let the background assert $\forall x\,R(x)$, take $\Theta$ empty, and consider a type consistent with $\Theta$ containing $\neg R(v_0)$. Such an example is excluded here when the type is already over that same background, but interactions with extra constraints in $\Theta$ still require joint consistency. In the actual construction one can retain $\Gamma'$ in every condition.
