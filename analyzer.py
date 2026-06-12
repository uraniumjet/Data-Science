import pandas as pd
import numpy as np

logs = pd.read_json('network_logs.json')

# filterig suspicious activities, where 403 forbidden error or attempt to login as admin 

suspicious_activity = logs[(logs["http_status"] == 403) | (logs["request_path"].str.contains('admin'))]

#filter each ip address and count how much traffic it send to the server  & Sort it according to packet send 

summary = suspicious_activity.groupby('source_ip')['bytes_sent'].count()
sorted_summary = summary.sort_values(ascending = False)

# creating table to show the relationship between the tables and and the ip

pivot_table = suspicious_activity.pivot_table(values = 'bytes_sent', index = 'source_ip', columns = 'http_status', aggfunc = 'count')

#Threat Intel Database matching IPs to Countries and Network Types
intel_data = [
    {"source_ip": "185.220.101.5", "country": "Russia", "network_type": "Tor Exit Node"},
    {"source_ip": "10.0.0.15", "country": "Local LAN", "network_type": "Internal Employee Desktop"},
    {"source_ip": "192.168.1.50", "country": "Local LAN", "network_type": "Internal Build Server"},
    {"source_ip": "45.33.22.112", "country": "USA", "network_type": "Commercial Cloud Provider"}
]
df_intel = pd.DataFrame(intel_data)

# 1. Merge the two DataFrames together along the matching IP key
final_report = pd.merge(suspicious_activity, df_intel, on='source_ip')

# 2. Slice out just the target security columns for a clean view
security_summary = final_report[['timestamp', 'source_ip', 'country', 'network_type']]

# 3. Print the first few rows of the final intelligence report
print(security_summary.head(10))


