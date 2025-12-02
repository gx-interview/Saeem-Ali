import pandas as pd

def product_total(amount, price_A, price_B, purity):
    if price_B > 0: # Check whether we are caculating product A or B
        price = price_B - price_A
    else:
        price = price_A
        
    if purity == "Pure": # Check purity
        return round(amount * price, 2)
    else:
        return round(amount * (price * 0.75), 2)
    
# Pull source file
df = pd.read_csv("source.csv")

# Task 1: Convert time to UTC+6
df['Datetime'] = pd.to_datetime(df['Datetime']) + pd.Timedelta(hours = 6)

# Task 2: Calculating totals
'''Method:
1) Split dataframe into product A and B
2) Simply apply the function product_total to A
3) Add column to Product B with the respective price for Product A
4) Apply the function product_total to B
5) Drop Price_A from product B and concatenate the dataframes
'''

df_prodA = df[df['Name'] == "ProductA"]
df_prodB = df[df['Name'] == "ProductB"]

# Get totals for product A
df_prodA['Total'] = df_prodA.apply(lambda row: product_total(row['Amount'], row['Price'], 0, row['Purity']), axis = 1)


df_prodB = df_prodB.merge(
    df_prodA[['Datetime', 'Price']].rename(columns = {"Price": "Price_A"}),
    on = "Datetime",
    how = "left"
)

# Get totals for product B
df_prodB['Total'] = df_prodB.apply(lambda row: product_total(row['Amount'], row['Price_A'], row['Price'], row['Purity']), axis = 1)

df_prodB = df_prodB.drop('Price_A', axis = 1)
df_final = pd.concat([df_prodA, df_prodB], ignore_index = True)

df_final.to_csv("result.csv")
