import csv
import random
import time

def generate_massive_csv(filename, rows=10_000_000):
    print(f"🚀 Generating {rows} transaction rows... This will take a moment.")
    start_time = time.time()
    
    statuses = ["SUCCESS", "FAILED", "PENDING"]
    
    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["Transaction_ID", "User_ID", "Amount_USD", "Status"])
        
        batch = []
        for i in range(1, rows + 1):
            amount = round(random.uniform(10.0, 5000.0), 2)
            # 80% Success rate to simulate real-world data
            status = random.choices(statuses, weights=[0.8, 0.15, 0.05])[0] 
            batch.append([f"TXN-{i}", f"USR-{random.randint(1, 100000)}", amount, status])
            
            # Write in memory batches to speed up generation
            if i % 100_000 == 0:
                writer.writerows(batch)
                batch = []
                print(f"Generated {i} rows...")
                
        if batch:
            writer.writerows(batch)
            
    print(f"✅ Done in {time.time() - start_time:.2f} seconds.")
    print(f"📁 File saved as {filename}")

if __name__ == "__main__":
    generate_massive_csv("transactions_10M.csv")
