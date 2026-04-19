# ============================================================================
# Master Run Script - Orchestrates Scraping and Analysis
# ============================================================================
# This script runs the scraper first, then the analysis automatically
# It tracks progress and shows timing information

import subprocess
import sys
import time
from datetime import datetime

# ============================================================================
# SECTION 1: DEFINE FILE NAMES
# ============================================================================
# Names of the scripts we'll run
scraper_script = "scraper.py"
analysis_script = "analysis.py"

# ============================================================================
# SECTION 2: FUNCTION TO RUN PYTHON SCRIPTS
# ============================================================================
def run_script(script_name):
    """
    This function runs a Python script as a subprocess.
    It captures the output and prints it to the console.
    
    Parameters:
        script_name (str): Name of the Python script to run
    
    Returns:
        bool: True if script ran successfully, False if there was an error
    """
    try:
        print(f"\n⏳ Starting {script_name}...")
        print("-" * 70)
        
        # Run the script using Python
        # subprocess.run() executes the script and waits for it to finish
        result = subprocess.run(
            [sys.executable, script_name],
            check=False,  # Don't raise exception if script fails
            capture_output=False  # Show output directly
        )
        
        # Check if the script completed successfully
        if result.returncode == 0:
            print("-" * 70)
            print(f"✅ {script_name} completed successfully!")
            return True
        else:
            print("-" * 70)
            print(f"❌ {script_name} failed with error code: {result.returncode}")
            return False
            
    except Exception as e:
        print(f"❌ Error running {script_name}: {str(e)}")
        return False

# ============================================================================
# SECTION 3: MAIN EXECUTION
# ============================================================================
if __name__ == "__main__":
    print("\n" + "="*70)
    print("🚀 WORLD POPULATION DATA PIPELINE - STARTING")
    print("="*70)
    print(f"Start time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Record the overall start time
    overall_start_time = time.time()
    
    # ====================================================================
    # STEP 1: RUN THE SCRAPER
    # ====================================================================
    print("\n" + "="*70)
    print("STEP 1: SCRAPING DATA FROM WEBSITE")
    print("="*70)
    
    # Record time when scraping starts
    scraper_start_time = time.time()
    
    # Run the scraper script
    scraper_success = run_script(scraper_script)
    
    # Calculate time taken for scraping
    scraper_time = time.time() - scraper_start_time
    
    # If scraper failed, stop the pipeline
    if not scraper_success:
        print("\n" + "="*70)
        print("❌ PIPELINE FAILED - Scraper encountered an error")
        print("="*70)
        sys.exit(1)
    
    print(f"⏱️  Scraper took: {scraper_time:.2f} seconds")
    
    # ====================================================================
    # STEP 2: RUN THE ANALYSIS
    # ====================================================================
    print("\n" + "="*70)
    print("STEP 2: ANALYZING SCRAPED DATA")
    print("="*70)
    
    # Record time when analysis starts
    analysis_start_time = time.time()
    
    # Run the analysis script
    analysis_success = run_script(analysis_script)
    
    # Calculate time taken for analysis
    analysis_time = time.time() - analysis_start_time
    
    # If analysis failed, show error but don't stop
    if not analysis_success:
        print("\n" + "="*70)
        print("⚠️  PIPELINE WARNING - Analysis encountered an error")
        print("="*70)
    
    print(f"⏱️  Analysis took: {analysis_time:.2f} seconds")
    
    # ====================================================================
    # STEP 3: SHOW FINAL SUMMARY
    # ====================================================================
    # Calculate total time taken
    overall_time = time.time() - overall_start_time
    
    print("\n" + "="*70)
    print("🎉 PIPELINE EXECUTION SUMMARY")
    print("="*70)
    print(f"End time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"\n⏱️  Time Breakdown:")
    print(f"   Scraping:  {scraper_time:.2f} seconds")
    print(f"   Analysis:  {analysis_time:.2f} seconds")
    print(f"   Total:     {overall_time:.2f} seconds")
    print(f"\n📊 Status:")
    print(f"   Scraper:   {'✅ SUCCESS' if scraper_success else '❌ FAILED'}")
    print(f"   Analysis:  {'✅ SUCCESS' if analysis_success else '❌ FAILED'}")
    print(f"\n📁 Output Files:")
    print(f"   • population_data.csv  (scraped data in CSV format)")
    print(f"   • population_data.json (scraped data in JSON format)")
    print(f"   • report.txt           (analysis report)")
    
    if scraper_success and analysis_success:
        print("\n" + "="*70)
        print("✅ ALL TASKS COMPLETED SUCCESSFULLY!")
        print("="*70 + "\n")
    else:
        print("\n" + "="*70)
        print("⚠️  SOME TASKS DID NOT COMPLETE SUCCESSFULLY")
        print("="*70 + "\n")
