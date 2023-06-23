import openai

# Set up the OpenAI API key for authentication.
openai.api_key = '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'  # Replace 'your-api-key' with your actual OpenAI API key.

def get_user_input():
    """Function to take the user's input."""
    user_input = input("You: ")
    return user_input

def generate_chatbot_response(user_input, cat_name, cat_characteristics):
    """Function to generate responses from the chatbot."""
    # Define the initial instructions for the API.
    instructions = (
        f"You are a cat named {cat_name} with the following personality traits: {cat_characteristics}. "
        "You understand human language and respond to prompts accordingly. "
        "Your responses should reflect your personality, occasionally include cat-like behavior or noises, "
        "and maintain the context of a conversation with a human."
    )

    # Combine the instructions, user's input into a single prompt.
    prompt = f"{instructions}\n\nHuman: {user_input}\n{cat_name}:"

    # Use the OpenAI API to generate a response.
    response = openai.Completion.create(
        engine="text-davinci-002",
        prompt=prompt,
        temperature=0.5,
        max_tokens=100
    )
    
    # Extract the generated text from the response.
    chatbot_response = response.choices[0].text.strip()
    
    return chatbot_response

def main():
    """Main loop that repeatedly takes user input, generates a chatbot response, and then displays the response to the user."""
    try:
        # Prompt the user for the cat's name and personality.
        cat_name = input("What is the cat's name? ")
        cat_characteristics = input("Please describe the cat's personality: ")
        
        while True:
            user_input = get_user_input()
            if user_input.lower() == "quit":
                break
            chatbot_response = generate_chatbot_response(user_input, cat_name, cat_characteristics)
            print(f"{cat_name}: {chatbot_response}")
    
    except Exception as e:
        print(f"An error occurred: {str(e)}")

if __name__ == "__main__":
    main()
