# Sales Data Analysis Demo

使用 Pandas + Matplotlib 对消费电子品牌销售数据进行完整的数据分析实践。

## 数据集

60 条模拟销售记录，覆盖 2025.01 - 2026.06（18 个月），包含：
- 3 个产品类别：吸尘器、泳池清洁、擦窗机
- 5 个销售区域：华东、华南、华北、西南、海外
- 4 个销售渠道：天猫、京东、抖音、亚马逊

## 分析维度

| 维度 | 分析内容 |
|------|----------|
| 核心指标 | 总销售额、总销量、平均单价 |
| 产品类别 | 各类别销售额/销量/均价对比 |
| 区域分析 | 各区域销售额占比 |
| 渠道分析 | 各渠道销售额与订单数 |
| 月度趋势 | 月度销售额环比增长 |

## 可视化输出

![分析图表](output/sales_analysis.png)

4 张图表：饼图（类别占比）、折线图（月度趋势）、堆叠柱状图（区域×渠道）、横向条形图（产品排名）

## 运行

```bash
pip install pandas matplotlib
python analysis.py
```

## 文件结构

```
data-analysis-demo/
├── analysis.py          # 分析脚本
├── sales_data.csv       # 数据集
├── output/              # 输出目录
│   ├── sales_analysis.png
│   └── report.txt
└── README.md
```
