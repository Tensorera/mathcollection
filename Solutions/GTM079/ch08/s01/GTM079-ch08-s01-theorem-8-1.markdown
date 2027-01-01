# Theorem 8.1

**Label:** Theorem 8.1

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch08-s01-the-entropy-map.tex#L4-L65)

Let $\nu=p\mu+(1-p)m$ with $0<p<1$ and both component probabilities invariant. For a finite partition $\xi$, introduce a binary random variable $Z$ selecting the component with probabilities $p,1-p$ and then record the atom of $\xi$ containing the sampled point. The entropy of the recorded atom is $H_\nu(\xi)$, and its entropy conditional on $Z$ is $pH_\mu(\xi)+(1-p)H_m(\xi)$. Conditioning reduces entropy and the joint entropy also includes the binary entropy $H_2(p)$. Thus

$pH_\mu(\xi)+(1-p)H_m(\xi)\le H_\nu(\xi)\le pH_\mu(\xi)+(1-p)H_m(\xi)+H_2(p)$.

Apply both bounds to $\xi=\bigvee_{i=0}^{n-1}T^{-i}\eta$. Divide by $n$ and let $n$ tend to infinity. The additive binary term disappears, so $h_\nu(T,\eta)=ph_\mu(T,\eta)+(1-p)h_m(T,\eta)$ for every finite $\eta$. Taking the supremum gives $h_\nu(T)\le ph_\mu(T)+(1-p)h_m(T)$.

For the reverse inequality choose finite partitions $\eta_1,\eta_2$ with rates approximating the respective suprema from below. Their common refinement $\eta_1\vee\eta_2$ has rate at least that of the selected partition for each component. The preceding equality thus bounds $h_\nu(T)$ below by $ph_\mu(T,\eta_1)+(1-p)h_m(T,\eta_2)$. Taking the two suprema separately gives the desired inequality, including an infinite component rate. The cases $p=0,1$ are immediate.

The concave function intended in line 18 is $-x\log x$. The positive-sign function printed there is convex.
