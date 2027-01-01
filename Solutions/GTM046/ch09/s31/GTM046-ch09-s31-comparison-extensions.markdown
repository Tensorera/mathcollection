# The reader may proceed in a similar fashion and obtain or extend other results of the case of independence.

**Label:** The reader may proceed in a similar fashion and obtain or extend other results of the case of independence.

[Source](../../../../ConvertedLatex%28EN%29/GTM046/chapters/ch09-s31-central-asymptotic-problem.tex#L245-L276)

**Status:** Solved

Here are two extensions using the indicated comparison method. Write $F_{nk}$ for the past before term $k$, $f_{nk}(u)=E(e^{iuX_{nk}}\mid F_{nk})$, and let $g_{nk}$ be deterministic characteristic functions. Successively replacing the last remaining random factor by its conditional expectation shows that the absolute difference between the row-sum characteristic function and $\prod_k g_{nk}(u)$ is at most $\sum_k E|f_{nk}(u)-g_{nk}(u)|$. All the other factors in each telescoping term have modulus at most one.

For adapted indicators put $q_{nk}=E(X_{nk}\mid F_{nk})$. If deterministic probabilities $p_{nk}$ satisfy $\sum E|q_{nk}-p_{nk}|\to0$, $\max p_{nk}\to0$ and $\sum p_{nk}\to\lambda$, choose $g_{nk}=1+p_{nk}(e^{iu}-1)$. The error is bounded by twice the first sum. Expanding the logarithm of the product with error $O(\sum p_{nk}^2)$ gives the Poisson limit of mean $\lambda$.

For a deterministic limit $a$, choose predictable means $m_{nk}$ with $\sum m_{nk}\to a$ in probability and $\sum E(X_{nk}-m_{nk})^2\to0$, where $m_{nk}=E(X_{nk}\mid F_{nk})$. Apply the comparison to the centered terms with $g_{nk}=1$. The inequality $|e^{iv}-1-iv|\le v^2/2$ bounds the error by $u^2\sum E(X_{nk}-m_{nk})^2/2$. The centered sums converge in probability to zero, and addition gives the stated limit.
