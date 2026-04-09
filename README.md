# Axiom-CSV: High-Performance Data Aggregation Engine

Axiom-CSV is a high-speed C-bridge for Python designed to bypass the "Object Tax" of standard data libraries like Pandas. By using memory mapping (`mmap`) and pointer arithmetic, it processes massive datasets with near-zero memory overhead.

## 📊 The Benchmark (10 Million Rows / ~400MB CSV)
I tested this against the industry standard (`pandas.read_csv`). The results are a direct translation of server cost savings.

| Metric | Standard Pandas | Axiom-CSV (C-Engine) | Improvement |
| :--- | :--- | :--- | :--- |
| **Execution Time** | 10.61 seconds | **1.34 seconds** | **~8x Faster** |
| **Peak RAM Usage** | 1,738.81 MB | **375.00 MB** | **78% Reduction** |

## 💡 Why This Matters (The Business ROI)
In a production environment, this means:
1. **Lower Infrastructure Costs:** Process enterprise-level data on a $5/mo AWS t2.micro instead of a $40/mo high-memory instance.
2. **Zero OOM Crashes:** Bypasses the Python heap, preventing "Out of Memory" errors during large-scale ingestion.
3. **Instant Latency Reduction:** Move from multi-second delays to near-instant results for dashboarding and real-time reporting.

## 🛠️ Tech Stack
- **Backend:** C (Direct Memory Mapping, Pointer Arithmetic)
- **Frontend Bridge:** Python (ctypes)
- **Baseline:** Pandas 3.0.2

## 🚀 Get a Pipeline Audit
If your data pipelines are slow or crashing your servers, I can help. I provide architecture audits to identify bottlenecks and replace them with high-performance C/C++ bridges.

**DM me on [LinkedIn](https://linkedin.com/in/bukya-naresh-cn2) or contact me via GitHub.**
