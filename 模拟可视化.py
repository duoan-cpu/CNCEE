import numpy as np
import matplotlib.pyplot as plt
import matplotlib

# 设置中文字体，解决中文显示问题
matplotlib.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'Arial Unicode MS']
matplotlib.rcParams['axes.unicode_minus'] = False

def simulate_gini_coefficient(years, scenario, seed=42):
    """
    模拟不同政策情景下区域间农户收入的基尼系数变化。
    基于文档描述：M2（普惠市场）情景下基尼系数应呈下降趋势。
    
    参数:
        years: 模拟年数
        scenario: 情景，可选'BAU'、'M1'、'M2'、'M2+'
        seed: 随机数种子，确保结果可重复
    
    返回:
        基尼系数序列
    """
    # 设置随机种子以确保结果可重复
    np.random.seed(seed)
    
    if scenario == 'BAU':
        # 基准情景，基尼系数缓慢上升或基本不变
        start = 0.38
        trend = np.linspace(start, start + 0.005, years) + np.random.normal(0, 0.002, years)
    elif scenario == 'M1':
        # 标准市场，基尼系数可能上升（收益集中）
        start = 0.38
        trend = np.linspace(start, start + 0.023, years) + np.random.normal(0, 0.003, years)
    elif scenario == 'M2':
        # 普惠市场，基尼系数稳定下降
        start = 0.38
        trend = np.linspace(start, start - 0.018, years) + np.random.normal(0, 0.002, years)
    elif scenario == 'M2+':
        # 强化普惠市场，下降更明显
        start = 0.38
        trend = np.linspace(start, start - 0.025, years) + np.random.normal(0, 0.0015, years)
    else:
        raise ValueError("scenario参数必须是'BAU'、'M1'、'M2'或'M2+'中的一个")
    
    return np.clip(trend, 0.2, 0.5)  # 将系数限制在合理范围内

def calculate_average_gini(years, scenario, simulations=1000):
    """
    通过多次模拟取平均值，获得更平滑的基尼系数趋势
    
    参数:
        years: 模拟年数
        scenario: 情景
        simulations: 模拟次数
    
    返回:
        平均基尼系数序列
    """
    # 初始化累积数组
    cumulative_gini = np.zeros(years)
    
    # 运行多次模拟
    for i in range(simulations):
        gini_series = simulate_gini_coefficient(years, scenario, seed=i)
        cumulative_gini += gini_series
    
    # 计算平均值
    average_gini = cumulative_gini / simulations
    return average_gini

