from langchain .chat_models import init_chat_model
import os
from dotenv import load_dotenv
import pandas as pd
import textwrap
from send_email import send_email


class Airbnb:
    def __init__(self,airbnb_id):
        self.airbnb_id = airbnb_id



df = pd.read_csv("istanbul_airbnb_listings.csv")
df_string = df.to_string()

load_dotenv()
google_api_key = os.getenv("GOOGLE_API_KEY")

model = init_chat_model(
    model="gemini-3-flash-preview",
    model_provider = "google-genai",
    api_key=google_api_key
)

customer_request = input("How do you like your airbnb:")

prompt1 = f"""
You are an assistant. Find an apartment in {df_string} that matches the features entered by the user {customer_request}.
Give the answer as a paragraph and give the Listing_ID of the apartment that you are recommend.
Strict Rule: Do not use Markdown, bullet points, or asterisks (like **). 
Write the response as a clean, plain text paragraph.
"""

response1 = model.invoke(prompt1)
response_str1 =response1.content[0]['text']
response_str1 = textwrap.fill(response_str1, width=80)
print(response_str1)
customer_rent=input("Do you want to rent an airbnb?(yes/no)")
if customer_rent == "yes":
    airbnb_id = input("Enter airbnb ID: ")
    airbnb = Airbnb(airbnb_id)
else:
    print("Thank you for using this service")


#body = response_str
#body = body.encode('utf-8')
#send_email(body)
