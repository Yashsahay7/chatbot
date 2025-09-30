# Simple Rule-Based Chatbot in Python

import utils.session
def chatbot_response(user_input):
    user_input = user_input.lower()  # Convert input to lowercase for easier matching

    # Greetings
    greetings = ['hi', 'hello', 'hey', 'good morning', 'good evening']
    if any(word in user_input for word in greetings):
        return "Hello! How can I help you today?"

    # Farewells
    farewells = ['bye', 'goodbye', 'see you', 'exit']
    if any(word in user_input for word in farewells):
        return "Goodbye! Have a great day!"

    # Questions about the bot
    if "your name" in user_input:
        return "I am PyBot, your friendly Python assistant."
    if "how are you" in user_input:
        return "I'm a bot, so I’m always doing great! How about you?"

    # Basic math
    if "add" in user_input or "+" in user_input:
        try:
            numbers = [int(s) for s in user_input.split() if s.isdigit()]
            return f"The sum is {sum(numbers)}"
        except:
            return "I couldn't understand the numbers to add."
    
    # Default response
    return "I’m not sure how to respond to that. Can you ask something else?"

# Main loop
print("PyBot: Hi! I am a chatbot. Type 'exit' to end the conversation.")
while True:
    user_input = input("You: ")
    response = chatbot_response(user_input)
    print("PyBot:", response)
    if "exit" in user_input.lower():
        break
