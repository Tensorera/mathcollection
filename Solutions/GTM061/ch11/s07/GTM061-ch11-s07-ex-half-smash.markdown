# Chapter XI, §7, homology equivalence of g

**Label:** Chapter XI, §7, homology equivalence of g

[Source](../../../../ConvertedLatex%28EN%29/GTM061/chapters/ch11-s06-ss07-proof-of-the-hilton-milnor-theorem.tex#L180)

**Status:** Solved

Put $A=\Sigma Y$ and $D=(A\times W)/(\{*\}\times W)$. The inclusion $i:A\to D$ at the base point of $W$ is a cofibration with quotient $A\wedge W$. Its retraction is $f_1'$ and the quotient map is $f_2'$. Thus the reduced homology sequence splits into short exact sequences
$$0\to\widetilde H_k(A)\xrightarrow{i_*}\widetilde H_k(D)\xrightarrow{f'_{2*}}\widetilde H_k(A\wedge W)\to0.$$
In particular $(f'_{1*},f'_{2*})$ is an isomorphism in every degree.

The space $D$ is a suspension since it is $\Sigma(Y\wedge W_+)$, with a disjoint base point added to $W$. The addition of maps used in the definition of $g$ is therefore induced by suspension pinching. On reduced homology this gives the sum of the two maps into the wedge summands, which is exactly the ordered pair just proved invertible. Both source and target are simply connected suspensions of connected spaces. The homology Whitehead theorem proves that $g$ is a weak homotopy equivalence.
