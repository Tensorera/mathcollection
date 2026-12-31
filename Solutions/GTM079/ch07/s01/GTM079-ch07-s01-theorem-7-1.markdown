# Theorem 7.1

**Label:** Theorem 7.1

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s02-remarks.tex#L30-L52)

Put $\alpha_n=\bigvee_{i=0}^{n-1}T^{-i}\alpha$ and $a_n=H(\alpha_n)$. Splitting the observation interval into its first $n$ and last $m$ times gives $\alpha_{n+m}=\alpha_n\vee T^{-n}\alpha_m$. Join subadditivity and the pullback inequality therefore imply $a_{n+m}\le a_n+a_m$. Each $a_n$ is finite and nonnegative.

Set $a_0=0$. For a fixed $q\ge1$ write $n=kq+r$ with $0\le r<q$. Repeated subadditivity gives $a_n\le ka_q+a_r$. The finitely many possible remainders have bounded $a_r$, whence $\limsup_n a_n/n\le a_q/q$. Taking the infimum over $q$ gives an upper bound by $\inf_q a_q/q$, while every $a_n/n$ is at least that infimum. Thus the limit exists and equals $\inf_{q\ge1}a_q/q$. This also proves finiteness for each fixed open cover.
