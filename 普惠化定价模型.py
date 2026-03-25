import numpy as np
import pandas as pd

def calculate_alpha(payment_ability_index, national_baseline=1.0, k=0.5):
    """
    计算需求侧支付能力调节系数 α_i。
    基于Logistic函数，将支付能力指数映射到(0, 1]区间。
    公式: α_i = 1 / (1 + exp(-k * (payment_ability_index - national_baseline)))
    
    参数:
        payment_ability_index: 购买方省份的综合支付能力指数（例如，基于人均可支配收入和财政健康度）。
        national_baseline: 全国基准指数。
        k: 调节因子，控制函数曲线形状。
    返回:
        alpha: 支付能力调节系数。
    """
    # 使用Logistic函数计算
    alpha = 1 / (1 + np.exp(-k * (payment_ability_index - national_baseline)))
    # 确保结果在(0,1]区间，实际计算中可通过参数k和基准值调整
    return alpha

def calculate_beta(prosperity_index, gamma=0.3):
    """
    计算供给侧普惠发展调节系数 β_j。
    基于供给方省份的普惠发展指数，通过归一化处理得到不小于1的系数。
    简化公式: β_j = 1 + gamma * prosperity_index
    
    参数:
        prosperity_index: 供给方省份的普惠发展指数（基于农村收入、脱贫县占比、小农户比例等）。
        gamma: 政策调节系数，决定加成幅度。
    返回:
        beta: 普惠发展调节系数 (>=1)。
    """
    beta = 1 + gamma * prosperity_index
    return beta

def final_carbon_price(P0_j, alpha_i, beta_j):
    """
    计算普惠化最终碳汇价格。
    公式: P_final_ij = alpha_i * beta_j * P0_j
    
    参数:
        P0_j: 供给省份j的碳汇影子价格（元/吨）。
        alpha_i: 购买省份i的支付能力调节系数。
        beta_j: 供给省份j的普惠发展调节系数。
    返回:
        P_final_ij: 最终交易价格（元/吨）。
    """
    P_final_ij = alpha_i * beta_j * P0_j
    return P_final_ij

# 示例：模拟黑（黑龙江）-粤（广东）交易
if __name__ == "__main__":
    # 基础数据（模拟值）
    P0_hlj = 200  # 黑龙江省影子价格，单位：元/吨
    # 假设指数（已处理，可直接用于公式）
    alpha_gd = 0.95  # 广东省支付能力调节系数（根据其经济数据计算得出）
    beta_hlj = 1.10  # 黑龙江省普惠发展调节系数（根据其发展数据计算得出）
    
    # 计算最终价格
    final_price = final_carbon_price(P0_hlj, alpha_gd, beta_hlj)
    print(f"黑龙江省与广东省交易的碳汇最终价格为: {final_price:.2f} 元/吨")
    
    # 假设黑龙江省出售5万吨碳汇
    carbon_credit_amount = 50000  # 吨
    total_transaction_value = final_price * carbon_credit_amount
    print(f"交易总额为: {total_transaction_value / 1e6:.3f} 百万元")
