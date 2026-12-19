# Day 1 – Data quality summary

CSV files discovered: 10

## 1788499980509-304c1255-08_investor_transactions (1).csv
- Shape: (32778, 13)
- Dtypes: {'investor_id': 'object', 'transaction_date': 'object', 'amfi_code': 'int64', 'transaction_type': 'object', 'amount_inr': 'int64', 'state': 'object', 'city': 'object', 'city_tier': 'object', 'age_group': 'object', 'gender': 'object', 'annual_income_lakh': 'float64', 'payment_mode': 'object', 'kyc_status': 'object'}
- Missing values by column: None
- Duplicate rows: 0

## 1788499982117-e3d6ab98-09_portfolio_holdings.csv
- Shape: (322, 8)
- Dtypes: {'amfi_code': 'int64', 'stock_symbol': 'object', 'stock_name': 'object', 'sector': 'object', 'weight_pct': 'float64', 'market_value_cr': 'float64', 'current_price_inr': 'float64', 'portfolio_date': 'object'}
- Missing values by column: None
- Duplicate rows: 0

## 1788499982615-f9647ab2-10_benchmark_indices.csv
- Shape: (8050, 3)
- Dtypes: {'date': 'object', 'index_name': 'object', 'close_value': 'float64'}
- Missing values by column: None
- Duplicate rows: 0

## 1788499983024-b042c300-01_fund_master.csv
- Shape: (40, 15)
- Dtypes: {'amfi_code': 'int64', 'fund_house': 'object', 'scheme_name': 'object', 'category': 'object', 'sub_category': 'object', 'plan': 'object', 'launch_date': 'object', 'benchmark': 'object', 'expense_ratio_pct': 'float64', 'exit_load_pct': 'float64', 'min_sip_amount': 'int64', 'min_lumpsum_amount': 'int64', 'fund_manager': 'object', 'risk_category': 'object', 'sebi_category_code': 'object'}
- Missing values by column: None
- Duplicate rows: 0

## 1788499983331-4389156d-02_nav_history.csv
- Shape: (46000, 3)
- Dtypes: {'amfi_code': 'int64', 'date': 'object', 'nav': 'float64'}
- Missing values by column: None
- Duplicate rows: 0

## 1788499984134-b0cbf625-03_aum_by_fund_house.csv
- Shape: (90, 5)
- Dtypes: {'date': 'object', 'fund_house': 'object', 'aum_lakh_crore': 'float64', 'aum_crore': 'int64', 'num_schemes': 'int64'}
- Missing values by column: None
- Duplicate rows: 0

## 1788499984405-d702a6c6-04_monthly_sip_inflows.csv
- Shape: (48, 6)
- Dtypes: {'month': 'object', 'sip_inflow_crore': 'int64', 'active_sip_accounts_crore': 'float64', 'new_sip_accounts_lakh': 'float64', 'sip_aum_lakh_crore': 'float64', 'yoy_growth_pct': 'float64'}
- Missing values by column: {'yoy_growth_pct': 12}
- Duplicate rows: 0

## 1788499984721-4b860901-05_category_inflows.csv
- Shape: (144, 3)
- Dtypes: {'month': 'object', 'category': 'object', 'net_inflow_crore': 'float64'}
- Missing values by column: None
- Duplicate rows: 0

## 1788499985036-da4a0c4a-06_industry_folio_count.csv
- Shape: (21, 6)
- Dtypes: {'month': 'object', 'total_folios_crore': 'float64', 'equity_folios_crore': 'float64', 'debt_folios_crore': 'float64', 'hybrid_folios_crore': 'float64', 'others_folios_crore': 'float64'}
- Missing values by column: None
- Duplicate rows: 0

## 1788499985420-bb134abf-07_scheme_performance.csv
- Shape: (40, 19)
- Dtypes: {'amfi_code': 'int64', 'scheme_name': 'object', 'fund_house': 'object', 'category': 'object', 'plan': 'object', 'return_1yr_pct': 'float64', 'return_3yr_pct': 'float64', 'return_5yr_pct': 'float64', 'benchmark_3yr_pct': 'float64', 'alpha': 'float64', 'beta': 'float64', 'sharpe_ratio': 'float64', 'sortino_ratio': 'float64', 'std_dev_ann_pct': 'float64', 'max_drawdown_pct': 'float64', 'aum_crore': 'int64', 'expense_ratio_pct': 'float64', 'morningstar_rating': 'int64', 'risk_grade': 'object'}
- Missing values by column: None
- Duplicate rows: 0

## Fund master exploration
- Unique fund houses (10): ['Aditya Birla Sun Life MF', 'Axis Mutual Fund', 'DSP Mutual Fund', 'HDFC Mutual Fund', 'ICICI Prudential MF', 'Kotak Mahindra MF', 'Mirae Asset MF', 'Nippon India MF', 'SBI Mutual Fund', 'UTI Mutual Fund']
- Unique categories (2): ['Debt', 'Equity']
- Unique sub-categories (12): ['ELSS', 'Flexi Cap', 'Gilt', 'Index', 'Index/ETF', 'Large & Mid Cap', 'Large Cap', 'Liquid', 'Mid Cap', 'Short Duration', 'Small Cap', 'Value']
- risk grades: column not found (checked risk_grade, risk, riskometer, risk_level)

## AMFI scheme-code validation
- Fund master scheme-code column: `amfi_code`
- NAV history scheme-code column: `amfi_code`
- Unique codes in fund_master: 40
- Unique codes in nav_history: 40
- Codes in fund_master absent from nav_history: 0
- Missing codes: None
- Result: PASS
