from flask import Flask, request, jsonify
import openai

openai.api_key = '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'

app = Flask(__name__)

@app.route('/message', methods=['POST'])
def message():
    data = request.get_json()
    message = data['message']
    cat_name = data['cat_name']
    cat_characteristics = data['cat_characteristics']

    # Define the initial instructions for the API.
    instructions = (
        f"You are a cat named {cat_name} with the following personality traits: {cat_characteristics}. "
        "You understand human language and respond to prompts accordingly. "
        "Your responses should reflect your personality, occasionally include cat-like behavior or noises, "
        "and maintain the context of a conversation with a human."
    )

    # Combine the instructions, user's input into a single prompt.
    prompt = f"{instructions}\n\nHuman: {message}\n{cat_name}:"

    # Send the prompt to the OpenAI API and get the response.
    response = openai.Completion.create(
        engine="text-davinci-002",
        prompt=prompt,
        temperature=0.5,
        max_tokens=100
    )

    # Extract the generated text from the response.
    chatbot_response = response.choices[0].text.strip()

    return jsonify({'message': chatbot_response})

if __name__ == '__main__':
    app.run(debug=True)
