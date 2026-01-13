"""
Universal CSV Parser and Cleaner
---------------------------------
This script parses any Shopify product export CSV and creates a clean output:
- Removes HTML tags from all fields
- Consolidates multiple rows per product into one row
- Collects all image URLs in a single field
- Properly quotes all fields for Excel/spreadsheet compatibility

HOW TO USE:
1. Place your CSV file in the same directory as this script
2. Change INPUT_CSV_FILE to your CSV filename
3. Run: python universal_parser.py
"""

import csv
import os
import re

# ============================================================================
# CONFIGURATION - CHANGE THESE VALUES FOR YOUR CSV
# ============================================================================
INPUT_CSV_FILE = 'products_export_1.csv'  # Change this to your CSV filename
OUTPUT_CSV_FILE = 'products_cleaned_final.csv'  # Output filename

# Define the columns to include in the output
OUTPUT_COLUMNS = [
    'Handle','Title','Body (HTML)','Vendor','Product Category','Type','Tags','Published',
    'Option1 Name','Option1 Value','Option1 Linked To','Option2 Name','Option2 Value','Option2 Linked To',
    'Option3 Name','Option3 Value','Option3 Linked To','Variant SKU','Variant Grams','Variant Inventory Tracker',
    'Variant Inventory Qty','Variant Inventory Policy','Variant Fulfillment Service','Variant Price',
    'Variant Compare At Price','Variant Requires Shipping','Variant Taxable','Unit Price Total Measure',
    'Unit Price Total Measure Unit','Unit Price Base Measure','Unit Price Base Measure Unit','Variant Barcode',
    'Image Src','Image Position','Image Alt Text','Gift Card','SEO Title','SEO Description',
    'Product rating count (product.metafields.reviews.rating_count)',
    'Complementary products (product.metafields.shopify--discovery--product_recommendation.complementary_products)',
    'Related products (product.metafields.shopify--discovery--product_recommendation.related_products)',
    'Related products settings (product.metafields.shopify--discovery--product_recommendation.related_products_display)',
    'Search product boosts (product.metafields.shopify--discovery--product_search_boost.queries)',
    'Variant Image','Variant Weight Unit','Variant Tax Code','Cost per item','Status',
    'All Image URLs'  # New consolidated image column
]
# ============================================================================

def strip_html(text):
    """Remove HTML tags and clean up text"""
    if not isinstance(text, str):
        return text
    # Remove HTML tags
    text = re.sub(r'<[^>]*>', '', text)
    # Replace HTML entities
    text = text.replace('&amp;', '&')
    text = text.replace('&nbsp;', ' ')
    text = text.replace('&lt;', '<')
    text = text.replace('&gt;', '>')
    # Remove extra whitespace
    text = ' '.join(text.split())
    return text.strip()

def parse_csv():
    """Parse the input CSV and create a clean consolidated output"""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_path = os.path.join(script_dir, INPUT_CSV_FILE)
    output_path = os.path.join(script_dir, OUTPUT_CSV_FILE)
    
    # Check if input file exists
    if not os.path.exists(input_path):
        print(f"❌ ERROR: Input file '{INPUT_CSV_FILE}' not found in {script_dir}")
        print(f"   Please make sure the file exists and update INPUT_CSV_FILE in the script.")
        return
    
    print(f"📂 Reading: {INPUT_CSV_FILE}")
    
    products = {}  # Dictionary to store products by handle
    
    try:
        with open(input_path, 'r', encoding='utf-8') as infile:
            reader = csv.DictReader(infile)
            
            for row_num, row in enumerate(reader, start=2):
                handle = row.get('Handle', '').strip()
                if not handle:
                    continue
                    
                # Collect image URL for this row
                image_url = row.get('Image Src', '').strip()
                
                if handle not in products:
                    # First row for this product - store all data
                    clean_row = {}
                    for col in OUTPUT_COLUMNS[:-1]:  # All except 'All Image URLs'
                        value = row.get(col, '').strip()
                        # Strip HTML from all fields
                        clean_row[col] = strip_html(value) if value else ''
                    clean_row['All Image URLs'] = image_url if image_url else ''
                    products[handle] = clean_row
                else:
                    # Additional row - just collect image URL
                    if image_url and image_url not in products[handle]['All Image URLs']:
                        if products[handle]['All Image URLs']:
                            products[handle]['All Image URLs'] += ' | ' + image_url
                        else:
                            products[handle]['All Image URLs'] = image_url
        
        # Write consolidated data
        with open(output_path, 'w', encoding='utf-8', newline='') as outfile:
            writer = csv.DictWriter(outfile, fieldnames=OUTPUT_COLUMNS, quoting=csv.QUOTE_ALL)
            writer.writeheader()
            writer.writerows(products.values())
        
        print(f"✅ Success! Clean CSV written to: {OUTPUT_CSV_FILE}")
        print(f"📊 Total unique products: {len(products)}")
        
        # Show sample of first product
        if products:
            first_product = list(products.values())[0]
            print(f"\n📦 Sample product:")
            print(f"   Handle: {first_product['Handle']}")
            print(f"   Title: {first_product['Title'][:60]}...")
            print(f"   Vendor: {first_product['Vendor']}")
            print(f"   Price: ${first_product['Variant Price']}")
            images = first_product['All Image URLs'].split(' | ') if first_product['All Image URLs'] else []
            print(f"   Images: {len(images)} URL(s)")
            
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    print("=" * 70)
    print("Universal CSV Parser and Cleaner")
    print("=" * 70)
    parse_csv()
    print("=" * 70)
