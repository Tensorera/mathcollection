# Proposition 4.4.

**Label:** Proposition 4.4.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch04-ss04-hom-and-duality.tex#L59-L73)

Write the given sequence as $0\to A\xrightarrow\varphi B\xrightarrow\psi C\to0$.

(i) implies (ii). Choose a section $s:C\to B$ of $\psi$. For every $D$, postcomposition by $s$ gives a section of postcomposition by $\psi$, since $\psi sf=f$ for every $f:D\to C$. Theorem 4.2 supplies exactness at the first two Hom groups. The section gives surjectivity and splitting at the last.

(i) implies (iii). Choose a retraction $\alpha:B\to A$ of $\varphi$. Precomposition by $\alpha$ sends $f:A\to D$ to $f\alpha$. Precomposing again by $\varphi$ gives $f\alpha\varphi=f$. Thus $\bar\varphi\bar\alpha=1$. Proposition 4.3 supplies the remaining exactness, proving the split Hom sequence.

(ii) implies (i). Theorem 4.2 gives exactness of $0\to A\to B\to C$. Taking $D=C$, surjectivity of the last Hom map lifts $1_C$ to $s:C\to B$ with $\psi s=1_C$. Thus $\psi$ is onto and the sequence splits.

(iii) implies (i). Proposition 4.3 gives exactness of $A\to B\to C\to0$. Taking $D=A$, lift $1_A$ to $\alpha:B\to A$ with $\alpha\varphi=1_A$. This proves injectivity of $\varphi$ and supplies the required splitting.
