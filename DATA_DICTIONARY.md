# 数据字典

## 基础行情数据

| 字段名 | 类型 | 说明 | 更新频率 |
|-------|------|------|----------|
| stock_code | String | 股票代码 | 静态 |
| stock_name | String | 股票名称 | 静态 |
| current_price | Decimal | 当前股价 | 实时 |
| volume | Long | 成交量 | 实时 |
| turnover | Decimal | 成交额 | 实时 |
| pe_ratio | Decimal | 市盈率 | 日更 |
| pb_ratio | Decimal | 市净率 | 日更 |
| ps_ratio | Decimal | 市销率 | 日更 |
| pcf_ratio | Decimal | 市现率 | 日更 |
| market_cap | Long | 市值 | 日更 |
| daily_change | Decimal | 涨跌幅% | 实时 |
| highest_52w | Decimal | 52周高 | 日更 |
| lowest_52w | Decimal | 52周低 | 日更 |

## 财务指标数据

| 字段名 | 类型 | 说明 | 更新频率 |
|-------|------|------|----------|
| revenue | Long | 营收 (元) | 季度 |
| net_profit | Long | 净利润 (元) | 季度 |
| gross_profit | Long | 毛利 (元) | 季度 |
| operating_profit | Long | 营业利润 (元) | 季度 |
| roe | Decimal | 净资产收益率% | 季度 |
| roa | Decimal | 资产收益率% | 季度 |
| roic | Decimal | 投资资本收益率% | 季度 |
| eps | Decimal | 每股收益 (元) | 季度 |
| total_assets | Long | 总资产 (元) | 季度 |
| total_equity | Long | 总股东权益 (元) | 季度 |
| debt_ratio | Decimal | 资产负债率% | 季度 |
| current_ratio | Decimal | 流动比率 | 季度 |
| quick_ratio | Decimal | 速动比率 | 季度 |
| cash_flow | Long | 经营现金流 (元) | 季度 |
| gross_margin | Decimal | 毛利率% | 季度 |
| net_margin | Decimal | 净利率% | 季度 |
| asset_turnover | Decimal | 资产周转率 | 季度 |
| revenue_yoy | Decimal | 营收同比增长% | 季度 |
| profit_yoy | Decimal | 净利同比增长% | 季度 |

## 技术指标数据

| 字段名 | 类型 | 说明 | 计算周期 |
|-------|------|------|----------|
| ma5 | Decimal | 5日均线 | 日 |
| ma10 | Decimal | 10日均线 | 日 |
| ma20 | Decimal | 20日均线 | 日 |
| ma60 | Decimal | 60日均线 | 日 |
| ma120 | Decimal | 120日均线 | 日 |
| ma250 | Decimal | 250日均线 | 日 |
| macd | Decimal | MACD值 | 日 |
| macd_signal | Decimal | MACD信号线 | 日 |
| macd_hist | Decimal | MACD柱状图 | 日 |
| rsi14 | Decimal | RSI(14) | 日 |
| kdjk | Decimal | KDJ的K值 | 日 |
| kdjd | Decimal | KDJ的D值 | 日 |
| kdjj | Decimal | KDJ的J值 | 日 |
| boll_up | Decimal | 布林带上轨 | 日 |
| boll_mid | Decimal | 布林带中轨 | 日 |
| boll_down | Decimal | 布林带下轨 | 日 |
| atr | Decimal | ATR波动率 | 日 |
| obv | Long | OBV成交量指标 | 日 |
| adx | Decimal | ADX趋势强度 | 日 |

## 估值数据

| 字段名 | 类型 | 说明 | 更新频率 |
|-------|------|------|----------|
| peg_ratio | Decimal | PEG比率 | 月 |
| pe_percentile | Decimal | PE分位数(0-100) | 月 |
| pb_percentile | Decimal | PB分位数(0-100) | 月 |
| fair_value | Decimal | 合理价值 (元) | 月 |
| value_range_low | Decimal | 估值区间下限 (元) | 月 |
| value_range_high | Decimal | 估值区间上限 (元) | 月 |
| upside_potential | Decimal | 上升空间% | 月 |
| downside_risk | Decimal | 下行风险% | 月 |

## 评分数据

| 字段名 | 类型 | 范围 | 说明 |
|-------|------|------|------|
| technical_score | Integer | 0-100 | 技术面评分 |
| fundamental_score | Integer | 0-100 | 基本面评分 |
| valuation_score | Integer | 0-100 | 估值评分 |
| risk_score | Integer | 0-100 | 风险评分 |
| overall_score | Decimal | 0-100 | 综合评分 |
| conservative_score | Decimal | 0-100 | 保守型权重评分 |
| balanced_score | Decimal | 0-100 | 平衡型权重评分 |
| aggressive_score | Decimal | 0-100 | 激进型权重评分 |
| recommendation_level | String | 1-5星 | 推荐等级 |

## 风险数据

| 字段名 | 类型 | 说明 | 更新频率 |
|-------|------|------|----------|
| financial_risk | Integer | 财务风险评分 (0-30) | 季度 |
| business_risk | Integer | 业务风险评分 (0-25) | 月 |
| policy_risk | Integer | 政策风险评分 (0-20) | 月 |
| market_risk | Integer | 市场风险评分 (0-15) | 日 |
| sentiment_risk | Integer | 舆情风险评分 (0-10) | 日 |
| total_risk | Integer | 总风险评分 (0-100) | 日 |
| risk_level | String | 风险等级 | 日 |
| negative_news_count | Integer | 负面新闻数 | 日 |
| litigation_count | Integer | 诉讼纠纷数 | 日 |
| major_shareholder_reduction | Boolean | 大股东减持 | 日 |

## 增长指标

| 字段名 | 类型 | 说明 | 更新频率 |
|-------|------|------|----------|
| revenue_cagr_3y | Decimal | 3年营收CAGR% | 季度 |
| profit_cagr_3y | Decimal | 3年净利CAGR% | 季度 |
| eps_cagr_3y | Decimal | 3年EPS CAGR% | 季度 |
| revenue_growth_rate | Decimal | 营收增长率% | 季度 |
| profit_growth_rate | Decimal | 净利增长率% | 季度 |
| industry_avg_growth | Decimal | 行业平均增长% | 季度 |
| growth_persistence | Decimal | 增长持续性评分 | 季度 |

## 竞争力指标

| 字段名 | 类型 | 说明 | 更新频率 |
|-------|------|------|----------|
| market_share | Decimal | 市场占有率% | 季度 |
| brand_value | Long | 品牌价值 (元) | 年 |
| customer_concentration | Decimal | 客户集中度% | 季度 |
| industry_rank | Integer | 行业排名 | 季度 |
| competitive_score | Integer | 竞争力评分 (0-100) | 季度 |
| moat_strength | String | 护城河强度 | 年 |

## 管理质量

| 字段名 | 类型 | 说明 | 更新频率 |
|-------|------|------|----------|
| management_quality_score | Integer | 管理质量评分 | 年 |
| ceo_tenure | Integer | CEO任期 (年) | 年 |
| executive_compensation | Long | 高管薪酬 (元) | 年 |
| related_party_transaction | Boolean | 关联交易 | 季度 |
| dividend_payout_ratio | Decimal | 分红比例% | 年 |
| governance_score | Integer | 治理评分 | 年 |
