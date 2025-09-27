
import os
import pandas as pd
from agent import tools

# Create dummy data for testing to avoid dependency on actual files
def setup_module(module):
    """Create dummy CSV files for tests."""
    fixtures_dir = "fixtures"
    if not os.path.exists(fixtures_dir):
        os.makedirs(fixtures_dir)
    
    # Dummy cash data
    cash_data = {
        "month": ["2025-08", "2025-07", "2025-06"],
        "cash_usd": [1000000, 950000, 900000]
    }
    cash_df = pd.DataFrame(cash_data)
    cash_df.to_csv(f"{fixtures_dir}/cash.csv", index=False)
    
    # Dummy fx data
    fx_data = {
        "month": ["2025-08", "2025-07", "2025-06"],
        "entity": ["US", "US", "US"],
        "fx_rate": [1.0, 1.0, 1.0]
    }
    fx_df = pd.DataFrame(fx_data)
    fx_df.to_csv(f"{fixtures_dir}/fx.csv", index=False)
    
    # Dummy actuals data
    actuals_data = {
        "month": ["2025-08", "2025-07", "2025-06"] * 3,
        "entity": ["US"] * 9,
        "account_category": ["Revenue", "COGS", "Opex:Marketing"] * 3,
        "amount": [500000, 200000, 50000, 480000, 190000, 45000, 450000, 180000, 40000]
    }
    actuals_df = pd.DataFrame(actuals_data)
    actuals_df.to_csv(f"{fixtures_dir}/actuals.csv", index=False)
    
    # Dummy budget data
    budget_data = {
        "month": ["2025-08", "2025-07", "2025-06"] * 3,
        "entity": ["US"] * 9,
        "account_category": ["Revenue", "COGS", "Opex:Marketing"] * 3,
        "amount": [480000, 190000, 45000, 460000, 185000, 42000, 440000, 175000, 38000]
    }
    budget_df = pd.DataFrame(budget_data)
    budget_df.to_csv(f"{fixtures_dir}/budget.csv", index=False)

