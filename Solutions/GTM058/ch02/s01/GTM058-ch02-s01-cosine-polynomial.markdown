# Chapter II, §1, embedded exercise on the cosine polynomial

**Label:** Chapter II, §1, embedded exercise on the cosine polynomial

[Source](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch02-s01-a-formula-for-zeta-2k.tex#L82) · [Lemma](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch02-s01-a-formula-for-zeta-2k.tex#L60)

**Status:** Solved

Put $n=2k+1$. Taking the real part of $(\cos x+i\sin x)^n$ leaves only powers $(i\sin x)^{2j}$. The remaining power of cosine is $2(k-j)+1$, so one factor $\cos x$ can be taken out and the rest equals $(1-\sin^2 x)^{k-j}$. Consequently $\cos(nx)=\cos x\,Q_{2k}(\sin x)$ with

```math
Q_{2k}(T)=\sum_{j=0}^k(-1)^j\binom{2k+1}{2j}T^{2j}(1-T^2)^{k-j}.
```

Every summand has integer coefficients and degree at most $2k$. No division by $\cos x$ was used, so the identity includes its zeros.
