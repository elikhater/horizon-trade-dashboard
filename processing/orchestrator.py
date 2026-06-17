import subprocess
import time
import sys

def execute_pipeline_step(script_path):
    print(f"\n[🔄 RUNNING PIPELINE LAYER]: {script_path}")
    print("-" * 60)
    result = subprocess.run([sys.executable, script_path], capture_output=False, text=True)
    if result.returncode != 0:
        print(f"❌ Process error encountered during layout: {script_path}")
        return False
    return True

def run_global_production_orchestrator():
    print("=================================================================")
    print("⚡ PROJECT HORIZON: GLOBAL SYSTEM OPERATIONAL ORCHESTRATOR ⚡")
    print("=================================================================")
    start_time = time.time()
    
    # 1. Scale Ingestion to Global Scope
    if not execute_pipeline_step("ingestion/un_comtrade_fetcher.py"): sys.exit(1)
    if not execute_pipeline_step("ingestion/wits_fetcher.py"): sys.exit(1)
    
    # 2. Extract Regional Anomalies
    if not execute_pipeline_step("storage/run_anomaly_report.py"): sys.exit(1)
    
    # 3. Generate Visual Charts
    if not execute_pipeline_step("services/generate_trend_chart.py"): sys.exit(1)
    
    # 4. Generate Social Automation Captions
    if not execute_pipeline_step("services/generate_social_metadata.py"): sys.exit(1)
    
    duration = time.time() - start_time
    print("\n=================================================================")
    print(f"🎉 SYSTEM METRICS FULLY EXPANDED & REFRESHED! Run Time: {duration:.2f}s")
    print("🎯 Global feeds populating API endpoints, and Instagram Content Pack generated!")
    print("=================================================================")

if __name__ == "__main__":
    run_global_production_orchestrator()