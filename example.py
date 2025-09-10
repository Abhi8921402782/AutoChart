import pandas as pd
from charts import AutoChart

# Sample dataset
data = {
    "Category": ["A", "B", "A", "C", "B", "A"],
    "Sales": [10, 20, 15, 25, 30, 5],
    "Profit": [2, 5, 3, 7, 8, 1]
}
df = pd.DataFrame(data)

# Auto chart
chart = AutoChart(df)
print(chart.suggest_chart())
