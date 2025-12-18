import pandas as pd
from datetime import date

# Setup data: Mock driving log

data = {
    'Date': [date.today(), date.today(), date.today()],
    'Stop_Name': ['Dealer A', 'Dealer B', 'Veterinary Lab'],
    'Miles_Driven': [12.5, 4.2, 18.0],
    'Status': ['Delivered', 'Delivered', 'Pending']
}

# Convert to DataFrame for Pandas
df = pd.read_json(pd.DataFrame(data).to_json())

df = pd.DataFrame(data)

# Add a calculated column
df['Estimated_Pay'] = df['Miles_Driven'] * 0.65

# Export to Excel
output_file = 'my_route_log.xlsx'
df.to_excel(output_file, index=False)

print(f"Success! created {output_file}")
print("Here is a preview of your data:")
print(df)