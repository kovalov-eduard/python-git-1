def average_sales_by_city(Data):
    return df.groupby("city")["sales"].mean()
