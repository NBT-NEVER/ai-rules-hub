# IEEEtran 常用片段集（可直接复制）

导言区基线取 `../../ieee-shared/templates/main.tex`；本文件补充正文常用片段。所有片段已按 IEEEtran 习惯调整，复制后改内容即可。

## 1. 跨栏图（通栏 7.16 in）

```latex
\begin{figure*}[t]
\centering
\includegraphics[width=\textwidth]{fig/fig5_sensitivity.pdf}
\caption{Sensitivity to (a) learning rate, (b) batch size, (c) depth.}
\label{fig:sens}
\end{figure*}
```

`figure*` 只能出现在页顶，且会被排到下一页顶——引用页与出现页差一页属正常。

## 2. 三线表（booktabs）+ 小数对齐

```latex
\usepackage{booktabs}
\usepackage{siunitx}
\begin{table}[t]
\caption{Main Comparison (Mean $\pm$ Std Over 5 Runs)}
\label{tab:main}
\centering
\begin{tabular}{@{}lSS@{}}
\toprule
Method & {Acc. (\%) $\uparrow$} & {Latency (ms) $\downarrow$} \\
\midrule
Baseline \cite{ref1} & 81.2(4) & 12.8(3) \\
Proposed & \textbf{86.7(3)} & \textbf{9.1(2)} \\
\bottomrule
\end{tabular}
\end{table}
```

要点：`S` 列按小数点对齐，括号写法 `86.7(3)` 表示 ±0.3；表头是文字要加花括号；`@{}` 去掉两侧多余列距；表注（`TABLE I` + 表题）由 `\caption` 在表体**之前**生成，置于表上方。

## 3. 跨页长表

```latex
\begin{table*}[!t]
\caption{Per-Dataset Results}
\centering
\begin{tabular}{@{}lcccc@{}}
...
\end{tabular}
\end{table*}
```

双栏内真正逐页续排需 `longtable`，但它与双栏不兼容——先考虑把表拆成 (a)(b) 两张，或移入附录【核：部分刊限制附录篇幅】。

## 4. 算法伪代码（algorithm + algpseudocode）

```latex
\usepackage{algorithm}
\usepackage{algpseudocode}
\begin{algorithm}[t]
\caption{Proposed Iterative Scheme}
\label{alg:main}
\begin{algorithmic}[1]
\Require $\mathbf{x}^{(0)}$, tolerance $\epsilon$, max iterations $K$
\Ensure $\mathbf{x}^{\star}$
\State $\mathbf{x} \gets \mathbf{x}^{(0)}$, $k \gets 0$
\While{$\|\mathbf{x}^{(k+1)} - \mathbf{x}^{(k)}\| > \epsilon$ \textbf{and} $k < K$}
  \State update $\mathbf{x}$ by \eqref{eq:update}
  \State $k \gets k + 1$
\EndWhile
\State \Return $\mathbf{x}$ \Comment{Per-iteration cost: $O(n \log n)$}
\end{algorithmic}
\end{algorithm}
```

要点：`Require/Ensure` 写明输入输出；行号由 `[1]` 选项给出；复杂度标注放 `\Comment` 或表（对照正文 Analysis 节）；算法是浮动体，同样用 `[t]`。

## 5. 定理环境（amsthm）

```latex
\usepackage{amsthm}
\newtheorem{theorem}{Theorem}
\newtheorem{lemma}{Lemma}
\newtheorem{remark}{Remark}
\begin{theorem}\label{thm:conv}
Under Assumptions 1--3, the iteration converges to a stationary point.
\end{theorem}
\begin{proof}
...
\end{proof}   % amsthm 自动加 \qed
```

要点：IEEEtran 下 `amsthm` 可用但不要与 `\IEEEproof` 混用，二选一；若用 `\IEEEproof`，证明结尾手动 `\hfill\qed` 或 `\qedhere`。

## 6. 单位与数字

```latex
\usepackage{siunitx}
\SI{10}{dB}   \SI{5}{ms}   \num{1234567}   \SIrange{10}{20}{\percent}
```

数值与单位间空格由宏处理；百分号按 IEEE 惯例紧贴数字（`\SI{5}{\percent}` 输出 `5%`）。

## 7. 作者块与 running head

`\thanks` 顺序（与 `main.tex` 一致）：收稿/修回日期 + 基金 + 通讯作者 → 单位与邮箱 → DOI。`\markboth{IEEE Transactions on XXX, Vol. XX, No. X, Month Year}{Author et al.: Short Running Title}` 缺失会导致页眉空白。

## 8. 行号（审稿版常用）

```latex
\usepackage{lineno}\linenumbers   % 或模板自带选项【核】
```

部分刊要求审稿稿带行号，录用版删除。
