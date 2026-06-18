## LeetCode 语言策略

- **W1-W5（前 30 题）**：**Python only**
- **W6+（学完 C 后）**：Python 主 + 选 5-10 道用 C++ 写一遍（建立"内存观"）
- **禁用**：JS / Java / Go（与 AI 生态无关，浪费时间）

**每道题强制目录结构**：

```
leetcode/0001-two-sum/
├── solution.py            # 主解法
├── solution_optimized.py  # 进阶解法（可选）
├── test_solution.py       # pytest 单测
└── README.md              # 题目/思路/复杂度/易错点
```

**没有 README 的题不算做。**

README 必含 4 段：
1. 题目简述
2. 思路（一段文字 + 关键数据结构）
3. 复杂度分析（时间 + 空间）
4. 我学到了什么 / 易错点

## 快速创建新题目录

在 `leetcode/` 下运行：

```bash
./new_problem.sh 0001 two-sum "Two Sum" Easy https://leetcode.com/problems/two-sum/ "array,hash-table"
```

会自动生成：

```
leetcode/0001-two-sum/
├── solution.py
├── test_solution.py
└── README.md
```