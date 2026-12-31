# GTM154 · Chapter 9 · Proposition 9.27

- **Statement:** [Proposition 9.27 and preceding reader prompt](../../../../ConvertedLatex%28EN%29/GTM154/chapters/ch08-s09-general-topology.tex)
- **Status:** Solved

If $f$ is upper semicontinuous at $x_0$, for each finite $t>f(x_0)$ a neighborhood has $f<t$. Any net tending to $x_0$ eventually enters it, so the infimum of tail suprema is at most $t$. Taking all such $t$ gives the required bound even for $f(x_0)=-\infty$. At positive infinity it holds automatically.

Conversely failure gives a finite $t>f(x_0)$ such that each neighborhood $V$ contains $x_V$ with $f(x_V)\ge t$. Ordered by reverse inclusion these neighborhoods direct a net tending to $x_0$ with upper limit at least $t$, a contradiction. With a countable local base use successive finite intersections of its members to obtain a decreasing base and the same witness as a sequence.

At every point of each strict sublevel the neighborhood condition says exactly that this point is interior. Thus global upper semicontinuity is equivalent to openness of all finite strict sublevels. Apply these arguments to $-f$ for the lower assertions since negation exchanges tail suprema and infima and reverses order.
