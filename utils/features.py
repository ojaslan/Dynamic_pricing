import numpy as np

def create_features(df):
    df["demand_supply_ratio"] = df["demand"] / (df["inventory"] + 1)
    df["price_gap"] = df["base_price"] - df["competitor_price"]
    df["high_demand_flag"] = (df["demand"] > 300).astype(int)
    df["is_raining"] = df["weather"].apply(lambda x: 1 if x in ["rain", "storm"] else 0)
    df["market_noise"] = np.random.normal(0, 1, len(df))
    return df