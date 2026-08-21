### A. 基础检查（1–7）

1. 计算 \(\lim_{x\to 0}\sin(3x)/x\)，说明使用了哪个基本极限。
令 \(t = 3x\)，使用基本极限$\lim_{t\to 0}\sin(t)/t$
\[
\lim_{x\to 0}\sin(3x)/x =3\lim_{x\to 0}\sin(3x)/3x =3\lim_{t\to 0}\sin(t)/t =3
\]
2. 用 Taylor 展开计算 \(\lim_{x\to 0}(e^x-1-x)/x^2\)。
Taylor展开：
\[e^x=1+x+x^2/2+o(x^2)\]
\[\lim_{x\to 0}(e^x-1-x)/x^2 = \lim_{x\to0} \frac{x^2 /2 - o(x^2) }{x^2} = 1/2 \]
3. 给出“连续但不可导”的函数，并说明不可导点发生了什么。
- \(f(x)=|x|\)在\(x=0\)处连续但不可导，不可导点是个尖点
- \(f(x)=x^{1/3}\)在\(x=0\)处连续但导数为无穷大，表现为垂直切线
- \(f(x)=x\sin(1/x)\)（补充定义$f(0)=0$，在\(x=0\)处连续但不可导。表现为曲线在原点附近被无限压缩，高频震荡，
4. 求 \(x^3e^{2x}\) 的导数。
\[x^3e^{2x}=(x^3)'e^{2x} + x^3(e^{2x})'=3x^2e^{2x}+x^3(2e^{2x})=(3+2x)x^2e^{2x}\]
5. 对 \(x^2+y^2=1\) 做隐式求导，并说明公式在哪些点失效。
两边对$x$求导：\(2x+2y\cdot\frac{dy}{dx}=0\)，\(\frac{dy}{dx}=-\frac{x}{y}\)
公式在 $y=0$，即 $(1,0)$、$(-1,0)$ 失效；此处为竖直切线，不能把 $y$ 局部表示为关于 $x$ 的可导函数。
6. 计算 \(\int_0^1 xe^{-x}\,dx\)。
设$u=x, dv=e^{-x}dx$，则$du=dx, v = -e^{-x}$
代入分部积分公式：\(\int u\,dv=uv-\int v\,du\)
\[\int xe^{-x}\,dx =  -xe^{-x} - \int -e^{-x}dx = -xe^{-x} - e^{-x}\]
\[\int_0^1 xe^{-x}\,dx = \left.-xe^{-x} - e^{-x}\right|_0^1 = 1-2/e]
7. 写出 \(\cos x\) 在 0 点的四阶 Taylor 多项式。
\((\cos x)^{(1)} = -\sin x, (\cos x)^{(2)} = -\cos x, (\cos x)^{(3)} = \sin x, (\cos x)^{(4)} = \cos x\)
\((\cos 0)^{(1)} = 0, (\cos 0)^{(2)} = -1, (\cos 0)^{(3)} = 0, (\cos 0)^{(4)} = 1\)
\(\cos x = 1 - \frac{x^2}{2!} + \frac{x^4}{4!} + o(x^4)\)


### B. 定理与误差（8–12）

