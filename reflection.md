# Refection - ISM2411-DATA-CLEANING-COPILOT

## What did Copiolot Generate

The functions Copiolot helped generate were:
- "load_data()"
- "clean_column_names()
- "convert_numeric()"

For the first two I started each function by writing descriptive comments like, "# Create a function that loads a CSV into a DataFrame" and "#standardize coulmn names: lowercase, no spaces", and allowed copiolot to suggest the initail functions.

For the Last one I had my code all finished but kept getting an error that Python could not read my the CSV properly and I use the /explain in Copilot to figure out what was the problem and it suggested that the numbers in the CSV file were being read as a string so I also asked to create a function for convert all the number strings into intigers.

## What I modified

Eventhough Copilot created some pretty helful draft, I edited its suggestions to make the code more clearer, consistent, and aligned with the project requirements. 

To be more specific I: 
- Renamed variables to keep them consistant across the script
- simplified the logic that Copilot added, like, revoming extra checks and conditions that were not completely necessary
- adjusted the column name cleaning to use:
df.columns = df.columns.str.lower().str.strip().str.replace(" ", "_") 

## what I learned 
This project taught me many things about data cleaning and about using Copilot as a tool

Firstly about data cleaning I learnd how small inconsistencies can break downstream analysis. Also, creating a structures pipleine helped me understand how data transformation steps should be organized and documented

Then, about using Copilot as a tool, Copilot was super helpful for quickly making basic functions but it also made me truly know that the AI code need to be reviewed and corrected. One specific example was when copilot changed some of the variables that I had and it misalined with the rest of my code, but also it was quite an easy fix.