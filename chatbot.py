import os
from openai import OpenAI
#intialize OpenAI client with your API key
client = OpenAI(api_key="")
from PIL import Image
import matplotlib.pyplot as plt

def show_logo():
    try:
        img = Image.open("logo.jpg")  # your image file
        plt.imshow(img)
        plt.axis('off')
        plt.title("Watenga Graduation Gowns")
        plt.show()
    except:
        print("Logo image not found. Please ensure 'logo.jpg' is in the same folder.")

def chatbot():
    # Show logo at start
    show_logo()

    print("Hello, Welcome to watenga graduation gowns,How can I assist you?")

    while True:
        user_input = input("\nYou: ").lower()

        # Exit
        if user_input in ["exit", "quit", "bye"]:
            print("Bot: Thank you for visiting us today.")
            print("Bot: Contact us anytime at 0705428440 or watengagowns@gmail.com")
            break

        # Greeting
        elif "hello" in user_input or "hi" in user_input:
            print("Bot: Hello! Karibu Watenga Graduation Gowns. How can I assist you?")

        # Prices
        elif "price" in user_input:
            print("Bot: Here are our gown prices:")
            print("• Pre-school: Ksh 700 per day")
            print("• Diploma: Ksh 500 for 3 days or Ksh 800 for 7 days")
            print("• Degree: Ksh 800 for one week")
            print("• PhD: Ksh 2000 for one day")
            print("• International High School: Ksh 2000")

        elif "pre-school" in user_input or "preschool" in user_input:
            print("Bot: Pre-school gowns cost s700 per for one day.")

        elif "diploma" in user_input:
            print("Bot: Diploma gowns cost 500 for 3 days or 800 for 7 days.")

        elif "degree" in user_input:
            print("Bot: Degree gowns cost 800 for one week.")

        elif "phd" in user_input:
            print("Bot: PhD gowns cost 2000 for one day.")

        elif "international" in user_input or "high school" in user_input:
            print("Bot: International high school gowns cost 2000.")

        # Categories
        elif "pre" in user_input:
            print("Bot: Pre-school gowns cost 700 per for one day.")

        elif "diploma" in user_input:
            print("Bot: Diploma gowns cost 500 for 3 days and 800 for 7 days.")

        elif "degree" in user_input:
            print("Bot: Degree gowns cost 800 for one week.")

        elif "phd" in user_input:
            print("Bot: PhD gowns cost 2000 for one day.")

        elif "international" in user_input:
            print("Bot: International high school gowns cost 2000.")

        # Transport
        elif "transport" in user_input or "delivery" in user_input:
            print("Bot: Transportation inside Nairobi is free and at a cost outside Nairobi.")

        # Loss policy
        elif "loss" in user_input:
            print("Bot: In case of loss, the cost is 5000 per piece.")

        # Colors
        elif "color" in user_input or "hood" in user_input:
            print("Bot: Our gowns are black with hoodie colors: red, gold, sky blue, dark blue, yellow, and green.")

        # Contact info
        elif "contact" in user_input or "phone" in user_input or "email" in user_input:
            print("Bot: You can reach us via:")
            print("📞 Phone: 0705428440")
            print("📧 Email: watengagowns@gmail.com")

        # Booking
        elif "book" in user_input or "order" in user_input:
            print("Bot: To place an order, kindly provide:")
            print("• Gown type")
            print("• Duration")
            print("• Location")
            print("Or contact us directly at 0705428440")

        # Default
        else:
            print("Bot: Sorry, I didn't understand that.")
            print("You can ask about prices, gowns, transport, colors, or contact info.")

# Run chatbot
chatbot()
