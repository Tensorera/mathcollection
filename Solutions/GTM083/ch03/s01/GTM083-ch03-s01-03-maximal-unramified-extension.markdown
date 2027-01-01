# 3.3

**Label:** 3.3

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch03-s01-ex01-exercises.tex#L19)

## Solution

Let $X_p$ be the image of $X$ under projection to its $p$-primary modulus component. Set $Y=\prod_p X_p$, a finite product after omitting trivial factors. It contains $X$. The field of $Y$ is the answer when ramification at infinity is allowed.

Indeed, by Kronecker–Weber any finite candidate corresponds to a character group $Z\supseteq X$ in a common cyclotomic field. Inertia at $p$ in that ambient field is the local unit factor. Its image in the field of $Z$ has order $|Z_p|$, since the annihilator there is the common kernel of the restricted characters. Thus the relative ramification index is $|Z_p|/|X_p|$. It equals one precisely when $Z_p=X_p$, by inclusion. These equalities for every $p$ force $Z\subseteq Y$, and $Y$ itself satisfies them. This also bounds any infinite candidate by applying the argument to finite subextensions.

If $K$ is totally imaginary there are no real places to ramify, so the answer stays the same. If $K$ is real, complex conjugation must act trivially upstairs. Take the field of $Y^+=\{\chi\in Y:\chi(-1)=1\}$, the maximal real subfield. It contains $K$ and inherits finite unramifiedness, and every permissible character must belong to it.
