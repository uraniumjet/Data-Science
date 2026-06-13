import pandas as pd
import numpy as np

# Set seed for reproducible synthetic network logs
np.random.seed(42)

ips = ['192.168.1.50', '10.0.0.15', '185.220.101.5', '192.168.1.50', '185.220.101.5', '45.33.22.112', '10.0.0.15']
paths = ['/index.html', '/login.php', '/api/v1/data', '/admin/dashboard', '/assets/style.css', '/wp-admin.php']
statuses = [200, 200, 404, 403, 500, 200]

log_data = {
    'timestamp': pd.date_range(start='2026-06-11 08:00:00', periods=200, freq='30s'),
    'source_ip': np.random.choice(ips, size=200, p=[0.3, 0.2, 0.2, 0.1, 0.1, 0.05, 0.05]),
    'request_path': np.random.choice(paths, size=200, p=[0.4, 0.2, 0.15, 0.05, 0.15, 0.05]),
    'http_status': np.random.choice(statuses, size=200, p=[0.6, 0.15, 0.1, 0.08, 0.05, 0.02]),
    'bytes_sent': np.random.randint(120, 5000, size=200)
}

df_logs = pd.DataFrame(log_data)
df_logs.to_json('network_logs.json', orient='records', indent=4, date_format = 'iso')
print("Project 1 data generated! 'network_logs.json' is ready in your folder.")

