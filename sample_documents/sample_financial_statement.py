import pandas as pd
from datetime import datetime

# Create a sample financial statement in Excel format
def create_sample_financial_data():
    # Income Statement Data
    income_statement = {
        'Item': [
            'Revenue',
            'Cost of Goods Sold',
            'Gross Profit',
            'Salaries and Benefits',
            'Marketing Expenses',
            'Administrative Expenses',
            'Total Operating Expenses',
            'Operating Income',
            'Interest Income',
            'Interest Expense',
            'Net Income Before Tax',
            'Tax Expense',
            'Net Income'
        ],
        '2023': [
            1250000,
            -750000,
            500000,
            -120000,
            -80000,
            -45000,
            -245000,
            255000,
            15000,
            -8000,
            262000,
            -65500,
            196500
        ],
        '2022': [
            1100000,
            -660000,
            440000,
            -110000,
            -75000,
            -40000,
            -225000,
            215000,
            12000,
            -6000,
            221000,
            -55250,
            165750
        ]
    }
    
    # Balance Sheet Data
    balance_sheet = {
        'Item': [
            'ASSETS',
            'Current Assets',
            'Cash and Cash Equivalents',
            'Accounts Receivable',
            'Inventory',
            'Total Current Assets',
            'Non-Current Assets',
            'Property, Plant & Equipment',
            'Intangible Assets',
            'Total Non-Current Assets',
            'TOTAL ASSETS',
            '',
            'LIABILITIES',
            'Current Liabilities',
            'Accounts Payable',
            'Short-term Debt',
            'Total Current Liabilities',
            'Non-Current Liabilities',
            'Long-term Debt',
            'Total Non-Current Liabilities',
            'TOTAL LIABILITIES',
            '',
            'EQUITY',
            'Share Capital',
            'Retained Earnings',
            'TOTAL EQUITY',
            'TOTAL LIABILITIES & EQUITY'
        ],
        '2023': [
            '',
            '',
            450000,
            180000,
            220000,
            850000,
            '',
            680000,
            120000,
            800000,
            1650000,
            '',
            '',
            '',
            95000,
            50000,
            145000,
            '',
            280000,
            280000,
            425000,
            '',
            '',
            500000,
            725000,
            1225000,
            1650000
        ],
        '2022': [
            '',
            '',
            380000,
            165000,
            195000,
            740000,
            '',
            620000,
            110000,
            730000,
            1470000,
            '',
            '',
            '',
            85000,
            45000,
            130000,
            '',
            320000,
            320000,
            450000,
            '',
            '',
            500000,
            520000,
            1020000,
            1470000
        ]
    }
    
    # Cash Flow Statement Data
    cash_flow = {
        'Item': [
            'OPERATING ACTIVITIES',
            'Net Income',
            'Depreciation',
            'Changes in Working Capital',
            'Accounts Receivable',
            'Inventory',
            'Accounts Payable',
            'Net Cash from Operating Activities',
            '',
            'INVESTING ACTIVITIES',
            'Capital Expenditures',
            'Asset Purchases',
            'Net Cash from Investing Activities',
            '',
            'FINANCING ACTIVITIES',
            'Debt Repayment',
            'Dividend Payments',
            'Net Cash from Financing Activities',
            '',
            'Net Change in Cash',
            'Cash at Beginning of Year',
            'Cash at End of Year'
        ],
        '2023': [
            '',
            189000,
            45000,
            '',
            -15000,
            -25000,
            10000,
            204000,
            '',
            '',
            -105000,
            -15000,
            -120000,
            '',
            '',
            -40000,
            -14000,
            -54000,
            '',
            30000,
            380000,
            450000
        ],
        '2022': [
            '',
            165750,
            42000,
            '',
            -12000,
            -18000,
            8000,
            185750,
            '',
            '',
            -95000,
            -12000,
            -107000,
            '',
            '',
            -35000,
            -12000,
            -47000,
            '',
            31750,
            348250,
            380000
        ]
    }
    
    # Create Excel file with multiple sheets
    with pd.ExcelWriter('sample_documents/TechCorp_Financial_Statement_2023.xlsx', engine='openpyxl') as writer:
        pd.DataFrame(income_statement).to_excel(writer, sheet_name='Income Statement', index=False)
        pd.DataFrame(balance_sheet).to_excel(writer, sheet_name='Balance Sheet', index=False)
        pd.DataFrame(cash_flow).to_excel(writer, sheet_name='Cash Flow', index=False)
    
    print("Sample financial statement created: TechCorp_Financial_Statement_2023.xlsx")

if __name__ == "__main__":
    create_sample_financial_data()
