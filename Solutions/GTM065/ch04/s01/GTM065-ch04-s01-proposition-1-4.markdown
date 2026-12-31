# Proposition 1.4 (Rellich)

**Label:** Proposition 1.4 (Rellich)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s01-sobolev-spaces.tex#L137) · [Tail estimate](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s01-sobolev-spaces.tex#L170)

Let $w=(1+|\xi|^2)^{1/2}$. Choose $\varphi$ equal to one near the fixed compact support. From $\hat f_v=\hat\varphi*\hat f_v$, Cauchy–Schwarz bounds each derivative on $|\xi|\le R$ by $\|f_v\|_s\sup_{|\xi|\le R}\|w(\eta)^{-s}\partial^\alpha\hat\varphi(\xi-\eta)\|_{L^2_\eta}$. The supremum is finite by rapid decay. In particular the functions are uniformly bounded and equicontinuous on compact balls. A diagonal Arzelà–Ascoli extraction gives uniform convergence on every compact ball.

For $t<s$ fix $R$ and split the squared $H^t$ norm of $f_v-f_\mu$ into the ball and its complement. The exterior contribution is at most $(1+R^2)^{t-s}\|f_v-f_\mu\|_s^2\le4(1+R^2)^{t-s}$. First choose $R$ making this small, then use uniform convergence on that ball to make the interior integral small. The subsequence is Cauchy and hence converges in $H^t$.

The source's final bound $2\epsilon$ does not follow directly from two unit norm bounds for the squared difference. The uniform bound $4\epsilon$ suffices, or one may reduce the selected tail weight by a factor of two.
