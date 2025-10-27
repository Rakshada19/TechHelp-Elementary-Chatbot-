import time
# Import specific utility for Google Colab/Jupyter Notebooks to clear the console
from IPython.display import clear_output 

# --- 1. Knowledge Base (Rules and Responses) ---
# This dictionary forms the core logic of the rule-based chatbot.
KNOWLEDGE_BASE = {
    "greetings": {
        "keywords": ["hello", "hi", "hey", "good morning"],
        "response": "Hello! Welcome to TechHelp. I can assist with **Wi-Fi**, **Printer**, or **Login** issues. How can I help you today?"
    },
    "exit": {
        "keywords": ["bye", "thanks", "thank you", "end", "exit", "quit"],
        "response": "Thank you for using TechHelp. Have a great day! 👋"
    },
    "wifi": {
        "keywords": ["wifi", "internet", "connect", "network", "router"],
        "response": "I see you're having Wi-Fi issues. Please try **rebooting your router and modem** first. If that fails, check if the network name and password are correct. Does that help?"
    },
    "printer": {
        "keywords": ["printer", "print", "ink", "paper jam", "toner"],
        "response": "For printer issues, please check if the **paper tray is seated correctly** and if you have **enough ink/toner**. Is the printer cable securely plugged in?"
    },
    "login": {
        "keywords": ["login", "password", "account", "access", "username", "forgot"],
        "response": "For login problems, please **clear your browser cache and cookies**. If you forgot your password, visit the 'Forgot Password' link. *Remember: Passwords are case-sensitive!*"
    },
    "default": {
        "response": "I'm sorry, I only handle basic issues like **Wi-Fi**, **Printer**, and **Login** problems. Could you please rephrase your question? 🤔"
    }
}

# --- 2. Chatbot Processing Logic ---

def get_chatbot_response(user_input):
    """
    Processes user input and returns a predefined response based on keywords.
    """
    # 1. Standardize and tokenize the input for matching
    tokens = user_input.lower().split()
    
    # 2. Check for exit commands first
    if any(k in tokens for k in KNOWLEDGE_BASE['exit']['keywords']):
        return KNOWLEDGE_BASE['exit']['response']

    # 3. Check for specific issue keywords (Wi-Fi, Printer, Login)
    for key in ["wifi", "printer", "login"]:
        rule = KNOWLEDGE_BASE[key]
        # Use a list comprehension to check if ANY word in the user's input
        # is present in the rule's keywords list.
        if any(keyword in tokens for keyword in rule['keywords']):
            return rule['response']

    # 4. Check for greetings (if not already handled by a keyword issue)
    if any(k in tokens for k in KNOWLEDGE_BASE['greetings']['keywords']):
        return KNOWLEDGE_BASE['greetings']['response']
    
    # 5. If no specific match is found, return the default response
    return KNOWLEDGE_BASE['default']['response']

# --- 3. Main Chat Loop ---

def run_chatbot():
    """Manages the interactive conversation loop."""
    clear_output(wait=True)
    print("--- TechHelp Chatbot Initialized ---")
    print("Type 'Hello' to start or 'Exit' to quit.")
    print("-" * 35)

    is_running = True
    
    # Start with a greeting from the bot
    print(f"🤖 TechBot: {KNOWLEDGE_BASE['greetings']['response']}")

    while is_running:
        try:
            user_input = input("👤 You: ")
            
            # Get the response
            response = get_chatbot_response(user_input)
            
            # Print the response
            print(f"🤖 TechBot: {response}")

            # Check if the response was an exit message to terminate the loop
            if response == KNOWLEDGE_BASE['exit']['response']:
                is_running = False
                time.sleep(1) # Pause before final clear
                clear_output(wait=True) # Final clear for clean notebook output

        except EOFError:
            print("\nSession ended.")
            is_running = False
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            is_running = False

# --- Execute the Chatbot ---
if __name__ == "__main__":
    run_chatbot()
