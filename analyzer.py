import json
import glob
import os
import pandas as pd

def scan_files(folder_path):
    print(f"--- 🩺 Medi-Vigilante Initializing... Target: {folder_path} ---")
    
    # Find all .json files in the directory
    files = glob.glob(os.path.join(folder_path, "*.json"))
    
    if not files:
        print("❌ ERROR: No .json files found in this directory!")
        return

    print(f"✅ {len(files)} synthetic patient records found. Starting analysis...\n")

    all_data = []

    for file in files:
        with open(file, 'r', encoding='utf-8') as f:
            try:
                data = json.load(f)
                
                # Extract Patient Name
                patient_name = "Unknown"
                entries = data.get('entry', [])
                
                for entry in entries:
                    resource = entry.get('resource', {})
                    if resource.get('resourceType') == 'Patient':
                        name_data = resource.get('name', [{}])[0]
                        given = name_data.get('given', [''])[0]
                        family = name_data.get('family', '')
                        patient_name = f"{given} {family}"
                        break
                
                # Extract Claims (Invoices)
                for entry in entries:
                    resource = entry.get('resource', {})
                    if resource.get('resourceType') == 'Claim':
                        claim_id = resource.get('id')
                        status = resource.get('status')
                        total_amount = resource.get('total', {}).get('value', 0)
                        currency = resource.get('total', {}).get('currency', 'USD')
                        
                        items = []
                        for item in resource.get('item', []):
                            service = item.get('productOrService', {}).get('text', 'Unknown Service')
                            items.append(service)
                        
                        all_data.append({
                            'Patient': patient_name,
                            'Claim ID': claim_id,
                            'Status': status,
                            'Amount': f"{total_amount} {currency}",
                            'Services': ", ".join(items)
                        })
                        
            except Exception as e:
                print(f"⚠️ Error reading {file}: {e}")

    if all_data:
        df = pd.DataFrame(all_data)
        print("\n=== 📊 CLAIMS REPORT (TOP 10) ===")
        print(df.head(10).to_string(index=False))
        print(f"\n✅ Total {len(df)} claims processed successfully.")
        print("\n💡 NOTE: This is synthetic data. Ready for AI processing.")
    else:
        print("❌ No claims found.")

if __name__ == "__main__":
    # Get folder path from user
    path = input("Please drag and drop your 'fhir' folder here and press Enter: ")
    path = path.strip().strip("'").strip('"')
    scan_files(path)