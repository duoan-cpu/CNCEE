def calculate_carbon_credit(area, regional_baseline_Bk, carbon_footprint_E, yield_Y):
    """
    计算农户层级的碳汇资产（C_credit）。
    公式: C_credit = A * [B_k - (E_footprint / Y)]
    
    参数:
        area (A): 种植面积（公顷）。
        regional_baseline_Bk: 所在分区的单位面积碳汇基准线（吨CO2e/公顷）。
        carbon_footprint_E: 该地块生产活动的碳排放总量（吨CO2e）。
        yield_Y: 产量（吨）。
    返回:
        carbon_credit: 碳汇资产量（吨CO2e）。
    """
    if yield_Y <= 0:
        return 0  # 避免除零错误
    carbon_intensity = carbon_footprint_E / yield_Y  # 单位产量的碳足迹
    carbon_credit_per_hectare = regional_baseline_Bk - carbon_intensity
    carbon_credit = area * carbon_credit_per_hectare
    # 如果结果为负，则表示未达到基准线，无额外碳汇资产
    return max(0, carbon_credit)

# 示例
if __name__ == "__main__":
    # 假设黑龙江某农户数据（I区：高碳汇低碳足迹区）
    A = 10  # 种植面积 10 公顷
    B_k_I = 0.8  # I区碳汇基准线假设为 0.8 吨CO2e/公顷
    E_total = 12  # 该季总碳排放 12 吨CO2e
    Y_total = 100  # 总产量 100 吨
    
    credit = calculate_carbon_credit(A, B_k_I, E_total, Y_total)
    print(f"该农户产生的碳汇资产为: {credit:.2f} 吨CO2e")
