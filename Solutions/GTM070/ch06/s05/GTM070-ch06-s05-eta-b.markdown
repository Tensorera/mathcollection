# §5. Verification of η, (b)

**Label:** §5. Verification of η, (b)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch06-s05-proof-of-the-eilenberg-zilber-theorem.tex#L75-L94)

**Source defect.** With the stated signature of the concatenated increasing lists $HK$, the assertion fails. For $X=Y=I$, let $S(s,t)=s$ and $T(s,t)=t$. Only $K=\{1\}$ and $H=\{2\}$ survives normalization, and the printed sign gives $-\iota_1\otimes\iota_1$. In dimension one both signs are positive, so the image of the boundary is $\partial(\iota_1\otimes\iota_1)$, whereas the boundary of the image is its negative. This boundary is nonzero.

The chain-map formula uses instead the signature of $KH$, equivalently the printed signature multiplied by $(-1)^{|H||K|}$. Write $P=K$ for the first factor's free coordinates and $Q=H$ for the second's. Use the sign $s(P,Q)=(-1)^{\#\{(p,q):p\in P,q\in Q,p>q\}}$.

Fix a coordinate $r$ and partition the other coordinates into $P_0,Q_0$. Put $a=\#\{p\in P_0:p<r\}$, $b=\#\{q\in Q_0:q<r\}$ and $p=|P_0|$, so $a+b=r-1$. Let $s_0=s(P_0,Q_0)$. The partition placing $r$ in the first factor has sign $s_0(-1)^b$, and the sign of its boundary difference $B-A$ in that factor is $(-1)^a$. Its total sign is $s_0(-1)^{r-1}$. Placing $r$ in the second factor has sign $s_0(-1)^{p-a}$, and the second-factor differential contributes $(-1)^{p+b}$, again giving $s_0(-1)^{r-1}$.

The two differences therefore combine as $(S_1\otimes T_1-S_0\otimes T_1)+(S_0\otimes T_1-S_0\otimes T_0)$, where subscripts specify the fixed value of coordinate $r$ and the remaining restrictions are unchanged. The middle terms cancel. The survivors are exactly the corrected formula on the two original faces with their cubical boundary sign. Summing proves the chain-map identity for the corrected convention and the counterexample settles the printed version.
