import ctypes
import time
import resource
import os

def run_axiom_engine():
    print("🚀 Starting High-Speed Axiom Scan...")
    
    # Load the C library
    lib = ctypes.CDLL(os.path.abspath('./libaxiom_csv.so'))
    
    # Tell Python the C function expects a string and returns a double (float)
    lib.calculate_success_total.argtypes = [ctypes.c_char_p]
    lib.calculate_success_total.restype = ctypes.c_double
    
    filename = b"transactions_10M.csv"
    
    start_time = time.perf_counter()
    
    # Execute the C-Engine
    total_amount = lib.calculate_success_total(filename)
    
    end_time = time.perf_counter()
    
    memory_kb = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    memory_mb = memory_kb / 1024.0
    
    print("-" * 40)
    print(f"💰 Total Success Amount: ${total_amount:,.2f}")
    print(f"⚡ Time taken: {end_time - start_time:.4f} seconds")
    print(f"💾 Peak RAM usage: {memory_mb:.2f} MB")
    print("-" * 40)

if __name__ == "__main__":
    run_axiom_engine()