def main():
    """主函数：运行模拟并绘制结果"""
    # 模拟10年数据
    years = 10
    year_range = list(range(2026, 2026 + years))
    
    print("正在模拟基尼系数变化...")
    print("=" * 60)
    
    # 运行多次模拟取平均值（减少随机波动）
    simulations = 1000
    print(f"正在运行 {simulations} 次模拟以获取平滑曲线...")
    
    gini_bau = calculate_average_gini(years, 'BAU', simulations)
    gini_m1 = calculate_average_gini(years, 'M1', simulations)
    gini_m2 = calculate_average_gini(years, 'M2', simulations)
    gini_m2plus = calculate_average_gini(years, 'M2+', simulations)
    
    # 绘制基尼系数变化图
    plt.figure(figsize=(12, 7))
    
    # 绘制线条
    plt.plot(year_range, gini_bau, marker='o', linestyle='-', 
             linewidth=2, markersize=8, label='BAU (基准情景)', color='gray')
    plt.plot(year_range, gini_m1, marker='s', linestyle='--', 
             linewidth=2, markersize=8, label='M1 (标准市场)', color='blue')
    plt.plot(year_range, gini_m2, marker='^', linestyle='-.', 
             linewidth=2, markersize=8, label='M2 (普惠市场)', color='green')
    plt.plot(year_range, gini_m2plus, marker='d', linestyle=':', 
             linewidth=2, markersize=8, label='M2+ (强化普惠)', color='red')
    
    # 设置图表属性
    plt.xlabel('年份', fontsize=12, fontweight='bold')
    plt.ylabel('区域间农户收入基尼系数', fontsize=12, fontweight='bold')
    plt.title('不同政策情景下区域间农户收入基尼系数变化趋势 (模拟)', fontsize=14, fontweight='bold', pad=20)
    
    plt.legend(loc='best', fontsize=10)
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.ylim(0.35, 0.41)  # 根据文档图表设置y轴范围
    
    # 添加横纵轴标签
    plt.xticks(year_range, rotation=45)
    
    # 在图表上标注最终值
    for i, (year, value) in enumerate(zip(year_range, gini_bau)):
        if i == years-1:  # 只在最后一年添加标签
            plt.text(year, value+0.001, f'{value:.3f}', ha='center', fontsize=9)
    for i, (year, value) in enumerate(zip(year_range, gini_m1)):
        if i == years-1:
            plt.text(year, value+0.001, f'{value:.3f}', ha='center', fontsize=9)
    for i, (year, value) in enumerate(zip(year_range, gini_m2)):
        if i == years-1:
            plt.text(year, value+0.001, f'{value:.3f}', ha='center', fontsize=9)
    for i, (year, value) in enumerate(zip(year_range, gini_m2plus)):
        if i == years-1:
            plt.text(year, value+0.001, f'{value:.3f}', ha='center', fontsize=9)
    
    plt.tight_layout()
    
    # 保存图表
    plt.savefig('gini_coefficient_simulation.png', dpi=300, bbox_inches='tight')
    print("图表已保存为: gini_coefficient_simulation.png")
    
    plt.show()
    
    # 输出结果表格
    print("\n模拟结果汇总:")
    print("=" * 85)
    print(f"{'年份':<6} {'BAU':<10} {'M1':<10} {'M2':<10} {'M2+':<10} {'M2相比BAU下降':<12} {'M2+相比BAU下降':<12}")
    print("-" * 85)
    
    for i in range(years):
        year = year_range[i]
        gini_bau_val = gini_bau[i]
        gini_m1_val = gini_m1[i]
        gini_m2_val = gini_m2[i]
        gini_m2plus_val = gini_m2plus[i]
        m2_reduction = gini_bau_val - gini_m2_val
        m2plus_reduction = gini_bau_val - gini_m2plus_val
        
        print(f"{year:<6} {gini_bau_val:.4f}    {gini_m1_val:.4f}    {gini_m2_val:.4f}    {gini_m2plus_val:.4f}    {m2_reduction:.4f}         {m2plus_reduction:.4f}")
    
    print("=" * 85)
    
    # 计算总改善效果
    print("\n基尼系数改善效果分析:")
    print("-" * 40)
    
    # 第1年与第10年的变化
    for scenario_name, gini_series in [("BAU", gini_bau), ("M1", gini_m1), ("M2", gini_m2), ("M2+", gini_m2plus)]:
        change = gini_series[-1] - gini_series[0]
        change_pct = change / gini_series[0] * 100
        direction = "上升" if change > 0 else "下降"
        print(f"{scenario_name}: 从 {gini_series[0]:.4f} 到 {gini_series[-1]:.4f}, {direction}了 {abs(change):.4f} ({abs(change_pct):.2f}%)")
    
    # 对比M2、M2+与BAU的最终差异
    m2_final_improvement = gini_bau[-1] - gini_m2[-1]
    m2plus_final_improvement = gini_bau[-1] - gini_m2plus[-1]
    
    print(f"\n最终效果对比（第{year_range[-1]}年）:")
    print(f"M2相比BAU: 基尼系数降低 {m2_final_improvement:.4f}")
    print(f"M2+相比BAU: 基尼系数降低 {m2plus_final_improvement:.4f}")
    print(f"M2+相比M2: 额外降低 {m2plus_final_improvement - m2_final_improvement:.4f}")

if __name__ == "__main__":
    main()
    
    # 可选：运行单次模拟查看随机波动
    print("\n" + "="*60)
    print("单次模拟结果（显示随机波动）:")
    print("="*60)
    
    years = 10
    year_range = list(range(2026, 2026 + years))
    
    # 运行单次模拟
    gini_bau_single = simulate_gini_coefficient(years, 'BAU', seed=123)
    gini_m1_single = simulate_gini_coefficient(years, 'M1', seed=123)
    gini_m2_single = simulate_gini_coefficient(years, 'M2', seed=123)
    gini_m2plus_single = simulate_gini_coefficient(years, 'M2+', seed=123)
    
    # 绘制单次模拟结果
    plt.figure(figsize=(12, 6))
    plt.plot(year_range, gini_bau_single, marker='o', linestyle='-', label='BAU')
    plt.plot(year_range, gini_m1_single, marker='s', linestyle='--', label='M1 (标准市场)')
    plt.plot(year_range, gini_m2_single, marker='^', linestyle='-.', label='M2 (普惠市场)')
    plt.plot(year_range, gini_m2plus_single, marker='d', linestyle=':', label='M2+ (强化普惠)')
    plt.xlabel('年份')
    plt.ylabel('区域间农户收入基尼系数')
    plt.title('不同政策情景下区域间农户收入基尼系数变化 (单次模拟)')
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.ylim(0.35, 0.41)
    plt.tight_layout()
    plt.show()
