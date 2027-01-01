# Theory of Types — Uncountable well-orders

**Label:** Theory of Types — well-order of type ≥ ω₁

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch30-s04-theory-of-types.tex#L74)

**Status:** Solved

Let $D$ assert strict linear order and put $W=D\land\forall P(\exists xP(x)\to\exists x(P(x)\land\forall y(P(y)\to x\le y)))$. Write $L(x)$ for being first and $H(x)$ for having an immediate predecessor. Define

$$B(f,a)=\forall x\forall y((x<a\land y<a\land f(x)=f(y))\to x=y)\land\forall z\exists x(x<a\land f(x)=z).$$

With $f$ an operation variable of type $(o,o)$, the desired sentence is

$$W\land\exists a(\neg L(a)\land\neg H(a)\land\forall x(x<a\to(L(x)\lor H(x)))\land\neg\exists f B(f,a)).$$

The source needs the extra condition $\neg L(a)$. Otherwise the first element itself satisfies the remaining requirements even in a nonempty finite order. In a well-order the first nonzero element without an immediate predecessor has ordinal index $\omega$, since all smaller nonzero indices must be successors. Its initial segment is countably infinite. Any bijection from that segment onto the domain extends to a total function by arbitrary values elsewhere. Its nonexistence therefore says the well-order is uncountable, equivalently its type is at least $\omega_1$. Conversely every such ordinal has the indicated element and no such bijection.
