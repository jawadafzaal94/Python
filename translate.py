import pandas as pd
from deep_translator import GoogleTranslator
import time
import os

# ---- CONFIG ----
INPUT_FILE = os.path.expanduser("~/Downloads/Điều XK T4 2026.xlsx")
OUTPUT_FILE = os.path.expanduser("~/Downloads/Điều XK T4 2026 - Translated.xlsx")
SHEET_NAME = "Sheet1"

# ---- LOAD DATA ----
print("Loading file...")
df = pd.read_excel(INPUT_FILE, sheet_name=SHEET_NAME)
print(f"Loaded {len(df)} rows successfully!")

translator = GoogleTranslator(source='vi', target='en')

# ---- TRANSLATE FUNCTION ----
def translate_safe(text):
    try:
        if pd.isna(text) or str(text).strip() == "":
            return ""
        result = translator.translate(str(text))
        time.sleep(0.3)
        return result
    except Exception as e:
        print(f"Error translating: {text} → {e}")
        return text

# ---- APPLY TRANSLATIONS ----
total = len(df)

print(f"\nTranslating company names... (0/{total})")
company_translations = []
for i, val in enumerate(df['Công ty XK']):
    company_translations.append(translate_safe(val))
    if (i + 1) % 10 == 0:
        print(f"  Company names: {i+1}/{total} done...")
df['Company Name EN'] = company_translations

print(f"\nTranslating addresses... (0/{total})")
address_translations = []
for i, val in enumerate(df['Địa chỉ Cty XK']):
    address_translations.append(translate_safe(val))
    if (i + 1) % 10 == 0:
        print(f"  Addresses: {i+1}/{total} done...")
df['Address EN'] = address_translations

# ---- SAVE OUTPUT ----
df.to_excel(OUTPUT_FILE, index=False)
print(f"\n✅ Done! Translated file saved to:\n{OUTPUT_FILE}")