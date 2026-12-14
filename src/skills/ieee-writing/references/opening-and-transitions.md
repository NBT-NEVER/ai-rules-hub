# 段落开头与过渡

审稿人读 Transactions 稿件时，多数时间在扫每段第一句。第一句没有信息，这一段就等于没写。

## 1. 段落开头的四个功能位

每段开头只做一件事，四选一。写成"背景铺垫"是最常见的位置浪费。

| 功能位 | 作用 | 是否允许出现在论文中段 |
|---|---|---|
| 定位（Position） | 告诉读者这段在整节中的位置与对象 | 允许，用于节首段 |
| 对比（Contrast） | 指出与前文的差异或反例 | 允许，用于论证转折 |
| 让步（Concession） | 承认对方优点，再指出边界 | 允许，每节至多一次 |
| 推进（Advance） | 给出新结论、新定义、新步骤 | 允许，正文主体用它 |

判据：把首句单独抽出来，若删掉后读者无法判断这段要干什么，就是空转。

## 2. 可复用开头模式

**定位式**（节首、模块首）：

```
We now specify <对象> under <条件>. The notation follows Section II.
This section addresses <问题>; the key difficulty is <难点>.
```

**对比式**（引出机制差异）：

```
Unlike <family>, which <做法>, the proposed <机制> <差异动作>.
A different route is taken in <方法>, where <做法>; it cannot <能力>.
```

**让步式**（先承认再做转折，每节最多一次）：

```
While <方法> is effective for <情形>, it requires <前提>, which does not hold when <条件>.
<方法> reduces <A> at the expense of <B>; our design targets <B> without <代价>.
```

**推进式**（结论先行）：

```
The above analysis implies that <结论>. We therefore <动作>.
Two observations follow from (7): <观察一> and <观察二>.
```

推进式的默认形态是**结论在前、理由在后**。IEEE 正文里"先铺垫三句再给结论"的段落，多数可以整段倒序。

## 3. 过渡的三种关系

过渡词只承担三种逻辑关系，用错比不用更糟。

| 关系 | 含义 | 可用表达 | 禁用场景 |
|---|---|---|---|
| 递进 | 同一方向上加一层 | `moreover`, `in addition`, `further` | 后句其实是对前句的限定 |
| 转折 | 方向改变或出现反例 | `however`, `in contrast`, `yet` | 前后并非对立，只是换了对象 |
| 收束 | 从若干事实得到结论 | `therefore`, `consequently`, `thus` | 结论强度超过前提（`thus` 后接 `always`/`guarantee`） |

段间过渡优先用"内容衔接"而不是连接词：上一段末句留一个未解决的问题，下一段首句直接处理它。连续三段都以 `Moreover` 起头，说明结构没排好，不是词汇不够。

## 4. 反例清单

| 反例 | 问题 | 改法 |
|---|---|---|
| `It is well known that wireless channels are time-varying.` | 常识铺垫，零信息 | 直接给本文关心的变化尺度与它破坏的假设 |
| `With the rapid development of 5G, ...` | 行业背景开场 | 换成具体约束：`At sub-6 GHz with 100 MHz bandwidth, ...` |
| `We can see that Fig. 3 shows ...` | 逃避陈述 + 双主语 | `Fig. 3 shows ...`，并写出图支持的结论 |
| `There are many works on this topic.` | 未分类 + 无引用 | 给 2–3 类机制名与代表工作 |
| `Obviously, our method is better.` | 自评替代证据 | 给指标差与检验结果 |
| `In this section, we will introduce ...` | 元话语占位 | 直接写第一句实质内容 |
| `The former ... the latter ...` | 跨句指代歧义 | 重复对象名称 |

## 5. 检查动作

1. 抽出全文每段首句，连读一遍：能否复述全文论证线？断开处就是过渡缺口。
2. 统计首句模式：同一模式连续出现三次以上，改写其中两处。
3. 统计 `Moreover` / `Furthermore` / `In addition` 的出现次数，超过段落数的 1/5 即视为连接词依赖，删到 1/5 以下，用内容衔接替代。
4. 首句含 `well known`、`obviously`、`clearly`、`it is noted that` 的，全删。
5. 段末句必须是"可被下一段接住"的落点；落点是"具有重要意义"这类评价句的，改成具体限制或未决问题。
