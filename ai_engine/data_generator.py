import pandas as pd
import numpy as np
import os

def generate_data(num_samples = 5000):

      cpu = np.random.uniform(10.0, 100.0, num_samples)
      ram = np.random.uniform(10.0, 100.0, num_samples)
      disk_io = np.random.uniform(10.0, 500.0, num_samples)
      latency = np.random.randint(10, 500, num_samples)

      df = pd.DataFrame({
            "cpu_usage": np.round(cpu, 2),
            "ram_usage": np.round(ram, 2),
            "disk_io": np.round(disk_io, 2),
            "latency": latency
      })

      def determine_status(row):

            cpu = row["cpu_usage"]
            ram = row["ram_usage"]
            disk = row["disk_io"]
            latency = row["latency"]

            # critical condition
            if (cpu > 90 and ram > 90) or (ram > 85 and disk > 400) or (latency > 400 and cpu > 85):
                  return 2 
            
            # warning condition
            elif cpu > 80 or ram > 80 or disk > 3000 or latency > 250:
                  return 1
            
            # healthy condition
            else:
                  return 0
            
      df["status"] = df.apply(determine_status, axis = 1)

      folder_path = "ai_engine"
      os.makedirs(folder_path, exist_ok = True)

      file_path = os.path.join(folder_path, "data.csv")
      df.to_csv(file_path, index = False)

      print(f"Dataset saved successfully to {file_path}.")

if __name__ == "__main__":
      generate_data()