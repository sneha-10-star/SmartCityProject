# Line 1: We tell Python to import the Pandas library so we can use its table tools.
# We rename it to "pd" so we don't have to type "pandas" every time.
import pandas as pd

# Line 2: We create a Python "Dictionary" (called city_data). 
# This is how we write raw data directly inside our code. 
# Think of each key (like "City") as a column header, and the list inside [] as the rows.
city_data = {
    "City": [
        "Mumbai", "Mumbai", "Mumbai",
        "Delhi", "Delhi", "Delhi",
        "Bengaluru", "Bengaluru", "Bengaluru"
    ],
    "Year": [
        2024, 2025, 2026,
        2024, 2025, 2026,
        2024, 2025, 2026
    ],
    "Average_AQI": [
        110, 115, 120,    # Mumbai (Moderate)
        280, 295, 310,    # Delhi (Poor)
        75,  80,  85      # Bengaluru (Good)
    ],
    "Registered_Vehicles_Lakhs": [
        38.5, 40.2, 42.0,
        112.0, 121.0, 130.0,
        82.0, 88.5, 95.0
    ],
    "Tree_Cover_Percentage": [
        12.5, 12.3, 12.1,
        20.1, 19.8, 19.5,
        8.5,  8.2,  8.1
    ]
}

# Line 3: We convert our raw dictionary into a Pandas "DataFrame" and store it in a variable named "df".
# A "DataFrame" is simply the official Pandas word for a "Table".
df = pd.DataFrame(city_data)

# Line 4: We tell Pandas to take our table (df) and save it as a file named "smart_city_data.csv".
# We set index=False so it doesn't add an extra column of automatic row numbers (0, 1, 2...).
df.to_csv("smart_city_data.csv", index=False)

# Line 5: We print a success message to our terminal screen so we know it worked!
print("🎉 Success! Your 'smart_city_data.csv' file has been created!")