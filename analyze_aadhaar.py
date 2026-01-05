import pandas as pd
import matplotlib.pyplot as plt
import os

# Dataset paths
base_path = '/Users/geetanshgoyal/Downloads/uidai'
bio_dir = f'{base_path}/api_data_aadhar_biometric'
demo_dir = f'{base_path}/api_data_aadhar_demographic'
enrol_dir = f'{base_path}/api_data_aadhar_enrolment'

# Make output folder if it doesn't exist
output_folder = 'analysis_output'
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

def load_all_csvs(directory):
    all_files = [f for f in os.listdir(directory) if f.endswith('.csv')]
    print(f"Loading {len(all_files)} files from {os.path.basename(directory)}...")
    df_list = []
    for filename in all_files:
        filepath = os.path.join(directory, filename)
        try:
            df = pd.read_csv(filepath)
            df_list.append(df)
        except Exception as e:
            print(f"Error loading {filename}: {e}")
    if df_list:
        return pd.concat(df_list, ignore_index=True)
    return pd.DataFrame()

print("Loading datasets...")
# Read all three datasets
bio_df = load_all_csvs(bio_dir)
demo_df = load_all_csvs(demo_dir)
enrol_df = load_all_csvs(enrol_dir)

print(f"Total Loaded {len(bio_df)} biometric records")
print(f"Total Loaded {len(demo_df)} demographic records")
print(f"Total Loaded {len(enrol_df)} enrolment records")

# Convert date strings to datetime - format is DD-MM-YYYY in the data
bio_df['date'] = pd.to_datetime(bio_df['date'], format='%d-%m-%Y')
demo_df['date'] = pd.to_datetime(demo_df['date'], format='%d-%m-%Y')
enrol_df['date'] = pd.to_datetime(enrol_df['date'], format='%d-%m-%Y')

# Group by date to get daily counts
daily_enrolments = enrol_df.groupby('date').size().reset_index(name='count')

# Calculate basic stats
avg_daily = daily_enrolments['count'].mean()
std_daily = daily_enrolments['count'].std()

print(f"\nAverage daily enrolments: {avg_daily:.2f}")
print(f"Standard deviation: {std_daily:.2f}")

# Find anomalies (3 sigma rule)
threshold = avg_daily + (3 * std_daily)
anomaly_days = daily_enrolments[daily_enrolments['count'] > threshold]

if len(anomaly_days) > 0:
    print(f"\nFound {len(anomaly_days)} anomalous days with unusually high enrolments")
else:
    print("\nNo significant anomalies detected")

# Plot the trend
fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(daily_enrolments['date'], daily_enrolments['count'], marker='o', linewidth=1.5, markersize=4)
ax.set_title('Daily Aadhaar Enrolments Over Time')
ax.set_xlabel('Date')
ax.set_ylabel('Number of Enrolments')
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(f'{output_folder}/trend_plot.png', dpi=100)
plt.close()

# Get state-wise breakdown
state_stats = enrol_df.groupby('state').size().reset_index(name='total_enrolments')
state_stats = state_stats.sort_values('total_enrolments', ascending=False)

# Calculate week over week growth
weekly_data = enrol_df.resample('W-MON', on='date').size().reset_index(name='weekly_count')
weekly_data['growth_pct'] = weekly_data['weekly_count'].pct_change() * 100

# Save results to CSV files
results = pd.DataFrame([
    {'metric': 'Total Biometric Records', 'value': len(bio_df)},
    {'metric': 'Total Demographic Records', 'value': len(demo_df)},
    {'metric': 'Total Enrolment Records', 'value': len(enrol_df)},
    {'metric': 'Mean Daily Enrolments', 'value': avg_daily},
    {'metric': 'Std Daily Enrolments', 'value': std_daily}
])

results.to_csv(f'{output_folder}/summary.csv', index=False)
anomaly_days.to_csv(f'{output_folder}/anomalies.csv', index=False)

print(f"\nAnalysis complete! Check {output_folder}/ for results")
