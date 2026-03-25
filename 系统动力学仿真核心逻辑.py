import numpy as np
import matplotlib.pyplot as plt
import matplotlib

# 设置中文字体，解决中文显示问题
matplotlib.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'Arial Unicode MS']
matplotlib.rcParams['axes.unicode_minus'] = False

def simulate_carbon_market_scenario(years, scenario='M2', initial_adoption_rate=0.1, base_price=200):
    """
    简化版系统动力学模拟：碳汇价格-技术采纳-碳汇供给的反馈循环。
    
    参数:
        years: 模拟年数。
        scenario: 情景，'BAU' (基准), 'M1' (标准市场), 'M2' (普惠市场), 'M2+' (强化普惠)。
        initial_adoption_rate: 初始低碳技术采纳率。
        base_price: 初始碳汇基准价（元/吨）。
    返回:
        时间序列数据。
    """
    # 初始化数组
    adoption_rate = [initial_adoption_rate]
    carbon_price = [base_price]
    carbon_supply = [100]  # 初始碳汇供给量（百万吨）
    farmers_income_index = [100]  # 农户收入指数（基期=100）
    
    for t in range(1, years):
        # --- 1. 价格影响技术采纳（正反馈）---
        # 碳汇价格越高，对农户的激励越大，技术采纳率增长越快
        price_effect = 0.005 * (carbon_price[t-1] / base_price - 1)
        
        # 不同情景下的调节因子
        if scenario == 'BAU':
            policy_effect = 0.0  # 无市场，增长缓慢
            price_volatility = np.random.normal(0, 0.05)  # 随机波动
            new_price = carbon_price[t-1] * (1 + price_volatility)
        elif scenario == 'M1':
            policy_effect = 0.02  # 标准市场有激励
            # M1价格由简单供需决定：供给增加，价格有下行压力
            supply_effect = -0.01 * (carbon_supply[t-1] / 100 - 1)
            new_price = carbon_price[t-1] * (1 + supply_effect + np.random.normal(0, 0.03))
        elif scenario in ['M2', 'M2+']:
            policy_effect = 0.03  # 普惠市场激励更强
            # M2价格受普惠系数调节，波动更平滑
            # 模拟α和β的稳定效应（例如，β系数为弱势产区提供价格支撑）
            alpha = 0.95  # 模拟需求方支付能力系数
            beta = 1.10   # 模拟供给方普惠系数
            # 在普惠模型中，价格下限有一定支撑
            supply_effect = -0.005 * (carbon_supply[t-1] / 100 - 1)
            new_price = max(base_price * 0.8, carbon_price[t-1] * (1 + supply_effect)) * alpha * beta
            if scenario == 'M2+':
                policy_effect = 0.04  # 强化情景，激励效应更大
        
        # 技术采纳率变化：受政策效应和价格效应影响，且有自然增长上限（S型曲线）
        delta_adoption = policy_effect + price_effect
        new_adoption = min(0.8, adoption_rate[t-1] + delta_adoption * adoption_rate[t-1] * (1 - adoption_rate[t-1]))
        adoption_rate.append(new_adoption)
        
        # --- 2. 技术采纳影响碳汇供给 ---
        # 碳汇供给增长与采纳率正相关
        supply_growth = 0.05 * new_adoption
        new_supply = carbon_supply[t-1] * (1 + supply_growth)
        carbon_supply.append(new_supply)
        
        # --- 3. 更新价格 (部分情景下已在上方更新) ---
        if scenario != 'M2' and scenario != 'M2+':
            carbon_price.append(new_price)
        else:
            carbon_price.append(new_price)  # M2情景价格已计算
            
        # --- 4. 计算农户收入指数 ---
        # 收入增长来自碳汇销售和潜在的技术增产，普惠情景下小农户获益更多
        if scenario == 'BAU':
            income_growth = 0.01
        elif scenario == 'M1':
            # M1下，收入增长与碳汇供给和价格相关，但可能不均等
            income_growth = 0.015 + 0.002 * (new_adoption - initial_adoption_rate)
        else:  # M2 或 M2+
            # M2下，由于普惠系数，低收入/小农户获得更高溢价，整体增长更均衡
            income_growth = 0.02 + 0.003 * (new_adoption - initial_adoption_rate)
        
        new_income = farmers_income_index[t-1] * (1 + income_growth)
        farmers_income_index.append(new_income)
    
    return {
        'year': list(range(years)),
        'adoption_rate': adoption_rate,
        'carbon_price': carbon_price,
        'carbon_supply': carbon_supply,
        'farmers_income': farmers_income_index
    }

