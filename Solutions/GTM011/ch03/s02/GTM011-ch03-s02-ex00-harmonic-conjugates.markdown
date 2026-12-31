# GTM011 · 3.2 · Harmonic conjugates

- **Statement:** [Harmonic conjugates — ch03-s03-analytic-functions.tex](../../../../ConvertedLatex%28EN%29/GTM011/chapters/ch03-s03-analytic-functions.tex)
- **Status:** Solved

After centering the disk at zero, both axis-parallel segments from $0$ through $(x,0)$ to $(x,y)$ remain in the disk since the norm never exceeds $|(x,y)|$. The same holds in the plane. For the displayed integral, $v_y=u_x$ and harmonicity gives
```math
v_x=\int_0^y u_{xx}(x,t)\,dt-u_y(x,0)
=-\int_0^y u_{yy}(x,t)\,dt-u_y(x,0)=-u_y(x,y).
```
On an arbitrary region the segments may leave the domain. Even adapting the path requires zero periods for $-u_y\,dx+u_x\,dy$ to be a differential $dv$. For $\log|z|$ the base point is unavailable and the form $(-y\,dx+x\,dy)/(x^2+y^2)$ pulls back on $e^{it}$ to $dt$. Its period $2\pi$ prevents any single-valued conjugate regardless of base point.
