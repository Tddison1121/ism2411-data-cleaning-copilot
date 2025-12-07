#ISM2411-DATA-CLEANING-COPILOT

This project is part of the ISM2411 course also known as Python for Business at USF. The goal of this project is to be able to clean a messy CSV file by loading messy sales data, cleaning it in python and outputing a cleaned analysis-ready CSV file.
The project also used GitHub Copilot to create some parts of the code, obviuolsy with minor reviews and improvements.

## Project Structure
ism2411-data-cleaning-copilot/
├── data/
│   ├── raw/
│   │   └── sales_data_raw.csv          # messy dataset
│   └── processed/
│       └── sales_data_clean.csv        # cleaned dataset created by the script
├── src/
│   └── data_cleaning.py                # main script
├── README.md                           # short project description
└── reflection.md                       # my written explanation

## What the script does 
The Python script does the following cleaning steps:
1. Loads the rax CSV
2. Standardizes the column names
3. srtips the whitespace
4. Handles missing values
5. Removes invalid data
6. exports the cleaned dataset

## How to run the project
1. Install dependencies (pip install pandas)
2. Run the script 
3. Find the cleaned file in the "Processed" folder

there will also be a preview in the terminal showing the first few cleaned rows 