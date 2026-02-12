import os
import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
from PIL import Image

# Load environment variables
load_dotenv()

# Initialize Google Gemini API
API_KEY = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=API_KEY)

# Function to get response from Gemini model
def get_gemini_response(prompt):
    try:
        # Use the `generate_text` method instead of `generate_content`
        response = genai.generate_text(
            model="text-bison-001",  # The model name (e.g., text-bison) may vary
            prompt=prompt
        )
        return response.candidates[0]['output']
    except Exception as e:
        return f"Error: {e}"

# Function to process image for the Gemini Pro model
def input_image_setup(image):
    if image is not None:
        image_bytes = image.read()
        image_parts = [{
            'mime_type': image.type,
            'bytes': image_bytes
        }]
        return image_parts
    else:
        raise FileNotFoundError("Image file required but not provided.")

# Streamlit App Configuration
st.set_page_config(page_title="AI Nutritionist App")
st.title("AI Nutritionist App")

# UI Input Section
input_prompt = st.text_input("Enter your dietary preferences or goals:", 
                             placeholder="e.g., 'I want to lose 10 pounds in 2 months'")

uploaded_image = st.file_uploader("Upload an image of your food (JPG/PNG)", 
                                  type=["jpg", "jpeg", "png"])

# If an image is uploaded, display it
if uploaded_image:
    image = Image.open(uploaded_image)
    st.image(image, caption="Uploaded Image", use_column_width=True)

# Button to calculate total calories
if st.button("Tell me the total calories"):
    if uploaded_image:
        # Process the image for model input
        try:
            image_parts = input_image_setup(uploaded_image)
            # Write a prompt for the Gemini model to analyze the image
            prompt = """
                Please analyze the image of the food and provide a breakdown of the food items along with their individual calorie counts and the total calorie count.
            """
            # Get Gemini's response
            response = get_gemini_response(prompt)
            st.write("Nutrition Analysis:")
            st.write(response)
        except FileNotFoundError as fnfe:
            st.error("No image uploaded!")
        except Exception as e:
            st.error(f"An error occurred: {e}")
    else:
        st.error("Please upload an image!")

# Optionally, display an educatio/nal section for users
st.subheader("Tips for a Healthy Diet")
st.markdown("""
- **Balance your meals**: Include a variety of food groups such as vegetables, proteins, whole grains, and healthy fats.
- **Portion control**: Be mindful of portion sizes to avoid overeating.
- **Hydration is key**: Drink enough water throughout the day.
""")
