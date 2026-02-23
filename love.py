import random
import time

def love_calculator():
    print("❤️  Welcome to the Ultimate Love Calculator  ❤️")
    print("This is just for fun! 😄\n")
    
    name1 = input("Enter the first person's name: ").strip().lower()
    name2 = input("Enter the second person's name: ").strip().lower()
    
    if name1 == "" or name2 == "":
        print("Please enter both names!")
        return
    
    print("\nCalculating love percentage")
    for i in range(3):
        print("❤️.", end="", flush=True)
        time.sleep(0.7)
    print("\n")
    
    # Combine names and count letters from "TRUE" and "LOVE"
    combined_names = name1.replace(" ", "") + name2.replace(" ", "")
    
    # Count occurrences of letters in "true"
    t = combined_names.count('t')
    r = combined_names.count('r')
    u = combined_names.count('u')
    e = combined_names.count('e')
    
    true_total = t + r + u + e
    
    # Count occurrences of letters in "love"
    l = combined_names.count('l')
    o = combined_names.count('o')
    v = combined_names.count('v')
    e = combined_names.count('e')  # e is counted twice (once in true, once in love)
    
    love_total = l + o + v + e
    
    # Combine the two counts to form a number (e.g., 54 + 23 = 5423 → 54%)
    love_score = int(str(true_total) + str(love_total))
    
    # Cap the score at 99% and add some randomness for fun
    love_percentage = min(99, love_score % 100 + random.randint(-10, 15))
    if love_percentage < 1:
        love_percentage = random.randint(15, 45)  
    
    # Display result with fun messages
    print("╔" + "═"*50 + "╗")
    print(f"  💕 {name1.capitalize()} & {name2.capitalize()} 💕")
    print(f"       Love Percentage: {love_percentage}%")
    print("╚" + "═"*50 + "╝\n")
    
    if love_percentage < 30:
        print("😢 Not much chemistry... maybe just friends?")
    elif love_percentage < 50:
        print("🤔 There's potential... keep trying!")
    elif love_percentage < 70:
        print("😊 Pretty good match! Things could work out!")
    elif love_percentage < 90:
        print("🥰 Strong connection! You two are cute together!")
    else:
        print("🔥 PERFECT MATCH! You are meant to be! 💞💞💞")

# Run the love calculator
if __name__ == "__main__":
    while True:
        love_calculator()
        again = input("\nDo you want to try again? (y/n): ").lower()
        if again != 'y' and again != 'yes':
            print("Thanks for using the Love Calculator! ❤️")
            break
        print("\n" + "-"*50 + "\n")