# GTM176 · Exercise 8.15

- **Statement:** [ch08-s05-principal-curvatures.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch08-s05-principal-curvatures.tex)
- **Status:** Solved

$C=\lbrace v\in V:|v|=1\rbrace$ is compact and nonempty (if $V\ne0$), so the continuous function $f(v)=\langle sv,v\rangle$ attains its maximum on $C$ at some $v_0$.

Let $v_0$ be any such point. $C$ is the level set of $\Phi(v)=\langle v,v\rangle$, $d\Phi_v(w)=2\langle v,w\rangle\neq0$ on $C$. $f$ is smooth with $df_v(w)=\langle sw,v\rangle+\langle sv,w\rangle=2\langle sv,w\rangle$, as $s$ is self-adjoint. By the Lagrange multiplier rule there is $\lambda\in\mathbb R$ with $df_{v_0}=\lambda d\Phi_{v_0}$, i.e. $\langle sv_0,w\rangle=\lambda\langle v_0,w\rangle$ for all $w\in V$. So $sv_0=\lambda v_0$. Taking $w=v_0$: $\lambda=\langle sv_0,v_0\rangle=\lambda_0$. $\blacksquare$
