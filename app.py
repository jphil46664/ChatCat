from flask import Flask, request, jsonify
import openai

openai.api_key = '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'

app = Flask(__name__)

@app.route('/message', methods=['POST'])
def message():
    data = request.get_json()
    message = data['message']

    # Send the message to the OpenAI API.
    response = openai.Completion.create(
        engine="text-davinci-002",
        prompt=message,
        temperature=0.5,
        max_tokens=100
    )

    # Extract the generated text from the response.
    chatbot_response = response.choices[0].text.strip()
    return jsonify({'message': chatbot_response})

if __name__ == '__main__':
    app.run(debug=True)
