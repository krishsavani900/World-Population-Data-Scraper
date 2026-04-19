# ============================================================================
# World Population Data Scraper
# ============================================================================
# This script scrapes population data from worldometers.info
# and exports it to CSV and JSON formats with full error handling

import requests
from bs4 import BeautifulSoup
import csv
import json
from datetime import datetime

# ============================================================================
# SECTION 1: CONFIGURE BROWSER HEADERS
# ============================================================================
# Browser headers prevent the website from blocking our requests
# We pretend to be a real browser by adding a User-Agent
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}

# ============================================================================
# SECTION 2: DEFINE THE SCRAPING URL
# ============================================================================
# This is the exact website we want to scrape
url = "https://www.worldometers.info/world-population/population-by-country/"

# ============================================================================
# SECTION 3: DEFINE OUTPUT FILE NAMES
# ============================================================================
# We will save the data to both CSV and JSON formats
csv_output_file = "population_data.csv"
json_output_file = "population_data.json"

# ============================================================================
# SECTION 4: DEFINE COLUMN NAMES WE WANT TO EXTRACT
# ============================================================================
# These are the exact columns we will pull from the website table
column_names = [
    "Country Name",
    "Population 2024",
    "Yearly Change %",
    "Net Change",
    "Density per km2",
    "Land Area km2",
    "Migrants",
    "World Share %"
]

# ============================================================================
# SECTION 5: FUNCTION TO CLEAN NUMERIC DATA
# ============================================================================
def clean_numeric_value(value):
    """
    This function takes a string value and converts it to a clean number.
    It removes commas, % symbols, and handles empty values.
    
    Parameters:
        value (str): The raw string value from the website
    
    Returns:
        float or None: The cleaned numeric value, or None if empty/invalid
    """
    # Check if the value is empty or None
    if value is None or value.strip() == "":
        return None
    
    # Remove leading/trailing whitespace
    value = value.strip()
    
    # Remove commas (used for thousands separator like 1,234,567)
    value = value.replace(",", "")
    
    # Remove % symbols (percentage values)
    value = value.replace("%", "")
    
    # Handle cases where value contains + or - signs for change values
    value = value.replace("+", "")
    
    # Try to convert to float
    try:
        return float(value)
    except ValueError:
        # If conversion fails, return None
        return None

# ============================================================================
# SECTION 6: FUNCTION TO CLEAN DATA ROWS
# ============================================================================
def clean_row_data(row):
    """
    This function takes a single row of data and cleans all values.
    
    Parameters:
        row (dict): A dictionary with raw country data
    
    Returns:
        dict: The same dictionary with cleaned values
    """
    # Keep country name as string (no cleaning needed)
    # Process all other columns as numeric values
    numeric_columns = [
        "Population 2024",
        "Yearly Change %",
        "Net Change",
        "Density per km2",
        "Land Area km2",
        "Migrants",
        "World Share %"
    ]
    
    # Clean each numeric column
    for column in numeric_columns:
        if column in row:
            row[column] = clean_numeric_value(row[column])
    
    return row

