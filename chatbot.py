import random

def chatbot():
    print(" Welcome to SmartShop Customer Support!")
    print("Type 'exit' to end the chat.\n")

    greetings = ["hello", "hi", "hey"]

    while True:
        user_input = input("You: ").lower()

        if user_input == "exit":
            print("Bot: Thank you for visiting SmartShop. Have a great day! ")
            break

        elif user_input in greetings:
            print("Bot: Hello! How can I assist you today?")

        elif "product" in user_input:
            print("Bot: We sell electronics, clothes, and accessories.")
            print("Bot: Which product are you looking for?")

        elif "order" in user_input:
            order_id = input("Bot: Please enter your order ID: ")
            print(f"Bot: Order {order_id} is currently being processed and will be delivered soon.")

        elif "return" in user_input:
            print("Bot: Our return policy allows returns within 7 days of delivery.")

        elif "contact" in user_input:
            print("Bot: You can contact us at support@smartshop.com or call 9876543210.")

        elif "thank" in user_input:
            print("Bot: You're welcome! ")

        else:
            responses = [
                "I'm sorry, I didn't understand that.",
                "Could you please rephrase your question?",
                "I'm here to help! Please ask about products, orders, or returns."
            ]

            print("Bot:", random.choice(responses))

chatbot()