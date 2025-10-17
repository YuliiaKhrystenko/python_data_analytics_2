import pandas as pd

# Економічні дані
gdp_url = "https://raw.githubusercontent.com/datasets/gdp/master/data/gdp.csv"
fx_url = "https://datahub.io/core/exchange-rates/r/monthly.csv"

gdp = pd.read_csv(gdp_url)
fx = pd.read_csv(fx_url)

# ВВП України
gdp_ua = gdp[gdp["Country Name"] == "Ukraine"][["Year", "Value"]]
gdp_ua = gdp_ua.set_index("Year")

# Курс валюти (Australia — оскільки в датасеті немає України)
fx_country = fx[fx["Country"] == "Australia"][["Date", "Exchange rate"]].copy()
fx_country["Exchange rate"] = pd.to_numeric(fx_country["Exchange rate"], errors="coerce")
fx_country = fx_country.dropna(subset=["Exchange rate"])
fx_country["Year"] = pd.to_datetime(fx_country["Date"]).dt.year

# Групуємо за роками і обчислюємо середній курс
fx_country = fx_country.groupby("Year", as_index=True)["Exchange rate"].mean().to_frame()
fx_country = fx_country.rename(columns={"Exchange rate": "USD_AUD"})

# З’єднуємо по роках 
merged = gdp_ua.join(fx_country, how="inner")

# Розрахунок кореляції
if not merged.empty:
    correlation = merged["Value"].corr(merged["USD_AUD"])
    print("Коефіцієнт кореляції між ВВП України та курсом USD→AUD:")
    print(f"{correlation:.4f}")

    pd.DataFrame({"Correlation": [correlation]}).to_excel("cross_dataframe_correlation.xlsx", index=False)
    print("\n Файл 'cross_dataframe_correlation.xlsx' створено успішно!")
else:
    print("Немає спільних років між ВВП України та валютними даними. Дані не збережено.")
