import pandas as pd

# load the excel file
print("Loading Excel file...")
df = pd.read_excel('my_route_log.xlsx')

# filter step
completed_jobs = df[df['Status'] == 'Delivered'].copy()

# pivot table step
total_earnings = completed_jobs['Estimated_Pay'].sum()
total_miles = completed_jobs['Miles_Driven'].sum()
completed_jobs['Estimated_Pay'] = completed_jobs['Estimated_Pay'].apply(lambda x: f"${x:.2f}")

print("--------------------------------")
print("       DAILY ROUTE SUMMARY      ")
print("--------------------------------")
print(f"Total Stops Completed: {len(completed_jobs)}")
print(f"Total Miles Driven:    {total_miles}")
print(f"Total Estimated Pay:   ${total_earnings:.2f}")
print("--------------------------------")
print("Details:")
print(completed_jobs[['Stop_Name', 'Estimated_Pay']])