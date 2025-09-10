import pandas as pd
import matplotlib.pyplot as plt

class AutoChart:
    def __init__(self, df: pd.DataFrame):
        self.df = df

    def suggest_chart(self):
        """
        Automatically suggests and generates a suitable chart
        based on dataset type.
        """
        df = self.df.copy()

        # Case 1: If dataset has both numeric & categorical → Bar chart
        num_cols = df.select_dtypes(include=["int64", "float64"]).columns
        cat_cols = df.select_dtypes(include=["object"]).columns

        if len(cat_cols) > 0 and len(num_cols) > 0:
            x, y = cat_cols[0], num_cols[0]
            df.groupby(x)[y].mean().plot(kind="bar", figsize=(7,5))
            plt.title(f"Bar Chart: {y} by {x}")
            plt.xlabel(x)
            plt.ylabel(y)
            plt.show()
            return "Bar Chart suggested ✅"

        # Case 2: If only numeric columns → Correlation Heatmap
        if len(num_cols) > 1:
            corr = df[num_cols].corr()
            plt.imshow(corr, cmap="coolwarm", interpolation="none")
            plt.colorbar()
            plt.xticks(range(len(corr)), corr.columns, rotation=45)
            plt.yticks(range(len(corr)), corr.columns)
            plt.title("Correlation Heatmap")
            plt.show()
            return "Heatmap suggested ✅"

        # Case 3: If only categorical → Pie chart
        if len(cat_cols) > 0:
            x = cat_cols[0]
            df[x].value_counts().plot(kind="pie", autopct='%1.1f%%', figsize=(6,6))
            plt.title(f"Pie Chart: Distribution of {x}")
            plt.ylabel("")
            plt.show()
            return "Pie Chart suggested ✅"

        return "No suitable chart found ❌"
