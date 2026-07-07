import random

print("=" * 40)
print("💘 GIRL REJECTION PREDICTOR 2.0 💘")
print("=" * 40)

your_name = input("Enter Your Name: ")
girl_name = input("Enter Girl's Name: ")

print("\nAnswer these questions with yes or no.\n")

score = 0

q1 = input("Does she know your name? ")
if q1.lower() == "yes":
    score += 20

q2 = input("Does she reply to your messages? ")
if q2.lower() == "yes":
    score += 20

q3 = input("Have you talked in real life? ")
if q3.lower() == "yes":
    score += 20

q4 = input("Have you ever made her laugh? ")
if q4.lower() == "yes":
    score += 20

q5 = input("Are you confident? ")
if q5.lower() == "yes":
    score += 20

luck = random.randint(-20, 20)
score = score + luck

if score < 0:
    score = 0
elif score > 100:
    score = 100

print("\nAnalyzing...")
print("Checking WhatsApp chats...")
print("Reading body language...")
print("Scanning Instagram likes...")
print("Calculating destiny...\n")

print("-" * 40)
print("Compatibility Score:", score, "%")
print("-" * 40)

if score >= 90:
    print("🎉 Result: High chance! Go talk to her.")
elif score >= 70:
    print("😊 Result: Looking good. Don't be awkward!")
elif score >= 50:
    print("😅 Result: Maybe... depends on your conversation.")
elif score >= 30:
    print("🤝 Result: Friend zone detected.")
else:
    funny = [
        "💀 Rejected before you even spoke.",
        "😂 She thinks you're just a classmate.",
        "🏃 Her brother is already on the way.",
        "📱 You got left on 'Seen'.",
        "🙃 Better focus on your studies."
    ]
    print(random.choice(funny))

print("\n⚠️ This is just a funny game. Don't take the result seriously!")