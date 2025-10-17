import pandas as pd

# Імпорт двох датафреймів з економічними даними (ВВП і курс валют)
gdp_url = "https://raw.githubusercontent.com/datasets/gdp/master/data/gdp.csv"
fx_url = "https://raw.githubusercontent.com/datasets/exchange-rates/master/data/monthly.csv"

gdp = pd.read_csv(gdp_url)
fx = pd.read_csv(fx_url)

# ВВП України
gdp_ua = gdp[gdp["Country Name"] == "Ukraine"][["Year", "Value"]].set_index("Year")

# Середній курс австралійського долара за рік
fx_aus = fx[fx["Country"] == "Australia"].copy()
fx_aus["Date"] = pd.to_datetime(fx_aus["Date"])
fx_aus["Year"] = fx_aus["Date"].dt.year
fx_year = fx_aus.groupby("Year")["Exchange rate"].mean().to_frame(name="AUD_rate")

merged = gdp_ua.join(fx_year, how="inner")

# Обчислюємо середнє значення
merged["Average"] = merged.mean(axis=1)

print("Об’єднані дані по роках (ВВП та курс AUD):")
print(merged.head())

merged.to_excel("merged_average.xlsx")
print("\n Файл merged_average.xlsx створено успішно!")
