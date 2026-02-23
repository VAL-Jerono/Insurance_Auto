import json
import os

notebook_path = '/Users/leonida/Documents/automobile_claims/Auto_Analysis_Notebook.ipynb'

if not os.path.exists(notebook_path):
    print(f"Error: {notebook_path} not found")
    exit(1)

with open(notebook_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

# Find the cell
for cell in nb['cells']:
    if cell['cell_type'] == 'code':
        source = "".join(cell['source'])
        if "DATA_FILE = 'Motor_vehicle_insurance_data.csv'" in source and "try:" in source:
             # This is the target
             new_source = [
                "# ============================================================================\n",
                "# SECTION 1.2: LOAD DATA\n",
                "# ============================================================================\n",
                "\n",
                "import os\n",
                "from pathlib import Path\n",
                "\n",
                "# Use absolute path to ensure the file is found\n",
                "DATA_FILE = '/Users/leonida/Documents/automobile_claims/Motor_vehicle_insurance_data.csv'\n",
                "\n",
                "if not os.path.exists(DATA_FILE):\n",
                "    # Fallback to local path if absolute fails\n",
                "    DATA_FILE = 'Motor_vehicle_insurance_data.csv'\n",
                "\n",
                "# Try different separators\n",
                "try:\n",
                "    df = pd.read_csv(DATA_FILE, sep=';')\n",
                "    if df.shape[1] < 5:\n",
                "        df = pd.read_csv(DATA_FILE, sep=',')\n",
                "except:\n",
                "    df = pd.read_csv(DATA_FILE)\n",
                "\n",
                "print(\"=\"*70)\n",
                "print(\"📊 DATA LOADING SUMMARY\")\n",
                "print(\"=\"*70)\n",
                "print(f\"\\n✅ Dataset loaded: {DATA_FILE}\")\n",
                "try:\n",
                "    print(f\"📏 Shape: {df.shape[0]:,} rows × {df.shape[1]} columns\")\n",
                "    print(f\"💾 Memory usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB\")\n",
                "except NameError:\n",
                "    print(\"❌ DataFrame df not defined (Loading failed)\")\n",
                "\n",
                "# Display first few rows\n",
                "print(\"\\n📋 First 5 rows:\")\n",
                "df.head()"
             ]
             cell['source'] = new_source
             print("Fixed the cell source.")
             break

with open(notebook_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1)
