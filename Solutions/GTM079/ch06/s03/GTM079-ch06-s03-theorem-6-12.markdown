# Theorem 6.12

**Label:** Theorem 6.12

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch06-s03-interpretation-of-ergodicity-and-mixing.tex#L68-L102)

For $m\in M(X)$ with $m\ll\mu$, write $g=dm/d\mu$. Then $g\ge0$, $\int g\,d\mu=1$, and Lemma 6.6 gives $\int f\,d(\widetilde T^jm)=\int(f\circ T^j)g\,d\mu$ for every continuous $f$.

(i) If $\mu$ is ergodic, Lemma 6.11(i) applied to this equality gives convergence of integrals against $n^{-1}\sum_{j<n}\widetilde T^jm$ to $\int f\,d\mu$. This is precisely the required weak* convergence.

(ii) Under strong mixing use Lemma 6.11(ii) on the same equality without averaging. It gives $\widetilde T^nm\to\mu$.

(iii) Under weak mixing use Lemma 6.11(iii) with its common density-zero exceptional set $J$. It gives $\widetilde T^nm\to\mu$ as $n\to\infty$ outside $J$, simultaneously for every absolutely continuous probability.

For all three converses take $g\in L^1(\mu)$ nonnegative. If its integral is zero then it vanishes almost everywhere and the correlation assertion is automatic. Otherwise set $m(B)=\int_B g\,d\mu/\int g\,d\mu$. Apply the respective assumed convergence against each continuous $f$ and multiply by $\int g\,d\mu$. This recovers the corresponding assertion of Lemma 6.11 for nonnegative $g$. Subtraction of positive and negative parts and separation of real and imaginary parts yield all complex $g$. In (iii) the exceptional set is unchanged since the hypothesis uses a common $J$. Lemma 6.11 completes each converse.

In the source, $M(\Lambda)$ means $M(X)$, the letter $u$ in (iii) denotes $\mu$, and line 84 requires the Radon–Nikodym derivative $dm/d\mu$. The positivity condition in line 94 concerns $g$.
