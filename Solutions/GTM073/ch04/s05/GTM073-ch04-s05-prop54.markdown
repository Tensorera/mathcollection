# Proposition 5.4.

**Label:** Proposition 5.4.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch04-ss05-tensor-products.tex#L109-L129)

Write $f$ for the first arrow, printed as $1$ in the statement. Since $g$ is onto, every generator $d\otimes c$ has a preimage $d\otimes b$ with $g(b)=c$. Also $(1_D\otimes g)(1_D\otimes f)=0$ because $gf=0$.

Put $Q=(D\otimes_R B)/\operatorname{Im}(1_D\otimes f)$ and let $q$ be the projection. Define $\beta(d,c)=q(d\otimes b)$ for any lift $b$ of $c$. Two lifts differ by $f(a)$, so their tensors have the same image in $Q$. Lifting $c+c'$ by $b+b'$ proves additivity in the second argument, and additivity in the first follows directly. Lifting $rc$ by $rb$ gives $\beta(dr,c)=q(dr\otimes b)=q(d\otimes rb)=\beta(d,rc)$. Thus $\beta$ induces $T:D\otimes_R C\to Q$. The map induced by $1_D\otimes g$ sends $q(d\otimes b)$ to $d\otimes g(b)$. Its composites with $T$ fix all generators in both directions. Hence it is an isomorphism, giving the required kernel equality.

For an exact sequence of right modules $A\xrightarrow f B\xrightarrow g C\to0$ and a left module $D$, the corresponding inverse sends $c\otimes d$ to the class of $b\otimes d$ modulo $\operatorname{Im}(f\otimes1_D)$. Changing lifts adds $f(a)\otimes d$, and balancing follows by lifting $cr$ by $br$ and using $br\otimes d=b\otimes rd$. The same inverse identities prove exactness in the first variable.
