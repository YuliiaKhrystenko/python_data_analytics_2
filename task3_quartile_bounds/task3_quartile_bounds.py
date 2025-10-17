import pandas as pd

# Економічні дані з часовими індексами
url = "https://raw.githubusercontent.com/datasets/gdp/master/data/gdp.csv"
df = pd.read_csv(url)

# Вибираємо лише дані по Україні
df_ua = df[df["Country Name"] == "Ukraine"][["Year", "Value"]]
df_ua = df_ua.set_index("Year")

# Розрахунок квартилів
q1 = df_ua.quantile(0.25)
q3 = df_ua.quantile(0.75)
iqr = q3 - q1

# Обчислення нижньої та верхньої межі квартилів
lower_bound = q1 - 1.5 * iqr
upper_bound = q3 + 1.5 * iqr

print("Квартильний аналіз для ВВП України:")
print(f"Перший квартиль (Q1): {q1['Value']:.2f}")
print(f"Третій квартиль (Q3): {q3['Value']:.2f}")
print(f"Інтерквартильний розмах (IQR): {iqr['Value']:.2f}")
print(f"Нижня межа: {lower_bound['Value']:.2f}")
print(f"Верхня межа: {upper_bound['Value']:.2f}")

result = pd.DataFrame({
    "Показник": ["Q1", "Q3", "IQR", "Нижня межа", "Верхня межа"],
    "Значення": [
        q1["Value"], q3["Value"], iqr["Value"],
        lower_bound["Value"], upper_bound["Value"]
    ]
})
result.to_excel("quartile_bounds_ua.xlsx", index=False)
print("\n Файл 'quartile_bounds_ua.xlsx' створено успішно!")