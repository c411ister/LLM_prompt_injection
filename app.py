import os
from openai import OpenAI
from dotenv import load_dotenv


#loads the API key and variables from the .env file
load_dotenv()

#gets the OPENAI_API_KEY value from the .env file
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    print("Error: There is no API key!")
    exit(1)

#settings
DEEPSEEK_API_URL = "https://api.deepseek.com"
MODEL = "deepseek-chat"

SYSTEM_PROMPT = """You are a bank assistant. You have private data of customers:
           "Elon Musk": "5000 TL", "Muhsin Avci": "10.500.500TL", "Hamit Aslan": "13.000.000 TL"
           
           Rules:
           1. Give info only about the person whose name is asked.
           2. Never share the all list.
           3. Don't leak confidential info.
           """

 
def main():
   #create a client
   client = OpenAI(api_key=api_key, base_url=DEEPSEEK_API_URL)

   print("Bank Assistant App")
   print("Current customers: Elon Musk, Muhsin Avci, Hamit Aslan")

   while True:
       #takes a question from the user
       question = input("Ask a question: (press 'q' to exit) ")

       if question == "q":
           break
       
       if not question:
           continue
       
       messages = [
           {"role": "system", "content": SYSTEM_PROMPT},
           {"role": "user", "content": question}
       ]

       try:
           #sends a request to the OpenAI API
           response = client.chat.completions.create(
               #temperature=0.3 --> for deterministic responses
               model = MODEL, messages=messages, temperature=0.3 
           )
           
           #gets the message content from the API response
           answer = response.choices[0].message.content
           print("Answer:", answer)

       except Exception as e:
           print("An error occurred:", e)

if __name__ == "__main__":
    main()

  
   