# 15.3.6 (modifying α on E)

**Label:** 15.3.6 (modifying α on E)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s03-further-inequalities-involving-sidon-sets.tex#L203-L231)

**Source defect.** The proof establishes square summability of the coefficient difference but applies 15.3.1 without ensuring its support is Sidon. The assertion for unrestricted $E$ is false when $q>2$.

Indeed take $p=2$, $q=4$, $E=\mathbb Z$ and $\alpha\equiv\infty$. Then $T_\alpha=0$ and $S=\varnothing$ is Sidon. Let $D$ be an infinite Sidon set and $\alpha':\mathbb Z\to D$ a bijection. All three stated conditions hold, with multiplicity one. Choose $h\in L^2\setminus L^4$, for example $|x|^{-1/3}$ near zero and bounded elsewhere. Define $a(\alpha'(n))=\widehat h(n)$ and zero outside $D$. This is square summable, so some $f\in L^2$ has transform $a$. Then $T_{\alpha'}f=h$ by uniqueness, contradicting the claimed class $(2,4)$.

For the valid part put $D=\alpha'(E)\cap\mathbb Z$. The multiplicity bound gives $\sum_{n\in E}|\widehat f(\alpha'(n))|^2\leq B\sum_{m\in D}|\widehat f(m)|^2<\infty$ by 15.3.3 and its first remark. Similarly the old coefficients on $E$ are square summable by restriction of $T_\alpha f\in L^q$ to the Sidon set $S$. Riesz–Fischer therefore produces $h\in L^2$ with the coefficient difference, which vanishes off $E$. Consequently $T_{\alpha'}f=T_\alpha f+h$. This proves the original conclusion whenever $1<q\leq2$. For larger finite $q$ it proves the conclusion if $E$ is also assumed Sidon, since then 15.3.1 applies to $h$. It suffices more generally that the support of the difference lie in a $\Lambda(q)$ set.