8. 陈述 Rolle 定理与 Lagrange 中值定理，写全前提。
Lagrange 中值定理又称微分中值定理。条件为函数$f(x)$在闭区间$[a,b]$连续，开区间$(a,b)$可导，则开区间内必然存在$\xi\in(a,b)$，使得$\xi$处导数（斜率）等于经过$a$，$b$两点割线斜率。
\[f'(\xi)=\frac{f(b)-f(a)}{b-a}\]
Rolle定理是Lagrange 中值定理的特殊情况，在$f(a)=f(b)$时，存在$\xi\in(a,b)$，使得
\[f'(\xi)=0\]
9. 用 MVT 证明：若 \(f'=0\)，则 \(f\) 在区间上为常数。
假设\(f\) 在区间上不为常数，则至少存在两个点$a, b(a < b)$，使得$f(a) \not= f(b)$。
由于$f'$存在，所以$f$在定义域上连续且可导，
由MVT，存在$\xi \in(a,b)$，使得$f'(\xi)=\frac{f(a)-f(b)}{a-b}\not=0$，
这与题设\(f'=0\)矛盾，因此\(f\) 在区间上必为常数。
10. 陈述 FTC 两部分，并解释两部分分别在说什么。
第一部分：如果$f(x)$在闭区间$[a,b]$上连续，定义变上限积分$F(x)=\int_a^x f(t)dt$，其中$x\in [a,b]$，那么$F(x)$在$[a,b]$上可导，且
\[F'(x)=\frac{d}{dx}\int_a^x f(t)dt=f(t)\]
这一部分告诉我们求导和积分的逆运算关系
第二部分：如果$f(x)$在闭区间$[a,b]$上连续，则其原函数$F(x)$满足
\[\int_a^b f(x)dx=F(b)-F(a)\]
这一部分提供了一个快速计算积分的方法
11. 陈述 Taylor 定理的 Lagrange 余项，并给出 \(\sin x\) 三阶多项式在 \([-1,1]\) 上的误差界。
$f(x)$在$x=x_0$处的$n$阶拉格朗日余项为
\[R_n(x)=\frac{f^{(n+1)}(\xi)}{(n+1)!}(x-x_0)^{n+1},\quad \text{其中$\xi$为介于$x_0$与$x$之间的实数}\]
对于\(\sin x\)，
\[R_3(x)=\frac{\sin^{(4)}\xi}{4!}x^4\]
\[|R_3(x)| \le 1 / 4! = 1 / 24\]
12. 用 Taylor 展开推导中心差分的截断误差为 \(O(h^2)\)。
中心差分：$f'(x) \approx \frac{f(x + h) - f(x-h)}{2h}$
Taylor展开：
\[f(x+h)=f(x)+hf'(x) + \frac{h^2}{2}f''(x) + \frac{h^3}{6}f'''(x)+\frac{h^4}{24}f^{(4)}(x) + O(h^5)\]
\[f(x-h)=f(x)-hf'(x) + \frac{h^2}{2}f''(x) - \frac{h^3}{6}f'''(x)+\frac{h^4}{24}f^{(4)}(x) + O(h^5)\]
\[f(x+h) - f(x - h) = 2hf'(x) + 2\frac{h^3}{6}f'''(x) + O(h^5)\]
\[\frac{f(x+h) - f(x - h)}{2h} = f'(x) + \frac{h^2}{6}f'''(x) + O(h^4) \]
因此，中心差分的截断误差为：
\[R_h=\frac{h^2}{6}f'''(x) + O(h^4) = O(h^2)\]

### C. 一致收敛（13–18）

13. 写出逐点收敛与一致收敛的 \(\varepsilon\)-\(N\) 定义，圈出量词顺序的差异。
逐点收敛: $\forall x \in E, \forall \varepsilon > 0, \exist N \in N^+, \forall n \ge N, |f_n(x) - f(x)| < \varepsilon$
一致收敛: $ \forall \varepsilon > 0, \exist N \in N^+, \forall x \in E, \forall n \ge N, |f_n(x) - f(x)| < \varepsilon$
两者的区别在于$\forall x \in E$出现的顺序，这决定了$N$的选择是否依赖于$x$。
14. 证明 \(x^n\) 在 \([0,1]\) 逐点收敛但不一致收敛。
逐点收敛:
当$x\in [0,1)$时，$\lim_{n\to\infty}x^n = 0$，当$x = 1$时，$x^n=1$，所以
\[f(x) = \lim_{n\to\infty}x^n=\begin{cases}
0 & x \in [0, 1) \\
1 & x =1
\end{cases}\]
一致收敛：
\[\|f_n - f\| = \sup_{x\in [0,1]}|f_n(x) - f(x)|=
\begin{cases}
|x^n - 0| = x^n & x\in [0,1)\\
|1-1|=0 & x=1
\end{cases} = 1\]
由于$\sup$范数不为0，所以$x^n$不一致收敛
15. 陈述 Weierstrass M-test。
函数项级数\(\sum_{n=1}^\infty f_n(x)\)定义在集合\(E\)上。如果存在一系列非负常数\(M_n\)，使得
\[\forall x\in E,\forall n\in \mathbb{N}^+, |f_n(x)|\le M_n\]
且常数项级数\(\sum_{n=1}^\infty M_n\)收敛，则\(\sum_{n=1}^\infty f_n(x)\)在$E$上一致收敛
16. 用 M-test 证明 \(\sum_{n=1}^{\infty}\sin(nx)/n^2\) 在实数域上一致收敛。
因为\(|\sin(nx)/n^2| \le 1 / n^2\)，且 $\sum_{n=1}^\infty 1/n^2$收敛，所以\(\sum_{n=1}^{\infty}\sin(nx)/n^2\) 在实数域上一致收敛。
17. 证明连续函数列的一致极限仍连续。
对于连续函数列$f_n(x)$，$\forall x_0 \in E$，$\forall \varepsilon > 0$。
由于$f_n$一致收敛，存在$N \in \mathbb{N}^+$：
\[|f_N(x) - f(x)| < \varepsilon / 3\]
由于$f_n$连续，存在$\delta > 0$，使得当$|x - x_0| < \delta$时， 
\[|f_N(x) - f_N(x_0) < \varepsilon / 3\]
利用三角不等式
\[|f(x) - f(x_0)| = |f(x) - f_N(x) + f_N(x) - f_N(x_0) + f_N(x_0)- f(x_0)| \le |f(x) - f_N(x)| + |f_N(x)- f_N(x_0)| + |f_N(x_0) - f(x_0)| < \frac{\varepsilon}{3} + \frac{\varepsilon}{3} + \frac{\varepsilon}{3} = \varepsilon\]
综上，$\forall x_0 \in E, \forall \varepsilon > 0, \exist \delta > 0, |f(x) - f(x_0)| < \varepsilon$，即$f$连续
18. 给出一个逐点收敛但不能交换极限与积分的例子，并计算两边结果。
设$g_n(x)=n^2x(1-x)^n$，定义在$[0,1]$上。由于指数衰减快于多项式增长。
\[\lim_{n\to\infty}g_n(x) = \lim_{n\to\infty}n^2x(1-x)^n = 0\]
\[\int_0^1\lim_{n\to\infty}g_n(x) = 0\]
下面先计算积分，做代换$t=1-x$
\[\int_0^1 g_n(x)dx=n^2\int_0^1 x(1-x)^ndx=n^2\int_0^1 (1-t)t^n dt = n^2\left[\int_0^1 t^n - \int_0^1 t^{n+1}\right] = \frac{n^2}{(n+1)(n+2)}\]
于是
\[\lim_{n\to\infty}\int_0^1 g_n(x)dx = \lim_{n\to\infty}\frac{n^2}{(n+1)(n+2)} =1\]
### D. 数值方法（19–20）

19. 若复合梯形法在步长减半后误差约缩小为原来的 \(1/4\)，说明其误差阶，并解释理由。
考虑任意小区间$[x_i, x_{i+1}]$，步长$h = x_{i+1} - x_i$。
梯形公式在该区间上的近似为：
\[T_i = \frac{h}{2}[f(x_i) + f(x_{i}+h)]\]
对$f(x_{i}+h)$展开：
\[f(x_i+h)=f(x_i) + h f'(x_i) + \frac{h^2}{2}f''(x_i) + \frac{h^3}{6}f'''(x_i)+\cdots\]
代入得到：
\[T_i= hf(x_i) + \frac{h^2}{2}f'(x_i) + \frac{h^3}{4}f''(x_i) + \frac{h^4}{12}f'''(x_i) + \cdots\]
该区间的精确积分为（泰勒展开后再对多项式求积）：
\[\int_{x_i}^{x_{i+1}} f(x) dx = hf(x_i) + \frac{h^2}{2}f'(x_i) + \frac{h^3}{6}f''(x_i) + \frac{h^4}{24}f'''(x_i) + \cdots\]
因此局部误差为：
\[E_i = (\text{积分}) - T_i = -\frac{1}{12}h^3f''(x_i)-\frac{1}{24}h^4f'''(x_i)- \cdots\]
局部误差的主要项就是
\[E_i\approx -\frac{1}{12}h^3f''(x_i)\]
复合梯形法将区间$[a,b]$等分为$n$份，$n=\frac{b-a}{h}$。
全局误差为
\[E=\sum_{i=0}^{n-1} E_i\approx -\frac{h^3}{12}\sum_{i=0}^{n-1}f''(x_i)\]
因为$f''(x)$在$[a,b]$上连续，由介值定理，存在一点$\varepsilon\in[a,b]$，使得$n$个点的函数值的平均值等于某一点的函数值：
\[\frac{1}{n}\sum_{i=0}^{n-1}f''(x_i)=f''(\varepsilon)\]
即
\[E(h)\approx -\frac{h^3}{12}\cdot\frac{b-a}{h}f''(\varepsilon) = -\frac{b-a}{12}f''(\varepsilon)h^2\]
因此，复合梯形法的误差约为步长的二阶函数，在步长减半后误差约缩小为原来的 \(1/4\)
20. 写出验证 Lagrange 余项界的 NumPy 断言伪代码，并解释为什么不能用 `allclose(实际误差, 上界)`。
1、定义函数、n阶导数、泰勒展开点$x_0$、验证点x、阶数n
def f(x): return np.sin(x)              # 示例函数
def f_deriv_n1(x): return -np.sin(x)    # 以n=2为例，三阶导数为 -cos(x)，此处仅为示意

x0 = 0.0
x = 1.0
n = 2

2. 计算实际误差
手动计算n阶泰勒展开在x处的值
taylor_approx = f(x0) + f_deriv_n1(x0)*(x-x0) + ... # 此处为示意
actual_error = np.abs(f(x) - taylor_approx)

3. 计算拉格朗日余项上界
在包含x0和x的闭区间上，寻找 |f^(n+1)(t)| 的最大值 M
grid = np.linspace(min(x0, x), max(x0, x), 1000)  # 离散采样区间
M = np.max(np.abs(f_deriv_n1(grid)))              # 数值逼近上确界

bound = M / factorial(n+1) * np.abs(x - x0)**(n+1)

4. ✅ 正确的数值验证断言（考虑浮点舍入误差）
tol = 1e-12  # 宽松的容差，仅用于抵消采样和浮点运算噪声
assert actual_error <= bound + tol, f"验证失败：{actual_error} > {bound}"

print("验证通过：实际误差在理论余项上界之内。")

关于为什么不能用 `allclose(实际误差, 上界)`。
实际误差拉格朗日余项$R_n(x)=\frac{f^{n+1}(\varepsilon)}{(n+1)!}(x-x_0)^{n+1}$，其中$\varepsilon$是一个特定的未知中间值。余项是一个精确的等式。
而余项上界$|R_n(x)\le \frac{M}{(n+1)!}|x-x_0|^{n+1}$是一个缩放后的上界。
allclose是判断两个数值是否相近，而这里实际误差和上界的关系是$\le$。