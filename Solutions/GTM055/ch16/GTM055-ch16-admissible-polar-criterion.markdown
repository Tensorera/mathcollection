# Chapter 16 · If ⟨E, F⟩ is a dual pair and C is an arbitrary nonempty collection of weakly bounded subsets of E

**Label:** If ⟨E, F⟩ is a dual pair and C is an arbitrary nonempty collection of weakly bounded subsets of E

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex05-problems.tex#L690)

**Status:** Solved

Let $\mathcal C'$ consist of all finite nonempty unions of nonzero scalar multiples of members of $\mathcal C$. These sets remain weakly bounded and satisfy (i) and (ii). Their pseudonorms are finite maxima of positive scalar multiples of the original pseudonorms, so the induced topology is unchanged. The scaling and union argument of Proposition 16.19 shows that their polars form a zero-neighborhood base without needing (iii).

For this base, evaluation at $x$ is continuous exactly when some $M^0$ lies in $\{y:|\langle x,y\rangle|\leq1\}$, equivalently $x\in{}^0(M^0)$. The forward implication uses a base member inside the open unit strip. The reverse follows by scaling the neighborhood. Therefore all evaluations are continuous exactly when the bipolars cover $E$.

Condition (iii) implies this covering property. Indeed, write $x=\sum_{i=1}^na_ix_i$ with $x_i\in M_i\in\mathcal C'$, omit zero terms and choose $N\in\mathcal C'$ containing all $na_iM_i$. Then $x$ is an average of elements of $N$, so $x\in{}^0(N^0)$.

The converse for a fixed collection in the printed text is false. Take $E=F=\ell_2$ with the bilinear coefficient pairing, and take $\mathcal C'$ to consist of the sets $r(B_{\ell_2}\cap c_{00})$ for all $r>0$. They satisfy (i) and (ii). Their span is only $c_{00}$, but their bipolars are $rB_{\ell_2}$ by density of finite truncations and the dual norm formula. These cover $E$.

The final criterion for the topology is nevertheless correct. If all evaluations are continuous, replace $\mathcal C'$ by the collection of its bipolars. These are weakly bounded and give the same pseudonorms by Example U. Inclusion and nonzero scaling preserve the bipolar construction, so (i) and (ii) persist. The covering property gives (iii). The new collection is admissible. Conversely Proposition 16.19 proves continuity of all evaluations for every admissible polar topology.
