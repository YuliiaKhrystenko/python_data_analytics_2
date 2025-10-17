import pandas as pd

# Економічні дані з часовими індексами
url = "https://raw.githubusercontent.com/datasets/exchange-rates/master/data/monthly.csv"
df = pd.read_csv(url)

# Перетворення дати в індекс
df["Date"] = pd.to_datetime(df["Date"])
df = df.set_index("Date")

# Видаляємо нечислові колонки (наприклад, 'Country')
numeric_df = df.select_dtypes(include=["float", "int"])

# Якщо дані в одному стовпці, групуємо середнє за роками
if numeric_df.shape[1] == 1:
    numeric_df["Year"] = df.index.year
    numeric_df = numeric_df.groupby("Year").mean()

# Обчислення матриці кореляції
corr_matrix = numeric_df.corr()

# Вивід у консоль
print("Матриця кореляцій між числовими показниками:")
print(corr_matrix)

# Збереження результату
corr_matrix.to_excel("correlation_matrix.xlsx")
print("\n Файл 'correlation_matrix.xlsx' створено успішно!")
