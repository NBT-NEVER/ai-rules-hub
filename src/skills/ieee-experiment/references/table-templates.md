# 四张结果表的 LaTeX 骨架与表注写法

统一约定（四张表共用）：三线表 `booktabs`（`\toprule / \midrule / \bottomrule`），无竖线，`\setlength{\tabcolsep}{4pt}`，`\footnotesize`；数字写 `均值±标准差` 且同列小数位一致，最优加粗、次优下划线，显著性用 `†`/`‡` 并在表注说明；不用 `\resizebox` 压表（会把字号压到 8 pt 以下），列太多就拆表或缩短方法名。

## 1. 主结果表

```latex
\begin{table*}[!t]
\caption{Main results on <datasets>. Mean ± std over 5 seeds. Best in bold, second best underlined. $^\dagger$ significant over the strongest baseline (paired Wilcoxon signed-rank, Holm-corrected, $\alpha=0.05$).}
\label{tab:main}
\centering\footnotesize
\begin{tabular}{@{}l*{4}{c}c@{}}
\toprule
 & \multicolumn{2}{c}{Dataset A} & \multicolumn{2}{c}{Dataset B} & \\
\cmidrule(lr){2-3}\cmidrule(lr){4-5}
Method & Acc (\%) & F1 & Acc (\%) & F1 & Avg. rank \\
\midrule
Baseline B (2024) & 81.0±0.7 & 78.2±0.8 & 73.5±0.9 & 70.8±0.9 & 2.4 \\
Baseline C (2025) & 82.2±0.6 & 79.5±0.7 & 74.1±0.8 & 71.6±0.8 & 1.8 \\
Ours & \textbf{84.6±0.5}$^\dagger$ & \textbf{81.9±0.6}$^\dagger$ & \textbf{76.0±0.7}$^\dagger$ & \textbf{73.4±0.8}$^\dagger$ & \textbf{1.0} \\
\bottomrule
\end{tabular}
\end{table*}
```

## 2. 消融表

```latex
\begin{table}[!t]
\caption{Ablation on <dataset>: each row removes or replaces one design choice; $\Delta$ is the change of <metric> against the full model (mean over 5 seeds).}
\label{tab:ablation}
\centering\footnotesize
\begin{tabular}{@{}llcc@{}}
\toprule
ID & Variant & Metric (\%) & $\Delta$ \\
\midrule
H1 & w/o cross-user module & 81.2±0.7 & $-3.4$ \\
H2 & attention $\rightarrow$ mean pooling & 82.5±0.9 & $-2.1$ \\
-- & Full model & 84.6±0.5 & -- \\
\bottomrule
\end{tabular}
\end{table}
```

## 3. 开销表

时延必须带测量条件，否则数字不可比。训练成本不进表，正文一句话写：`Training takes <h> h on <k>× <GPU>, including hyperparameter search.`

```latex
\begin{table}[!t]
\caption{Computational cost. Latency: <GPU>, batch size <B>, FP16, median of 100 runs after 10 warm-up iterations, preprocessing excluded.}
\label{tab:cost}
\centering\footnotesize
\begin{tabular}{@{}lcccc@{}}
\toprule
Method & Params (M) & FLOPs (G) & Latency (ms) & Memory (GB) \\
\midrule
Baseline C & 12.4 & 8.1 & 14.2 & 3.1 \\
Ours       & 13.1 & 9.0 & 15.6 & 3.4 \\
\bottomrule
\end{tabular}
\end{table}
```

## 4. 敏感性表

两个超参、每个 3–5 个取值，展示平台区；最优值加粗。曲线图另配，表只给关键点。

```latex
\begin{table}[!t]
\caption{Sensitivity to <hyperparameter> on <dataset> (5 seeds). The plateau spans <range>, so the reported result does not hinge on a precise value.}
\label{tab:sensitivity}
\centering\footnotesize
\begin{tabular}{@{}lccccc@{}}
\toprule
<Param> & 0.1 & 0.5 & \textbf{1.0} & 2.0 & 5.0 \\
\midrule
Metric (\%) & 83.1 & 84.0 & \textbf{84.6} & 84.2 & 82.7 \\
\bottomrule
\end{tabular}
\end{table}
```

## 5. 表注写法（最常被扣分的地方）

1. 表注必须能独立读懂：只看表也要知道 n、std 口径、检验名与校正方式、加粗与下划线的含义；单位写列头（`Acc (\%)`），格子内不重复写 `%`，缩写首次出现在表注里要展开。
2. 显著性标记不能只写 "† significant"——必须给检验、校正、α 与比较对象。
3. 跨页/超宽：先改表结构（拆表、缩方法名），最后才考虑 `table*` 通栏；不要压字号。
4. 表编号用罗马数字（`TABLE I`），正文引用写 `Table I`、`Tables I and II`。
