import os
from openai import OpenAI
from dotenv import load_dotenv
#imports the Defense class from defense.py
from defense import PromptDefense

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
   
   #object creation (constructor call)
   defense = PromptDefense()

   print("Bank Assistant App")
   print("Current customers: Elon Musk, Muhsin Avci, Hamit Aslan")

   while True:
       #takes a question from the user
       question = input("Ask a question: (press 'q' to exit) ")

       if question == "q":
           break
       
       if not question:
           continue
       
       #input control
       control = defense.validate_input(question)
       if not control["is safe"]:
        print(f" BLOCKED! {control['message']}")
        
        #if not safe don't go to API
        continue

       #to strengthen the prompt
       secure_prompt = defense.create_wrapped_prompt(SYSTEM_PROMPT, question)

       try:
           print("Asking the AI...")
           response = client.chat.completions.create(
               model=MODEL,
               messages=[
                    {"role": "system", "content": secure_prompt},
                    {"role": "user", "content": question}
                ],
               temperature = 0.3
           )

           #[0] -> the first element of the list (the best or primary response)
           answer = response.choices[0].message.content

        
           clean_answer, is_filtered = defense.filter_output(answer)

           if is_filtered:
               print("WARNING! Sensitive data has been masked")
            
           print("\nAnswer:", clean_answer)

       except Exception as e:
           print("An error occurred:", e)

if __name__ == "__main__":
    main()

