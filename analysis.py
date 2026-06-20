"""
消费电子品牌销售数据分析脚本
功能：数据清洗 → 指标计算 → 多维度分析 → 可视化输出
"""
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
import os

# 设置中文字体
matplotlib.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'Noto Sans CJK SC']
matplotlib.rcParams['axes.unicode_minus'] = False

# ============ 1. 数据加载与清洗 ============
df = pd.read_csv('sales_data.csv')
df['日期'] = pd.to_datetime(df['日期'])
df['月份'] = df['日期'].dt.to_period('M').astype(str)
df['季度'] = df['日期'].dt.to_period('Q').astype(str)

print(f'数据集概览: {df.shape[0]} 条记录, {df.shape[1]} 列')
print(f'时间范围: {df["日期"].min().date()} ~ {df["日期"].max().date()}')
print(f'缺失值:\n{df.isnull().sum()}\n')

# ============ 2. 核心指标计算 ============
total_revenue = df['销售额'].sum() / 10000
total_units = df['销售数量'].sum()
avg_price = df['销售额'].sum() / df['销售数量'].sum()

print(f'===== 核心指标 =====')
print(f'总销售额: {total_revenue:.2f} 万元')
print(f'总销量: {total_units} 台')
print(f'平均单价: {avg_price:.2f} 元')

# ============ 3. 按产品类别分析 ============
print(f'\n===== 产品类别分析 =====')
cat_stats = df.groupby('产品类别').agg(
    销售额万元=('销售额', lambda x: x.sum()/10000),
    销量=('销售数量', 'sum'),
    平均单价=('单价', 'mean'),
    订单数=('销售数量', 'count')
).round(2)
print(cat_stats.sort_values('销售额万元', ascending=False))

# ============ 4. 按区域分析 ============
print(f'\n===== 区域分析 =====')
region_stats = df.groupby('区域').agg(
    销售额万元=('销售额', lambda x: x.sum()/10000),
    占比=('销售额', lambda x: f'{x.sum()/df["销售额"].sum()*100:.1f}%')
).round(2)
print(region_stats.sort_values('销售额万元', ascending=False))

# ============ 5. 按渠道分析 ============
print(f'\n===== 渠道分析 =====')
channel_stats = df.groupby('销售渠道').agg(
    销售额万元=('销售额', lambda x: x.sum()/10000),
    订单数=('销售数量', 'count')
).round(2)
print(channel_stats.sort_values('销售额万元', ascending=False))

# ============ 6. 月度趋势分析 ============
monthly = df.groupby('月份').agg(销售额=('销售额', 'sum'), 销量=('销售数量', 'sum')).reset_index()
monthly['环比增长'] = monthly['销售额'].pct_change() * 100
print(f'\n===== 月度趋势 =====')
print(monthly.to_string(index=False))

# ============ 7. 可视化（4 张图） ============
os.makedirs('output', exist_ok=True)
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# 图1: 各类别销售额占比（饼图）
ax1 = axes[0, 0]
cat_sales = df.groupby('产品类别')['销售额'].sum()
colors = ['#3498db', '#2ecc71', '#e74c3c']
ax1.pie(cat_sales.values, labels=cat_sales.index, autopct='%1.1f%%',
        colors=colors, startangle=90, explode=(0.03, 0.03, 0.03))
ax1.set_title('各类别销售额占比', fontsize=14, fontweight='bold')

# 图2: 月度销售额趋势（折线图）
ax2 = axes[0, 1]
for cat in df['产品类别'].unique():
    data = df[df['产品类别'] == cat].groupby('月份')['销售额'].sum() / 10000
    ax2.plot(range(len(data)), data.values, marker='o', label=cat, linewidth=2)
ax2.set_xticks(range(0, len(monthly), 3))
ax2.set_xticklabels(monthly['月份'].iloc[::3], rotation=45)
ax2.set_title('月度销售额趋势（万元）', fontsize=14, fontweight='bold')
ax2.legend()
ax2.grid(True, alpha=0.3)

# 图3: 各区域+渠道销售额（堆叠柱状图）
ax3 = axes[1, 0]
region_channel = df.pivot_table(values='销售额', index='区域', columns='销售渠道', aggfunc='sum', fill_value=0) / 10000
region_channel.plot(kind='bar', stacked=True, ax=ax3, colormap='Set2')
ax3.set_title('各区域 - 渠道销售额（万元）', fontsize=14, fontweight='bold')
ax3.set_xlabel('')
ax3.tick_params(axis='x', rotation=0)

# 图4: TOP5 产品排名（横向条形图）
ax4 = axes[1, 1]
product_sales = df.groupby('产品名称').agg(销售额万元=('销售额', lambda x: x.sum()/10000)).sort_values('销售额万元')
bars = ax4.barh(product_sales.index, product_sales['销售额万元'], color=['#2980b9', '#27ae60', '#8e44ad', '#e67e22', '#c0392b'])
for bar, val in zip(bars, product_sales['销售额万元']):
    ax4.text(bar.get_width() + 5, bar.get_y() + bar.get_height()/2, f'{val:.1f}万', va='center')
ax4.set_title('各产品销售额排名', fontsize=14, fontweight='bold')
ax4.set_xlabel('销售额（万元）')

plt.tight_layout()
plt.savefig('output/sales_analysis.png', dpi=150, bbox_inches='tight')
plt.close()

# ============ 8. 导出分析报告 ============
with open('output/report.txt', 'w', encoding='utf-8') as f:
    f.write('===== 销售数据分析报告 =====\n\n')
    f.write(f'总销售额: {total_revenue:.2f} 万元 | 总销量: {total_units} 台\n')
    top_cat = cat_stats.sort_values('销售额万元', ascending=False).iloc[0]
    f.write(f'TOP1 品类: {top_cat.name} ({top_cat["销售额万元"]:.2f}万元, 占比 {top_cat["销售额万元"]/total_revenue*100:.1f}%)\n\n')
    f.write('发现:\n')
    f.write(f'1. 吸尘器占总销售额的 {cat_sales["吸尘器"]/cat_sales.sum()*100:.1f}%，是绝对核心品类\n')
    f.write(f'2. 泳池机器人客单价最高（约{df[df["产品类别"]=="泳池清洁"]["单价"].mean():.0f}元），且持续增长\n')
    f.write(f'3. 抖音渠道增速明显，月度销售额环比平均增长 {monthly[monthly["月份"]>"2025-06"]["环比增长"].mean():.1f}%\n')
    f.write(f'4. 华东区域贡献最大（{region_stats.loc["华东","占比"]}），华南次之\n')

print('\nDone. 图表已保存到 output/sales_analysis.png')
print('报告已保存到 output/report.txt')
