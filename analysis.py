# ============================================================================
# Population Data Analysis Script
# ============================================================================
# This script analyzes the scraped population data and generates reports

import pandas as pd
import os
from datetime import datetime

# ============================================================================
# SECTION 1: DEFINE INPUT FILE AND OUTPUT REPORT NAME
# ============================================================================
csv_file = "population_data.csv"
report_file = "report.txt"

# ============================================================================
# SECTION 2: FUNCTION TO LOAD DATA
# ============================================================================
def load_data():
    """
    This function loads the CSV file into a pandas DataFrame.
    A DataFrame is like a spreadsheet - it has rows and columns.
    
    Returns:
        DataFrame: The loaded data, or None if file not found
    """
    try:
        # Check if the CSV file exists
        if not os.path.exists(csv_file):
            print(f"❌ Error: {csv_file} not found!")
            print("   Please run scraper.py first to generate the data.")
            return None
        
        print(f"⏳ Loading data from {csv_file}...")
        
        # Read the CSV file into a pandas DataFrame
        df = pd.read_csv(csv_file)
        
        print(f"✅ Successfully loaded data for {len(df)} countries!")
        return df
        
    except Exception as e:
        print(f"❌ Error loading data: {str(e)}")
        return None

# ============================================================================
# SECTION 3: FUNCTION TO GET TOP 10 MOST POPULATED COUNTRIES
# ============================================================================
def get_top_10_populated(df):
    """
    This function finds the 10 countries with the largest populations in 2024.
    
    Parameters:
        df (DataFrame): The population data
    
    Returns:
        DataFrame: Top 10 countries sorted by population
    """
    # Sort by population in descending order (highest first)
    # and take the first 10 rows
    top_10 = df.nlargest(10, "Population 2024")[["Country Name", "Population 2024"]]
    return top_10

# ============================================================================
# SECTION 4: FUNCTION TO GET TOP 10 HIGHEST YEARLY GROWTH RATE
# ============================================================================
def get_top_10_growth_rate(df):
    """
    This function finds the 10 countries with the highest yearly growth rate (%).
    
    Parameters:
        df (DataFrame): The population data
    
    Returns:
        DataFrame: Top 10 countries sorted by yearly change percentage
    """
    # Remove rows where growth rate is NaN (missing values)
    # Then sort by growth rate in descending order and take top 10
    top_10 = df.dropna(subset=["Yearly Change %"]).nlargest(10, "Yearly Change %")[
        ["Country Name", "Yearly Change %"]
    ]
    return top_10

# ============================================================================
# SECTION 5: FUNCTION TO GET TOP 10 HIGHEST POPULATION DENSITY
# ============================================================================
def get_top_10_density(df):
    """
    This function finds the 10 countries with the highest population density
    (people per square kilometer).
    
    Parameters:
        df (DataFrame): The population data
    
    Returns:
        DataFrame: Top 10 countries sorted by density
    """
    # Remove rows where density is NaN (missing values)
    # Then sort by density in descending order and take top 10
    top_10 = df.dropna(subset=["Density per km2"]).nlargest(10, "Density per km2")[
        ["Country Name", "Density per km2"]
    ]
    return top_10

# ============================================================================
# SECTION 6: FUNCTION TO GET TOP 10 HIGHEST MIGRATION
# ============================================================================
def get_top_10_migration(df):
    """
    This function finds the 10 countries with the highest migration numbers.
    Positive numbers mean more people moving IN to the country.
    
    Parameters:
        df (DataFrame): The population data
    
    Returns:
        DataFrame: Top 10 countries sorted by migration (or lowest negative)
    """
    # Remove rows where migration is NaN (missing values)
    # Then sort by migration in descending order and take top 10
    top_10 = df.dropna(subset=["Migrants"]).nlargest(10, "Migrants")[
        ["Country Name", "Migrants"]
    ]
    return top_10

