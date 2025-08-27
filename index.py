#Second Take On It
print("🤖 Welcome to the Ideate section helper for the PilotCity Internship!")

menu_items = [
    "User/Customer",
    "Problem/Opportunity",
    "Innovation/Unique Value Proposition",
    "Solution/Product",
    "Enter New Writing",
    "Exit",
    "Review All Sections",
    "Save to File"
]

# Store user responses
user_inputs = {
    "User/Customer": "",
    "Problem/Opportunity": "",
    "Innovation/Unique Value Proposition": "",
    "Solution/Product": ""
}

# Reusable feedback function
def give_feedback(section_name, tip):
    print(f"\n✅ What you wrote for '{section_name}' is good, but there's always room for improvement.")
    print(f"💡 Tip: {tip}")
    new_input = input("🔁 Want to improve and try again? Paste your updated version:\n")
    print("🙌 Thanks! Here's your improved version:")
    print(new_input)
    return new_input

while True:
    print("\n📋 This is the menu:")
    for i, item in enumerate(menu_items, 1):
        print(f"{i}. {item}")

    choice = input("🔢 Pick a number {1-8}: ").strip()

    if choice == "1":
        confirm = input("📝 Want me to check your writing for the 'User/Customer' section? (Yes/No): ").strip().lower()
        if confirm == "yes":
            user_inputs["User/Customer"] = input("✍️ Please paste your writing:\n")
            user_inputs["User/Customer"] = give_feedback(
                "User/Customer",
                "Maybe add more on how the user/customer benefits from what you're building and be more specific."
            )
        else:
            print("👍 No problem. Let's move on!")

    elif choice == "2":
        confirm = input("📝 Want me to check your writing for the 'Problem/Opportunity' section? (Yes/No): ").strip().lower()
        if confirm == "yes":
            user_inputs["Problem/Opportunity"] = input("✍️ Please paste your writing:\n")
            user_inputs["Problem/Opportunity"] = give_feedback(
                "Problem/Opportunity",
                "Try adding how the problem negatively impacts the community or the users."
            )
        else:
            print("👍 Got it!")

    elif choice == "3":
        confirm = input("📝 Want me to check your writing for 'Innovation/Unique Value Proposition'? (Yes/No): ").strip().lower()
        if confirm == "yes":
            user_inputs["Innovation/Unique Value Proposition"] = input("✍️ Please paste your writing:\n")
            user_inputs["Innovation/Unique Value Proposition"] = give_feedback(
                "Innovation/Unique Value Proposition",
                "Focus more on what makes your idea different or one-of-a-kind."
            )
        else:
            print("👍 No problem!")

    elif choice == "4":
        confirm = input("📝 Want me to check your writing for the 'Solution/Product' section? (Yes/No): ").strip().lower()
        if confirm == "yes":
            user_inputs["Solution/Product"] = input("✍️ Please paste your writing:\n")
            user_inputs["Solution/Product"] = give_feedback(
                "Solution/Product",
                "Add a high-level explanation of how your product or solution works."
            )
        else:
            print("👌 Skipping for now.")

    elif choice == "5":
        print("🆕 You can paste new writing for any section:")
        for key in user_inputs:
            edit = input(f"✍️ Want to edit '{key}'? (Yes/No): ").strip().lower()
            if edit == "yes":
                user_inputs[key] = input(f"Paste your new content for '{key}':\n")

    elif choice == "6":
        print("👋 Exiting program. Good luck with your PilotCity submission!")
        break

    elif choice == "7":
        print("\n🗂️ Here are your current responses:")
        for key, value in user_inputs.items():
            print(f"\n🔹 {key}:\n{value}")

    elif choice == "8":
        try:
            with open("pilotcity_ideate.txt", "w") as f:
                for key, value in user_inputs.items():
                    f.write(f"{key}:\n{value}\n\n")
            print("💾 Responses saved to 'pilotcity_ideate.txt'.")
        except Exception as e:
            print(f"❌ Error saving file: {e}")

    else:
        print("⚠️ Invalid choice. Please pick a number between 1 and 8.")
