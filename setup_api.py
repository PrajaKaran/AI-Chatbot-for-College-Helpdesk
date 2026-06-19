import os

def main():
    print("="*60)
    print("🎓 College AI Helpdesk - Gemini API Setup")
    print("="*60)
    print("To enable the Smart Fallback using Google's Gemini AI, you")
    print("must provide your own free Gemini API key.")
    print("")
    print("If you don't have one, please get it here (100% Free):")
    print("👉 https://aistudio.google.com/app/apikey")
    print("="*60)
    
    api_key = input("\nPlease paste your Gemini API Key here and press Enter: ").strip()
    
    if not api_key:
        print("\n❌ Error: You didn't enter anything. Setup aborted.")
        return

    with open(".env", "w") as f:
        f.write(f"GEMINI_API_KEY={api_key}\n")
    
    print("\n✅ Success! Your API key has been saved to the '.env' file.")
    print("You can now start the chatbot server by running:")
    print("python app.py")

if __name__ == "__main__":
    main()
