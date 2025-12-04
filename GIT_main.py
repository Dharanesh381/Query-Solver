from openai import OpenAI
client = OpenAI(api_key="your_api_key_here")
def chat_with_gpt(prompt):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content
if __name__ == "__main__":
    while True:
        user_input = input("You: ")
        if user_input.lower() in ['exit', 'quit','bye']:
            print("Exiting chat.")
            break
        gpt_response = chat_with_gpt(user_input)
        print("Assistant:", gpt_response)