# قاعدة بيانات بسيطة للأسئلة والإجابات
knowledge_base = {
    "hello": "Hi there!",
    "how are you": "I'm fine, thanks for asking!"
}

name = None  # لتخزين اسم المستخدم

while True:
    user_input = input("You: ").strip().lower()

    # خروج من الشات
    if user_input in ["exit", "quit"]:
        print("Bot: Goodbye!")
        break

    # تسجيل الاسم
    if name is None:
        name = user_input
        print(f"Bot: Nice to meet you, {name}!")
        continue

    # عمليات جمع وطرح
    if "+" in user_input:
        nums = user_input.split("+")
        result = int(nums[0]) + int(nums[1])
        print(f"Bot: The result is {result}")
        continue

    if "-" in user_input:
        nums = user_input.split("-")
        result = int(nums[0]) - int(nums[1])
        print(f"Bot: The result is {result}")
        continue

    # الرد على أسئلة من القاموس
    if user_input in knowledge_base:
        print(f"Bot: {knowledge_base[user_input]}")
    else:
        print("Bot: I don't know the answer to that.")
