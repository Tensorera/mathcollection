# 16.5.3(1) (the converse Hölder step)

**Label:** 16.5.3(1) (the converse Hölder step)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s05-a-theorem-of-kaczmarz-stein.tex#L76)

Let $S=\sum_k(T_{b_k}\Phi-T_{a_k}\Phi)\in L^{p'}$. Then $(S*f)(0)=\int S(-y)f(y)\,dm(y)$. If $S\ne0$, choose

$$f(y)=\frac{\overline{S(-y)}|S(-y)|^{p'-2}}{\|S\|_{p'}^{p'-1}},$$

with value zero where $S(-y)=0$. Because $(p'-1)p=p'$, this function has $L^p$ norm one and the pairing equals $\|S\|_{p'}$. Substitution into the preceding estimate proves $\|S\|_{p'}\leq2\pi\|\phi\|_{p,p}$. The claim is immediate when $S=0$. Taking the supremum over interval families proves the variation condition.
