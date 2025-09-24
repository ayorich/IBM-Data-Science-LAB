import pandas as pd
import numpy as np

# Read the SpaceX launch data
spacex_df = pd.read_csv("spacex_launch_dash.csv")

print("=== SPACEX LAUNCH DATA ANALYSIS ===\n")

# 1. Which site has the largest successful launches?
print("1. SITE WITH LARGEST SUCCESSFUL LAUNCHES:")
site_success_counts = spacex_df[spacex_df['class'] == 1]['Launch Site'].value_counts()
print(site_success_counts)
print(f"Answer: {site_success_counts.index[0]} has the largest successful launches ({site_success_counts.iloc[0]} successful launches)\n")

# 2. Which site has the highest launch success rate?
print("2. SITE WITH HIGHEST LAUNCH SUCCESS RATE:")
site_stats = spacex_df.groupby('Launch Site').agg({
    'class': ['count', 'sum']
}).round(4)
site_stats.columns = ['Total_Launches', 'Successful_Launches']
site_stats['Success_Rate'] = (site_stats['Successful_Launches'] / site_stats['Total_Launches'] * 100).round(2)
site_stats = site_stats.sort_values('Success_Rate', ascending=False)
print(site_stats)
print(f"Answer: {site_stats.index[0]} has the highest success rate ({site_stats.iloc[0]['Success_Rate']}%)\n")

# 3. Which payload range(s) has the highest launch success rate?
print("3. PAYLOAD RANGES WITH HIGHEST LAUNCH SUCCESS RATE:")
# Create payload ranges (0-1000, 1000-2000, etc.)
spacex_df['Payload_Range'] = pd.cut(spacex_df['Payload Mass (kg)'], 
                                    bins=[0, 1000, 2000, 3000, 4000, 5000, 6000, 7000, 8000, 9000, 10000],
                                    labels=['0-1000', '1000-2000', '2000-3000', '3000-4000', '4000-5000', 
                                           '5000-6000', '6000-7000', '7000-8000', '8000-9000', '9000-10000'])

payload_stats = spacex_df.groupby('Payload_Range').agg({
    'class': ['count', 'sum']
}).round(4)
payload_stats.columns = ['Total_Launches', 'Successful_Launches']
payload_stats['Success_Rate'] = (payload_stats['Successful_Launches'] / payload_stats['Total_Launches'] * 100).round(2)
payload_stats = payload_stats.sort_values('Success_Rate', ascending=False)
print(payload_stats)
print(f"Answer: {payload_stats.index[0]} payload range has the highest success rate ({payload_stats.iloc[0]['Success_Rate']}%)\n")

# 4. Which payload range(s) has the lowest launch success rate?
print("4. PAYLOAD RANGES WITH LOWEST LAUNCH SUCCESS RATE:")
payload_stats_lowest = payload_stats.sort_values('Success_Rate', ascending=True)
print(payload_stats_lowest)
print(f"Answer: {payload_stats_lowest.index[0]} payload range has the lowest success rate ({payload_stats_lowest.iloc[0]['Success_Rate']}%)\n")

# 5. Which F9 Booster version has the highest launch success rate?
print("5. BOOSTER VERSION WITH HIGHEST LAUNCH SUCCESS RATE:")
booster_stats = spacex_df.groupby('Booster Version Category').agg({
    'class': ['count', 'sum']
}).round(4)
booster_stats.columns = ['Total_Launches', 'Successful_Launches']
booster_stats['Success_Rate'] = (booster_stats['Successful_Launches'] / booster_stats['Total_Launches'] * 100).round(2)
booster_stats = booster_stats.sort_values('Success_Rate', ascending=False)
print(booster_stats)
print(f"Answer: {booster_stats.index[0]} booster version has the highest success rate ({booster_stats.iloc[0]['Success_Rate']}%)\n")

# Additional insights
print("=== ADDITIONAL INSIGHTS ===")
print(f"Total launches in dataset: {len(spacex_df)}")
print(f"Total successful launches: {len(spacex_df[spacex_df['class'] == 1])}")
print(f"Overall success rate: {(len(spacex_df[spacex_df['class'] == 1]) / len(spacex_df) * 100):.2f}%")
print(f"Payload mass range: {spacex_df['Payload Mass (kg)'].min()} - {spacex_df['Payload Mass (kg)'].max()} kg")
print(f"Unique launch sites: {spacex_df['Launch Site'].nunique()}")
print(f"Unique booster versions: {spacex_df['Booster Version Category'].nunique()}") 



# 1. Which site has the largest successful launches?
# Answer: KSC LC-39A with 10 successful launches
# 2. Which site has the highest launch success rate?
# Answer: KSC LC-39A with a 76.92% success rate (10 successful out of 13 total launches)
# 3. Which payload range(s) has the highest launch success rate?
# Answer: 3000-4000 kg payload range with a 72.73% success rate (8 successful out of 11 launches)
# 4. Which payload range(s) has the lowest launch success rate?
# Answer: 6000-7000 kg payload range with a 0% success rate (0 successful out of 4 launches)
# 5. Which F9 Booster version has the highest launch success rate?
# Answer: B5 booster version with a 100% success rate (1 successful out of 1 launch)