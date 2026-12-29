# 赛后改进记录（未提交）

本分支是复盘后的候选版本，不代表新的比赛提交。原提交固定在 `main` 的 `79b9d4064b6f819f8df7790fd53f57aaf7df6536`；比赛已截止，API 返回 `acceptingSubmissions=false`。

## 原版

> Mayo the outside of two ½-inch sourdough slices, press 1 tbsp grated parmesan into each for a crisp crust, top one with 2 oz grated sharp cheddar-Gruyère, close, and cook over low heat 4 min a side.

赛后数据：三轮排名分别为 593/2235、1162/2680、2310/3693；公开结果标记为 `not_contender`。最终热度只取开发榜前 500 名，未进入奖榜。

按官方 judge brief 的五条标准复盘：

- 原版只写了一个面上的奶酪和模糊的 `cheddar-Gruyère` 混合，比例与总用量不清楚；`top one ... close` 要读两遍才能确定是夹好后加热。
- `low heat 4 min a side` 缺少盖盖、开盖、翻面和静置的明确时序；新手仍要猜什么时候翻面、何时出锅。
- 真正的记忆点——蛋黄酱外层压帕玛森——是好的，但被埋在长句里；新版把它提前，并保留为每片 1 tbsp。

## 候选 v3（读取前 100 名公开条目后定稿）

> Mayo outside two 12mm sourdough slices, press 1 tbsp grated Parmesan into each, fill with 50g grated sharp cheddar and 25g Gruyère, cook lidded 150°C 3 min, flip 2 min uncovered, rest 1 min on rack.

v2 先把奶酪比例和盖盖、翻面、静置时序补清；在读取前 100 名公开条目后，v3 再把两个最常见的高信息量细节补上：用 `12mm` 锚定厚度，用 `150°C` 锚定火力，并把静置改为 `on rack` 以免蒸汽回软。数据依据与完整蒸馏见 [RESEARCH.md](RESEARCH.md)。

校验：`py_compile` 退出码 0；运行 `main.py` 退出码 0；`TEXT` 为 198 个字符、200 个 UTF-8 字节、0 个换行、1 个句号；`/output/entry.txt` 实写与 `TEXT` 一致。

注意：这是按公开评分标准和前 100 名公开条目特征做的改进，赛后没有再次送判，实际涨分尚未验证。
