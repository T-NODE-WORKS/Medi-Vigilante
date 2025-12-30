import google.generativeai as genai
import os

# --- CONFIGURATION ---
# SECURITY WARNING: Never share this key on public repositories!
# When uploading to GitHub, leave this blank or use Environment Variables.
API_KEY = os.getenv("GOOGLE_API_KEY", "PASTE_YOUR_KEY_HERE")

# Initialize Google Gemini 3 Pro (The Diamond Drill)
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-3-pro-preview')

def generate_appeal_letter():
    print("--- ⚖️ Medi-Vigilante: Legal AI Module Initializing... ---")

    # SCENARIO: Simulated denial for patient "Wally311"
    patient_case = """
    PATIENT NAME: Wally311 Bayer639
    CLAIM AMOUNT: 1075.86 USD
    PROCEDURES: General examination, Blood glucose testing strips.
    DIAGNOSIS: Chronic neck pain, Severe Stress.
    DENIAL REASON: Insurer claims "Services not medically necessary" for the diagnosis.
    """

    print("\n📝 Analyzing Case File...")
    print(f"Target: Wally311 | Amount: $1075 | Issue: Medical Necessity Denial")

    # The Master Prompt
    prompt = f"""
    ROLE: You are an expert Health Law Attorney specializing in insurance appeals.
    TASK: Write a formal, aggressive, and legally grounded appeal letter to the insurance company.
    
    CASE DATA:
    {patient_case}
    
    INSTRUCTIONS:
    1. Language: Professional Legal English.
    2. Argument: Connect stress/chronic pain to cortisol levels and glucose spikes to justify the testing.
    3. Tone: Firm, citing fiduciary duties and bad faith practices.
    4. Sign-off: "T-NODE Legal AI - Lead Counsel".
    """

    print("🧠 Generating Legal Argument... (Gemini 3 Pro Active)...")
    
    try:
        response = model.generate_content(prompt)
        
        print("\n" + "="*50)
        print("       GENERATED APPEAL LETTER")
        print("="*50 + "\n")
        print(response.text)
        print("\n" + "="*50)
        print("✅ Appeal letter generated successfully. Ready for dispatch.")
        
    except Exception as e:
        print(f"❌ Critical Error: {e}")

if __name__ == "__main__":
    generate_appeal_letter()