# ============================================================================
# SECTION 7: FUNCTION TO CALCULATE BASIC STATISTICS
# ============================================================================
def get_basic_statistics(df):
    """
    This function calculates basic statistics for the population column.
    Statistics include: mean, median, max, min values.
    
    Parameters:
        df (DataFrame): The population data
    
    Returns:
        dict: Dictionary with statistical values
    """
    # Calculate statistics for the Population 2024 column
    # .describe() gives us multiple statistics at once
    stats = {
        "Mean": df["Population 2024"].mean(),
        "Median": df["Population 2024"].median(),
        "Maximum": df["Population 2024"].max(),
        "Minimum": df["Population 2024"].min(),
        "Std Dev": df["Population 2024"].std(),
        "Total": df["Population 2024"].sum()
    }
    return stats

# ============================================================================
# SECTION 8: FUNCTION TO ANALYZE CONTINENT DISTRIBUTION IN TOP 20
# ============================================================================
def analyze_continent_in_top_20(df):
    """
    This function analyzes which continents have the most countries in top 20
    by population. This requires manual observation of country names.
    
    Parameters:
        df (DataFrame): The population data
    
    Returns:
        str: Analysis summary
    """
    # Get top 20 most populated countries
    top_20 = df.nlargest(20, "Population 2024")["Country Name"].tolist()
    
    # Manual continent mapping for countries
    # This is based on geographical regions
    continent_map = {
        "Asia": ["China", "India", "Indonesia", "Pakistan", "Bangladesh", 
                 "Japan", "Philippines", "Vietnam", "Turkey", "Iran", "Thailand"],
        "Africa": ["Nigeria", "Ethiopia", "Egypt", "Congo (DRC)", "Tanzania", 
                   "South Africa", "Kenya", "Algeria"],
        "Europe": ["Russia", "Ukraine", "Germany", "Poland", "Spain", "Italy"],
        "Americas": ["Brazil", "Mexico", "United States", "Colombia", "Argentina", "Canada"],
        "Oceania": ["Australia"]
    }
    
    # Count how many countries from each continent are in top 20
    continent_count = {}
    for continent, countries in continent_map.items():
        count = sum(1 for country in top_20 if country in countries)
        continent_count[continent] = count
    
    # Find which continent has the most
    max_continent = max(continent_count, key=continent_count.get)
    max_count = continent_count[max_continent]
    
    return top_20, continent_count, max_continent

