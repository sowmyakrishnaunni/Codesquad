import streamlit as st
import openai
import os

# Initialize the OpenAI API (assuming you are using an AI service)
openai.api_key = "your-openai-api-key"  # Set your API key from IBM or OpenAI

# Setting up the title and description of the app
st.title('GenAI Project using IBM & Streamlit')
st.markdown("This is a GenAI-based app that interacts with AI models from IBM/ OpenAI to generate insights, content, or other tasks.")

# Define a function to generate text from a prompt
def generate_ai_response(prompt):
    response = openai.Completion.create(
        engine="text-davinci-003",  # Use the correct engine or IBM model name
        prompt=prompt,
        max_tokens=100,  # Control the response length
        temperature=0.7  # Control randomness
    )
    return response.choices[0].text.strip()

# Input field for user to type a prompt
user_prompt = st.text_area('Enter a prompt for the AI model', '')

if st.button('Generate'):
    if user_prompt:
        # Call the AI response generation function
        result = generate_ai_response(user_prompt)
        st.write("### Generated Response:")
        st.write(result)
    else:
        st.warning("Please enter a prompt.")

# You can also add functionality like displaying the model's choice, tweaking temperature, max tokens, etc.
