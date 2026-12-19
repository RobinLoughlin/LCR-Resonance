import json
import pandas as pd
from pathlib import Path

project_dir = Path(__file__).resolve().parent.parent

# Define input and output locations
input_file = project_dir / "data" / "rlc_circuit.json"
output_folder = project_dir / "data" / "processed"
output_file = output_folder / "rlc_circuit.xlsx"


# Create the output folder if it doesn't exist
output_folder.mkdir(parents=True, exist_ok=True)


# Load the JSON file
with open(input_file, "r") as file:
    data = json.load(file)


# Separate metadata from measurement arrays
metadata = data["meta_"]

measurements = {
    key: value
    for key, value in data.items()
    if isinstance(value, list)
}


# Convert measurements into a Pandas DataFrame
df = pd.DataFrame(measurements)


# Convert metadata into a DataFrame
metadata_df = pd.DataFrame(
    metadata.items(),
    columns=["Property", "Value"]
)


# Export both data frames to Excel
with pd.ExcelWriter(output_file, engine="openpyxl") as writer:

    df.to_excel(
        writer,
        sheet_name="Measurements",
        index=False
    )

    metadata_df.to_excel(
        writer,
        sheet_name="Metadata",
        index=False
    )


# Add proper Excel table formatting
from openpyxl import load_workbook
from openpyxl.worksheet.table import Table, TableStyleInfo

workbook = load_workbook(output_file)

# Format the measurements sheet
worksheet = workbook["Measurements"]

table = Table(
    displayName="RLC_Measurements",
    ref=worksheet.dimensions
)

style = TableStyleInfo(
    name="TableStyleMedium2",
    showFirstColumn=False,
    showLastColumn=False,
    showRowStripes=True,
    showColumnStripes=False
)

table.tableStyleInfo = style
worksheet.add_table(table)

# Save the formatted workbook
workbook.save(output_file)
