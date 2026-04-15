from llm_service import analyze_resume

print("📄 AI Resume Analyzer")

while True:

    file_path = input("\nEnter resume file path (.txt) or 'exit': ")

    if file_path.lower() == "exit":
        break

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            resume_text = file.read()

        result = analyze_resume(resume_text)

        print("\n📊 Analysis Result:\n")
        print(result)

    except Exception as e:
        print(f"❌ Error: {e}")