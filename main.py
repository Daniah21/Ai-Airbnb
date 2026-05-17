from langchain .chat_models import init_chat_model
import os
from dotenv import load_dotenv
import pandas as pd
import textwrap
from datetime import datetime, timedelta
from send_email import send_email

df = pd.read_csv("istanbul_airbnb_listings.csv")
df_string = df.to_string()


class Customer:
    def __init__(self, customer_name,customer_days ,customer_start_date):
        self.customer_name = customer_name
        self.customer_days = int(customer_days)
        self.customer_start_date = customer_start_date

    def date(self):
        date_format = "%d/%m/%Y"
        start_date = datetime.strptime(self.customer_start_date,date_format)
        add_day = timedelta(days=self.customer_days)
        end_date = start_date + add_day
        self.end_date = end_date.strftime(date_format)
        return self.end_date

class Airbnb:
    def __init__(self,airbnb_id):
        self.airbnb_id = int(airbnb_id)
        self.airbnb_name = df.loc[df["Listing_ID"]== self.airbnb_id, "Title"].values[0]

    def receipt(self, Customer):
        content = f"""
    Thank you for using this service.
    Here is your receipt:
    Name: {Customer.customer_name}
    Name of the airbnb: {self.airbnb_name}
    Start Date: {Customer.customer_start_date}
    End Date: {Customer.date()}
    """
        return content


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
    customer_name = input("Enter your name: ")
    customer_days = input("Enter how many days you would like to rent: ")
    customer_start_date = input("Enter your the start date you want to rent (example:11/05/2027): ")
    customer_data = Customer(customer_name=customer_name,customer_days=customer_days,customer_start_date=customer_start_date)
    body = "Subject: Airbnb Receipt \n\n" + airbnb.receipt(customer_data)
    body = body.encode("utf-8")
    send_email(body)
    print("We send you the receipt to your Email.")
else:
    print("Thank you for using this service")
