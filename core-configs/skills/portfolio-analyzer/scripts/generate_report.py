# -*- coding: utf-8 -*-
"""
持仓分析报告生成脚本
根据用户提供的证券账户数据生成汇总分析和可视化图表
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from datetime import datetime
import os
import sys

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False

def generate_portfolio_report(holdings_data, account_cash, account_total_assets, output_base_dir):
    """
    生成持仓分析报告
    
    Parameters:
    -----------
    holdings_data : list of dict
        持仓数据列表，每个dict包含：排名、标的、账户、类型、市值、盈亏额、盈亏比例
    account_cash : dict
        各账户现金余额，如：{"中信建投": 84.64, ...}
    account_total_assets : dict
        各账户总资产，如：{"中信建投": 530310.94, ...}
    output_base_dir : str
        输出基础目录路径
    """
    
    # 数据处理
    df = pd.DataFrame(holdings_data)
    df['成本'] = df['市值'] - df['盈亏额']
    
    # 汇总计算
    total_etf = df[df['类型'] == 'ETF']['市值'].sum()
    total_stock = df[df['类型'] == '股票']['市值'].sum()
    total_cash = sum(account_cash.values())
    total_market_value = df['市值'].sum()
    total_assets = total_market_value + total_cash
    
    total_cost = df['成本'].sum()
    total_pnl = df['盈亏额'].sum()
    total_pnl_pct = (total_pnl / total_cost) * 100
    
    account_market = df.groupby('账户')['市值'].sum().to_dict()
    
    # 创建日期文件夹
    today = datetime.now().strftime('%Y-%m-%d')
    output_dir = os.path.join(output_base_dir, today)
    os.makedirs(output_dir, exist_ok=True)
    
    # 生成Excel报告
    excel_file = os.path.join(output_dir, f'持仓汇总_{today}.xlsx')
    
    with pd.ExcelWriter(excel_file, engine='openpyxl') as writer:
        # Sheet 1: 持仓明细（按市值排序）
        detail_df = df[['排名', '标的', '账户', '类型', '市值', '盈亏额', '盈亏比例']].copy()
        detail_df['盈亏额'] = detail_df['盈亏额'].apply(lambda x: f"{x:,.2f}" if x < 0 else f"+{x:,.2f}")
        detail_df['盈亏比例'] = detail_df['盈亏比例'].apply(lambda x: f"{x:.2f}%" if x < 0 else f"+{x:.2f}%")
        detail_df['市值'] = detail_df['市值'].apply(lambda x: f"{x:,.2f}")
        detail_df.to_excel(writer, sheet_name='持仓明细', index=False)
        
        # Sheet 2: 账户汇总
        account_summary = []
        for acc in account_total_assets.keys():
            market = account_market.get(acc, 0)
            cash = account_cash.get(acc, 0)
            total = account_total_assets[acc]
            account_summary.append({
                '账户': acc,
                '股票市值': market,
                '现金': cash,
                '总资产': total,
                '占比': f'{total/total_assets*100:.2f}%'
            })
        pd.DataFrame(account_summary).to_excel(writer, sheet_name='账户汇总', index=False)
    
    # 生成图表
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    
    # 图1: 资产配置饼图
    labels1 = ['ETF', '股票', '现金']
    sizes1 = [total_etf, total_stock, total_cash]
    colors1 = ['#FF6B6B', '#4ECDC4', '#45B7D1']
    axes[0, 0].pie(sizes1, labels=labels1, colors=colors1, autopct='%1.1f%%', 
                   shadow=True, startangle=90, textprops={'fontsize': 11})
    axes[0, 0].set_title('资产配置分布', fontsize=13, fontweight='bold')
    
    # 图2: 各账户资产占比
    account_names = list(account_total_assets.keys())
    account_values = [account_total_assets[acc] for acc in account_names]
    colors2 = ['#96CEB4', '#FFEAA7', '#DDA0DD']
    axes[0, 1].pie(account_values, labels=account_names, colors=colors2, autopct='%1.1f%%',
                   shadow=True, startangle=90, textprops={'fontsize': 11})
    axes[0, 1].set_title('各账户资产分布', fontsize=13, fontweight='bold')
    
    # 图3: 成本vs市值柱状图
    x_labels = df['标的'].tolist()
    costs = df['成本'].tolist()
    market_values = df['市值'].tolist()
    pnl = df['盈亏额'].tolist()
    
    x_pos = range(len(x_labels))
    bar_width = 0.6
    
    for i, (cost, mv, p) in enumerate(zip(costs, market_values, pnl)):
        if p >= 0:  # 盈利
            axes[1, 0].bar(i, cost, bar_width, color='#95A5A6', alpha=0.8)
            axes[1, 0].bar(i, p, bar_width, bottom=cost, color='#E74C3C', alpha=0.9)
        else:  # 亏损
            axes[1, 0].bar(i, mv, bar_width, color='#27AE60', alpha=0.9)
            axes[1, 0].bar(i, abs(p), bar_width, bottom=mv, color='#95A5A6', alpha=0.5)
    
    axes[1, 0].set_xticks(x_pos)
    axes[1, 0].set_xticklabels(x_labels, rotation=45, ha='right', fontsize=9)
    axes[1, 0].set_ylabel('金额 (元)', fontsize=11)
    axes[1, 0].set_title('成本 vs 市值对比 (按市值排序)', fontsize=13, fontweight='bold')
    
    gray_patch = mpatches.Patch(color='#95A5A6', label='成本/亏损部分')
    red_patch = mpatches.Patch(color='#E74C3C', label='盈利(红色=超出成本)')
    green_patch = mpatches.Patch(color='#27AE60', label='当前市值(绿色=亏损标的)')
    axes[1, 0].legend(handles=[gray_patch, red_patch, green_patch], loc='upper right', fontsize=9)
    
    # 图4: 隐藏
    axes[1, 1].axis('off')
    
    plt.tight_layout()
    chart_file = os.path.join(output_dir, f'持仓分析图表_{today}.png')
    plt.savefig(chart_file, dpi=150, bbox_inches='tight', facecolor='white')
    plt.close()
    
    return {
        'output_dir': output_dir,
        'excel_file': excel_file,
        'chart_file': chart_file,
        'total_assets': total_assets,
        'total_pnl': total_pnl,
        'total_pnl_pct': total_pnl_pct
    }

if __name__ == '__main__':
    # 示例数据
    holdings_data = [
        {"排名": 1, "标的": "黄金ETF华安", "账户": "中信建投", "类型": "ETF", "市值": 149310.00, "盈亏额": 26860.00, "盈亏比例": 21.94},
        {"排名": 2, "标的": "宁波银行", "账户": "中信建投", "类型": "股票", "市值": 103428.00, "盈亏额": 9690.00, "盈亏比例": 10.34},
        # ... 更多数据
    ]
    
    account_cash = {"中信建投": 84.64, "东莞证券": 0.07, "华西证券": 23413.13}
    account_total_assets = {"中信建投": 530310.94, "东莞证券": 115895.07, "华西证券": 100393.53}
    output_base_dir = r"D:\桌面\文件\自学\项目文件\WorkBuddy\workplace\持仓分析报告"
    
    result = generate_portfolio_report(holdings_data, account_cash, account_total_assets, output_base_dir)
    print(f"报告已生成: {result['output_dir']}")
