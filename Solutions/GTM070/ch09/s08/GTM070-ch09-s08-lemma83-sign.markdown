# Lemma 8.3. Sign in the connecting-square obstruction

**Label:** Lemma 8.3. Sign in the connecting-square obstruction

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch09-s08-appendix-proof-of-two-lemmas-about-cap-products.tex#L548-L560)

The uniform assertion is **false**. With (8.1), the defect $E\varphi+\psi'D$ in the proof acts on $x$ by $(-1)^{|x|}x\cap y'$. In the connecting-map chase the input is $x$ representing $\Delta^*w$, of degree $q+1$. Thus the correction from this defect is
$$
(-1)^{q+1}\Delta_*((\Delta^*w)\cap[y']).
$$
Indeed, for a cocycle lifted to a middle element $b$ with $\delta b=\varphi x$, the bottom class is represented by $\psi'\beta'b+E\varphi x$ by the second homotopy. Lift the cycle $(E\varphi+\psi'D)x$ through $\psi'$ to $h$ (it is a cycle by the two homotopy identities). Then $\beta'b-Dx+h$ lifts the bottom representative and has boundary $\varphi'\alpha'x+\partial h$ by the first homotopy. The term $\partial h$ gives exactly the connecting image of the defect. For the almost exact top row one uses the kernel of $\psi$ in place of the first term and adjusts $b$ by a kernel element to get $\delta b=\varphi x$, possible since $\varphi$ induces an isomorphism onto kernel cohomology. This explains the fixed-degree conclusion (and why the sign disappears in characteristic two or when the obstruction group vanishes).

**Counterexample with (8.1).** Work over $\mathbb Z$. Put $T=S^1\times S^1$, $X=T\times[0,1]$, and let $Y_1,Y_2$ be the ends at $0,1$ respectively. They form an excisive couple since every singular cube in their union lies in one end. Take $X_i=U_i\times S^1\times[0,1]$, where the $U_i$ are the first circle minus two distinct points, one point removed for each $i$. These open sets cover $X$. Take $n=2$, $\mu$ the class of an oriented slice, and $v_1=v_2=v=0$. Each end is a deformation retract of $X$, so both compatibility conditions hold. In particular $\alpha=0$.

Write $Y=Y_1\cup Y_2$. The pair sequence identifies $H_3(X,Y)$ by boundary with the kernel of addition $\mathbb Z^2\to\mathbb Z$. Choose its generator $z$ represented by $Z$ with $\partial Z=t_2-t_1$ for corresponding fundamental cycles of the ends (use the prism). Lift an absolute cocycle $w$ to $(f,f-w)$ where $f$ vanishes on $Y_1$ and agrees with $w$ on $Y_2$, extending freely on remaining basis cubes. Then $\Delta^*[w]=[\delta f]$ by the diagonal and difference maps in the proof. By (8.1),
$$
[\delta f]\cap z=(-1)^{q+1}[f\cap\partial Z]
=(-1)^{q+1}[w]\cap\mu.
$$
Here the last equality uses naturality at the ends, with the same sign on both terms.

For $w=1$ and for $w$ pulled back from a generator on the second circle, $\Delta_*([w]\cap\mu)$ has infinite order. Indeed the first cap is $\mu$ and $H_2(X_i)=0$. The second projects to a generator on the first circle by pairing with its degree-one generator (the ordered cup evaluates to one up to sign), whereas both $H_1(X_i)$ project to zero there. Mayer–Vietoris exactness proves the claim. Thus $y=kz$ would require $1=k(-1)^{q+1}$ for both $q=0$ and $q=1$, impossible.

**Convention check.** The TeX has a sign discrepancy. For $df=f\partial$ as in VII §2, the signed slant of VIII §3 gives
$$
\partial(f\cap Z)=(-1)^{q+1}(df)\cap Z+(-1)^q f\cap\partial Z.
$$
Indeed on a diagonal term $a\otimes b$ with $|a|=i$, the second boundary term in $(-1)^q f\cap\partial Z$ carries $(-1)^{q+i+qi}$, and the first terms cancel against $\partial(f\cap Z)$. Thus (8.1) uses $\delta=(-1)^{q+1}d$. The explicit VIII §3 convention $\delta=(-1)^q d$ reverses the first term of (8.1), reversing both required values of $k$ in the cylinder example and still giving a contradiction.

Even if the connecting map uses the unsigned VII §2 differential throughout, the lemma fails. Take $X=\mathbb R/4\mathbb Z$, $X_1=[0,3]$, $X_2=[2,5]$ modulo four, $Y_1=[3,4]$, $Y_2=[1,2]$. The interiors cover and the ends $Y_i$ are disjoint closed arcs forming an excisive couple. Take $n=1$, $\mu$ the positive circuit, $v_i$ the increasing path along $X_i$ relative to its endpoints in $Y_i$, and $v$ the sum of increasing paths on $[0,1]$ and $[2,3]$ relative to $Y$. Subdivide at integers. Dropping the arc in $Y_i$ gives $v_i$ from the circuit, and dropping the other arc gives $v$ from either path, verifying compatibility.

For $w=1$, $\Delta_*\gamma(w)=[3]-[0]$ by lifting the circuit to the first path and the negative of the remaining arc. But $\Delta^*w=[df]$ with $f=0$ on $Y_1$ and $1$ on $Y_2$. Its cap with $v$ gives $[0]-[3]$, since on the two components the augmentations are the endpoint differences $1,-1$. These classes differ in $H_0(X_1\cap X_2)$ and $H_2(X,Y)=0$ by the pair sequence. Hence no correction is possible under this reading either.
