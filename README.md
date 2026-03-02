# CSV Parser - Quick Start Guide

## Overview
This parser cleans Shopify product export CSV files by:
- ✅ Removing HTML tags from all fields
- ✅ Consolidating multiple rows per product into one row
- ✅ Collecting all image URLs in a single "All Image URLs" column
- ✅ Properly formatting for Excel/Google Sheets

## Files
- `universal_parser.py` - The main parser script
- `products_export_1.csv` - Your input CSV file (example)
- `products_cleaned_final.csv` - The cleaned output file

## How to Use

### For Any New CSV File:

1. **Place your CSV file** in the `parsher` folder

2. **Open `universal_parser.py`** and change line 18:
   ```python
   INPUT_CSV_FILE = 'your_new_file.csv'  # Change this to your CSV filename
   ```

3. **Run the parser**:
   ```bash
   python universal_parser.py
   ```

4. **Get your clean CSV**: Find `products_cleaned_final.csv` in the same folder

## Example

```bash
# If you have a file called "products_february.csv"
# Edit line 18 in universal_parser.py:
INPUT_CSV_FILE = 'products_february.csv'

# Then run:
python universal_parser.py
```

That's it! Your cleaned CSV will be ready to use.
