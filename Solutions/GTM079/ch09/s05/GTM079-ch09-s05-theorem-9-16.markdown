# Theorem 9.16

**Label:** Theorem 9.16

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch09-s06-remarks.tex#L100-L132)

The converted probability formula is malformed. The normalized probabilities required by Lemma 9.9 and the subsequent proof are $q_i=e^{a_i}/Z$, where $Z=\sum_{j=0}^{k-1}e^{a_j}$.

Let $\xi$ be the coordinate-zero partition. Section 9.1 gives $P(T,f)=\log Z$. For any invariant probability $\mu$, put $p_i=\mu\{x_0=i\}$. The generator formula and entropy subadditivity give $h_\mu(T)\leq H(p)$. Hence

$$h_\mu(T)+\int f\,d\mu\leq H(p)+\sum_i p_i a_i\leq\log Z,$$

where the last inequality is Lemma 9.9. The Bernoulli product law with probabilities $q_i$ has entropy $H(q)$ and attains both equalities, so it is an equilibrium state.

Conversely equality forces $p_i=q_i$ for every $i$ and $h_\mu(T)=H(p)$. The normalized block entropies satisfy $h_\mu(T)=\inf_n H_\mu(\xi^n)/n$ and $H_\mu(\xi^n)\leq nH(p)$. Thus equality holds for every block length. Equality in entropy subadditivity forces the coordinate variables in each consecutive block to be independent. By stationarity and marginalization, every finite coordinate family has product law with marginal $q$. Cylinders determine the probability, proving uniqueness.
