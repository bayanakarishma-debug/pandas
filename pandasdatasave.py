import pandas as pd
import openpyxl
from openpyxl.workbook import Workbook

# create a dictionary and store the data in an excel file
# create a data dictionary
data={'Name':['kamali','Gowri','lakshmi'],
      'age':[20,22,25],
      'City':['Vijayawada','Vijayawada','Hyderabad']}

# Create a DataFrame
df = pd.DataFrame(data)

# 1. Saving to CSV
# index=False avoids adding the row numbers as a separate column
df.to_csv('output_data.csv', index=False, encoding='utf-8')
# CSV file is now saved in the current directory

# 2. Saving to Excel
# Requires openpyxl for .xlsx files (install using pip install openpyxl)
df.to_excel('output_data.xlsx', index=False, engine='openpyxl')
# Excel file is saved in the current directory

# Optional: Appending multiple DataFrames to one Excel file
with pd.ExcelWriter('combined_data.xlsx', engine='openpyxl') as writer:
    df.to_excel(writer, sheet_name='Sheet1', index=False)
    # Example of writing another DataFrame to the same Excel file
    another_df = pd.DataFrame({'Product': ['Pen', 'Notebook'], 'Price': [10, 50]})
    another_df.to_excel(writer, sheet_name='Sheet2', index=False)

# Confirmation Output
print("Data saved successfully to CSV and Excel.")



# we used encoding utf-8 for global compatibilty, any version or platform can read easily
# Sample DataFrame with a special character
df = pd.DataFrame({'Name': ['Alice', 'Bob', 'José', '张伟'], 'Age': [25, 30, 28, 35]})

# Save CSV with UTF-8 encoding (recommended for general use and cross-platform support)
df.to_csv('output_utf8.csv', encoding='utf-8', index=False)

# Save CSV with UTF-8 with BOM for better compatibility with Excel
df.to_csv('output_utf8_sig.csv', encoding='utf-8-sig', index=False)

# Save CSV with system default or legacy encoding (e.g., for Windows-1252)
# df.to_csv('output_win.csv', encoding='cp1252', index=False)