# 运行模拟
years = 20
results_bau = simulate_carbon_market_scenario(years, scenario='BAU')
results_m1 = simulate_carbon_market_scenario(years, scenario='M1')
results_m2 = simulate_carbon_market_scenario(years, scenario='M2')

# 绘制结果对比图
plt.figure(figsize=(15, 10))

plt.subplot(2, 2, 1)
plt.plot(results_bau['year'], results_bau['adoption_rate'], label='BAU', linewidth=2)
plt.plot(results_m1['year'], results_m1['adoption_rate'], label='M1', linewidth=2)
plt.plot(results_m2['year'], results_m2['adoption_rate'], label='M2', linewidth=2)
plt.xlabel('年份')
plt.ylabel('低碳技术采纳率')
plt.title('不同情景下低碳技术采纳率变化')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.5)

plt.subplot(2, 2, 2)
plt.plot(results_bau['year'], results_bau['carbon_price'], label='BAU', linewidth=2)
plt.plot(results_m1['year'], results_m1['carbon_price'], label='M1', linewidth=2)
plt.plot(results_m2['year'], results_m2['carbon_price'], label='M2', linewidth=2)
plt.xlabel('年份')
plt.ylabel('碳汇价格 (元/吨)')
plt.title('不同情景下碳汇价格变化')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.5)

plt.subplot(2, 2, 3)
plt.plot(results_bau['year'], results_bau['carbon_supply'], label='BAU', linewidth=2)
plt.plot(results_m1['year'], results_m1['carbon_supply'], label='M1', linewidth=2)
plt.plot(results_m2['year'], results_m2['carbon_supply'], label='M2', linewidth=2)
plt.xlabel('年份')
plt.ylabel('碳汇供给量 (指数)')
plt.title('不同情景下碳汇供给量变化')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.5)

plt.subplot(2, 2, 4)
plt.plot(results_bau['year'], results_bau['farmers_income'], label='BAU', linewidth=2)
plt.plot(results_m1['year'], results_m1['farmers_income'], label='M1', linewidth=2)
plt.plot(results_m2['year'], results_m2['farmers_income'], label='M2', linewidth=2)
plt.xlabel('年份')
plt.ylabel('农户收入指数 (基期=100)')
plt.title('不同情景下农户收入变化')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.5)

plt.tight_layout()
plt.show()

# 模拟结果数据展示
print("模拟结果汇总（第20年）：")
print("=" * 60)
print(f"{'情景':<10} {'技术采纳率':<12} {'碳汇价格':<10} {'碳汇供给':<12} {'农户收入':<10}")
print("-" * 60)
print(f"{'BAU':<10} {results_bau['adoption_rate'][-1]:.4f}      {results_bau['carbon_price'][-1]:.2f}      {results_bau['carbon_supply'][-1]:.2f}        {results_bau['farmers_income'][-1]:.2f}")
print(f"{'M1':<10} {results_m1['adoption_rate'][-1]:.4f}      {results_m1['carbon_price'][-1]:.2f}      {results_m1['carbon_supply'][-1]:.2f}        {results_m1['farmers_income'][-1]:.2f}")
print(f"{'M2':<10} {results_m2['adoption_rate'][-1]:.4f}      {results_m2['carbon_price'][-1]:.2f}      {results_m2['carbon_supply'][-1]:.2f}        {results_m2['farmers_income'][-1]:.2f}")
print("=" * 60)

# 计算M2相比BAU的改进百分比
improvement_m2_vs_bau = {
    'adoption_rate': (results_m2['adoption_rate'][-1] - results_bau['adoption_rate'][-1]) / results_bau['adoption_rate'][-1] * 100,
    'carbon_price': (results_m2['carbon_price'][-1] - results_bau['carbon_price'][-1]) / results_bau['carbon_price'][-1] * 100,
    'carbon_supply': (results_m2['carbon_supply'][-1] - results_bau['carbon_supply'][-1]) / results_bau['carbon_supply'][-1] * 100,
    'farmers_income': (results_m2['farmers_income'][-1] - results_bau['farmers_income'][-1]) / results_bau['farmers_income'][-1] * 100
}

print("\nM2（普惠市场）相比BAU（基准情景）的改进：")
print(f"低碳技术采纳率提升: {improvement_m2_vs_bau['adoption_rate']:.1f}%")
print(f"碳汇价格提升: {improvement_m2_vs_bau['carbon_price']:.1f}%")
print(f"碳汇供给量提升: {improvement_m2_vs_bau['carbon_supply']:.1f}%")
print(f"农户收入提升: {improvement_m2_vs_bau['farmers_income']:.1f}%")