# ============================================================================
# SECTION 7: MAIN SCRAPING FUNCTION
# ============================================================================
def scrape_population_data():
    """
    This is the main function that:
    1. Fetches the webpage
    2. Parses the HTML table
    3. Extracts data from each row
    4. Cleans the data
    5. Returns the cleaned data
    """
    
    try:
        # ====================================================================
        # STEP 1: FETCH THE WEBPAGE
        # ====================================================================
        print("⏳ Connecting to website...")
        response = requests.get(url, headers=headers, timeout=10)
        
        # Check if the request was successful (status code 200)
        if response.status_code != 200:
            print(f"❌ Error: Failed to fetch webpage. Status code: {response.status_code}")
            return None
        
        print("✅ Successfully connected to website!")
        
        # ====================================================================
        # STEP 2: PARSE HTML CONTENT
        # ====================================================================
        print("⏳ Parsing HTML content...")
        soup = BeautifulSoup(response.content, 'html.parser')
        print("✅ HTML parsed successfully!")
        
        # ====================================================================
        # STEP 3: FIND THE MAIN DATA TABLE
        # ====================================================================
        # Look for the main table that contains population data
        # The table is typically the first large table on the page
        print("⏳ Finding main data table...")
        table = soup.find('table')
        
        if not table:
            print("❌ Error: Could not find data table on webpage!")
            return None
        
        print("✅ Data table found!")
        
        # ====================================================================
        # STEP 4: EXTRACT TABLE ROWS
        # ====================================================================
        # Get all rows from the table body
        tbody = table.find('tbody')
        if not tbody:
            print("❌ Error: Table body not found!")
            return None
        
        rows = tbody.find_all('tr')
        print(f"✅ Found {len(rows)} countries in table!")
        
        # ====================================================================
        # STEP 5: EXTRACT DATA FROM EACH ROW
        # ====================================================================
        print("⏳ Extracting data from each row...")
        all_data = []
        
        # Loop through each row in the table
        for row in rows:
            try:
                # Get all columns (td tags) in this row
                columns = row.find_all('td')
                
                # Skip rows that don't have enough columns
                if len(columns) < len(column_names):
                    continue
                
                # Create a dictionary to store this country's data
                country_data = {}
                
                # Extract each column value and add to dictionary
                for i, column_name in enumerate(column_names):
                    # Get the text content of the column
                    value = columns[i + 1].get_text(strip=True)
                    country_data[column_name] = value
                
                # Clean the data (remove commas, % symbols, convert to numbers)
                country_data = clean_row_data(country_data)
                
                # Add this country's data to our list
                all_data.append(country_data)
                
            except Exception as e:
                # If there's an error processing this row, skip it and continue
                print(f"⚠️  Warning: Could not process one row. Error: {str(e)}")
                continue
        
        print(f"✅ Successfully extracted data for {len(all_data)} countries!")
        return all_data
        
    except requests.exceptions.Timeout:
        print("❌ Error: Request timed out. Website took too long to respond.")
        return None
    except requests.exceptions.ConnectionError:
        print("❌ Error: Connection failed. Check your internet connection.")
        return None
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return None

# ============================================================================
# SECTION 8: FUNCTION TO SAVE DATA TO CSV
# ============================================================================
def save_to_csv(data, filename):
    """
    This function saves the scraped data to a CSV file.
    CSV format is easy to open in Excel or other spreadsheet programs.
    
    Parameters:
        data (list): List of dictionaries with country data
        filename (str): Name of the CSV file to create
    """
    try:
        print(f"⏳ Saving data to {filename}...")
        
        # Open the file for writing
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            # Create a CSV writer object
            writer = csv.DictWriter(csvfile, fieldnames=column_names)
            
            # Write the header row (column names)
            writer.writeheader()
            
            # Write each country's data as a row
            writer.writerows(data)
        
        print(f"✅ Successfully saved to {filename}")
        
    except Exception as e:
        print(f"❌ Error saving to CSV: {str(e)}")

# ============================================================================
# SECTION 9: FUNCTION TO SAVE DATA TO JSON
# ============================================================================
def save_to_json(data, filename):
    """
    This function saves the scraped data to a JSON file.
    JSON format is useful for web applications and APIs.
    
    Parameters:
        data (list): List of dictionaries with country data
        filename (str): Name of the JSON file to create
    """
    try:
        print(f"⏳ Saving data to {filename}...")
        
        # Open the file for writing
        with open(filename, 'w', encoding='utf-8') as jsonfile:
            # Write the data as formatted JSON (with indentation for readability)
            json.dump(data, jsonfile, indent=2, ensure_ascii=False)
        
        print(f"✅ Successfully saved to {filename}")
        
    except Exception as e:
        print(f"❌ Error saving to JSON: {str(e)}")

# ============================================================================
# SECTION 10: MAIN EXECUTION
# ============================================================================
if __name__ == "__main__":
    print("\n" + "="*60)
    print("🌍 WORLD POPULATION DATA SCRAPER - STARTING")
    print("="*60 + "\n")
    
    # Record the start time
    start_time = datetime.now()
    
    # Run the scraping function
    population_data = scrape_population_data()
    
    # Check if scraping was successful
    if population_data:
        # Save to CSV format
        save_to_csv(population_data, csv_output_file)
        
        # Save to JSON format
        save_to_json(population_data, json_output_file)
        
        # Calculate how long the scraping took
        end_time = datetime.now()
        duration = end_time - start_time
        
        # Print success message
        print("\n" + "="*60)
        print("✅ SCRAPING COMPLETED SUCCESSFULLY!")
        print("="*60)
        print(f"📊 Total countries scraped: {len(population_data)}")
        print(f"⏱️  Time taken: {duration.total_seconds():.2f} seconds")
        print(f"💾 Files created: {csv_output_file}, {json_output_file}")
        print("="*60 + "\n")
    else:
        print("\n" + "="*60)
        print("❌ SCRAPING FAILED - No data was collected")
        print("="*60 + "\n")