# ============================================================================
# SECTION 9: FUNCTION TO PRINT AND SAVE REPORT
# ============================================================================
def generate_report(df):
    """
    This function generates the complete analysis report,
    prints it to screen, and saves it to a text file.
    
    Parameters:
        df (DataFrame): The population data
    """
    
    # Create a list to store all report text
    report_lines = []
    
    # Add header to report
    report_lines.append("\n" + "="*70)
    report_lines.append("WORLD POPULATION DATA ANALYSIS REPORT")
    report_lines.append("="*70)
    report_lines.append(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report_lines.append("="*70 + "\n")
    
    # ====================================================================
    # ANALYSIS 1: TOP 10 MOST POPULATED COUNTRIES
    # ====================================================================
    report_lines.append("1. TOP 10 MOST POPULATED COUNTRIES (2024)")
    report_lines.append("-" * 70)
    
    top_10_pop = get_top_10_populated(df)
    for idx, (_, row) in enumerate(top_10_pop.iterrows(), 1):
        report_lines.append(f"   {idx:2d}. {row['Country Name']:30s} - {row['Population 2024']:15,.0f} people")
    
    report_lines.append("")
    
    # ====================================================================
    # ANALYSIS 2: TOP 10 HIGHEST YEARLY GROWTH RATE
    # ====================================================================
    report_lines.append("2. TOP 10 HIGHEST YEARLY GROWTH RATE (%)")
    report_lines.append("-" * 70)
    
    top_10_growth = get_top_10_growth_rate(df)
    for idx, (_, row) in enumerate(top_10_growth.iterrows(), 1):
        report_lines.append(f"   {idx:2d}. {row['Country Name']:30s} - {row['Yearly Change %']:8.2f}% per year")
    
    report_lines.append("")
    
    # ====================================================================
    # ANALYSIS 3: TOP 10 HIGHEST POPULATION DENSITY
    # ====================================================================
    report_lines.append("3. TOP 10 HIGHEST POPULATION DENSITY (per km²)")
    report_lines.append("-" * 70)
    
    top_10_density = get_top_10_density(df)
    for idx, (_, row) in enumerate(top_10_density.iterrows(), 1):
        report_lines.append(f"   {idx:2d}. {row['Country Name']:30s} - {row['Density per km2']:12,.0f} people/km²")
    
    report_lines.append("")
    
    # ====================================================================
    # ANALYSIS 4: TOP 10 HIGHEST MIGRATION
    # ====================================================================
    report_lines.append("4. TOP 10 COUNTRIES WITH HIGHEST MIGRATION")
    report_lines.append("-" * 70)
    
    top_10_migrants = get_top_10_migration(df)
    for idx, (_, row) in enumerate(top_10_migrants.iterrows(), 1):
        report_lines.append(f"   {idx:2d}. {row['Country Name']:30s} - {row['Migrants']:12,.0f} migrants")
    
    report_lines.append("")
    
    # ====================================================================
    # ANALYSIS 5: BASIC STATISTICS FOR POPULATION
    # ====================================================================
    report_lines.append("5. BASIC STATISTICS - WORLD POPULATION")
    report_lines.append("-" * 70)
    
    stats = get_basic_statistics(df)
    report_lines.append(f"   Total World Population:        {stats['Total']:>20,.0f}")
    report_lines.append(f"   Average Population per Country: {stats['Mean']:>20,.0f}")
    report_lines.append(f"   Median Population:             {stats['Median']:>20,.0f}")
    report_lines.append(f"   Largest Country Population:    {stats['Maximum']:>20,.0f}")
    report_lines.append(f"   Smallest Country Population:   {stats['Minimum']:>20,.0f}")
    report_lines.append(f"   Standard Deviation:            {stats['Std Dev']:>20,.0f}")
    
    report_lines.append("")
    
    # ====================================================================
    # ANALYSIS 6: CONTINENT ANALYSIS
    # ====================================================================
    report_lines.append("6. CONTINENT ANALYSIS - TOP 20 COUNTRIES BY POPULATION")
    report_lines.append("-" * 70)
    
    top_20_countries, continent_count, max_continent = analyze_continent_in_top_20(df)
    
    for continent, count in sorted(continent_count.items(), key=lambda x: x[1], reverse=True):
        report_lines.append(f"   {continent:12s}: {count:2d} countries in top 20")
    
    max_count = continent_count[max_continent]
    report_lines.append(f"\n   🏆 Winner: {max_continent} has the most countries ({max_count}) in top 20!")
    
    report_lines.append("")
    report_lines.append("="*70 + "\n")
    
    # ====================================================================
    # PRINT TO CONSOLE AND FILE
    # ====================================================================
    # Join all lines into one string
    report_text = "\n".join(report_lines)
    
    # Print to console (screen)
    print(report_text)
    
    # Save to file
    try:
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write(report_text)
        print(f"✅ Report saved to {report_file}")
    except Exception as e:
        print(f"❌ Error saving report: {str(e)}")

# ============================================================================
# SECTION 10: MAIN EXECUTION
# ============================================================================
if __name__ == "__main__":
    print("\n" + "="*70)
    print("📊 POPULATION DATA ANALYSIS - STARTING")
    print("="*70 + "\n")
    
    # Load the data
    df = load_data()
    
    # Check if data was loaded successfully
    if df is not None:
        # Generate the complete analysis report
        generate_report(df)
        
        print("="*70)
        print("✅ ANALYSIS COMPLETED SUCCESSFULLY!")
        print("="*70 + "\n")
    else:
        print("\n" + "="*70)
        print("❌ ANALYSIS FAILED - Could not load data")
        print("="*70 + "\n")
