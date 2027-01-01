# Lemma 3.3

**Label:** Lemma 3.3

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch03-s02-discrete-spectrum.tex#L36-L48)

Partially order the pairs $(L,p)$ with $K\subseteq L\subseteq H$ and $p:L\to K$ a homomorphism fixing $K$, by extension. The identity on $K$ supplies one pair. For any chain, the union of its domains is a subgroup since every finite choice of elements is contained in a common domain. The maps agree on overlaps and their union is a homomorphism fixing $K$. Zorn's lemma therefore gives a maximal pair $(L,p)$.

Suppose $g\in H\setminus L$ and put $M=\langle L,g\rangle$. The integers $j$ for which $g^j\in L$ form a subgroup of $\mathbb Z$.

**Case 1.** If this subgroup is zero, every element has a unique expression $g^ia$ with $i\in\mathbb Z$, $a\in L$. Equality of two expressions would put $g^{i-j}$ in $L$, forcing equal exponents and then equal coefficients. Set $\psi(g^ia)=p(a)$. Commutativity gives $\psi((g^ia)(g^jb))=p(ab)=p(a)p(b)$. This extends $p$ and fixes $K$.

**Case 2.** Otherwise the subgroup is $n\mathbb Z$ for its least positive member $n$. Choose $u\in K$ with $u^n=p(g^n)$ by divisibility. Define $\psi(g^ia)=u^ip(a)$ for arbitrary integral exponents. If $g^ia=g^jb$, then $i-j=qn$ and $b=g^{qn}a$, so $u^jp(b)=u^{j+qn}p(a)=u^ip(a)$. Thus the rule is well-defined. Commutativity gives multiplicativity directly, and taking $i=0$ shows it extends $p$ and fixes $K$.

Both cases give a strict extension, contradicting maximality. Hence $L=H$ and $p$ is the desired retraction. The phrase 'no power' in Case 1 means no nonzero power, since the zeroth power is always in $L$.
