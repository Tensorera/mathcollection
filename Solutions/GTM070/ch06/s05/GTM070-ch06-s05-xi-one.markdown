# Lemma 5.3. Verification of ξ₁

**Label:** Lemma 5.3. Verification of ξ₁

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch06-s05-proof-of-the-eilenberg-zilber-theorem.tex#L320-L385)

Choose the universal model chain $e_1\in[C(I)\otimes C(I)]_1$ with boundary $1\otimes1-0\otimes0$, where $0,1$ denote the endpoint generators. For example take $e_1=0\otimes\iota_1+\iota_1\otimes1$. Define $\bar\xi_1(S,T)=(S_\#\otimes T_\#)e_1$ on the free group of paired 1-cubes.

(a) Applying $f_\#\otimes g_\#$ to this expression gives $((fS)_\#\otimes(gT)_\#)e_1=\bar\xi_1(fS,gT)$. This proves naturality.

(b) Taking the differential gives $S(1)\otimes T(1)-S(0)\otimes T(0)$, which is $\xi_0\partial(S,T)$. Let $\nu_1$ be the natural degreewise section from Lemma 5.2 and set $\xi_1=\bar\xi_1\nu_1$. The map is natural by composition. The preceding identity reads $\partial\bar\xi_1=\xi_0\partial\mu_1$ with normalized differential on the right. Therefore $\partial\xi_1=\xi_0\partial\mu_1\nu_1=\xi_0\partial$. No chain-map property of the section is needed.
