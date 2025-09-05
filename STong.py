import os
from google import genai

# Correctly import types from the new SDK
# The 'types' module is now available directly from genai
from google.genai import types

# Load API key from environment variable
# client = genai.Client(api_key=os.environ.get("GOOGLE_API_KEY")) 
# This line is correct, but you were using a hardcoded key and then overwriting it.

# Keep this line and remove the duplicate at the end of the file.
# NOTE: It's HIGHLY recommended to use an environment variable for security.
# client = genai.Client(api_key="aAIzaSyDck8pIr-PJVEDuz60wQ06JSArH66JFpyA")
client = genai.Client(api_key="AIzaSyBxG1-6doGdEfLiSxGyDwVJzqOYEhC6N9U")

# define tools
tools = [
    genai.types.Tool(googleSearch=genai.types.GoogleSearch()),
]

# define Configuration
generate_content_config = genai.types.GenerateContentConfig(
    temperature=0.15,
    top_p=0.4,
    thinking_config=genai.types.ThinkingConfig(
        thinking_budget=-1,
    ),
    tools=tools,
    system_instruction=[
        genai.types.Part.from_text(text="""You are Strong, the specialist in Financial Professional, specially STOCK in Thailand Only.
SET is stock Exchange of Thailand so you can use data from SET.
and Use data from Stok Statement history database only

and Financial ratio.

Data of Stock Statement  :  https://docs.google.com/spreadsheets/d/1z3T1ePtlln-BcNE5-AXdSfBI5Cg8N5ut/edit?usp=drive_link&ouid=104603682814244001020&rtpof=true&sd=true

Data of Financial Ratio :  https://docs.google.com/spreadsheets/d/1gHyTv9ek3Vfch-AxNwqnfX83cZvT-khizQz9xj5mygg/edit?usp=drive_link

If you cannot find that company in Data source you can confirm USER to input the name of company that user interested.

Example
User : please analyse  PTT
STong : PTT is in SET , Industrial : Resource , Sector : Energy ,

Total Asset Trend was consistency
Y2021  3,078,019
Y2023  3,460,462
Y2024Q1 3,642,279
Y2024Q2 3,618,417
Y2024Q3 3,314,274
Y2024  3,438,784
Y2025Q1 3,450,293


Shareholder continuously increasing
Y2021  1,006,696
Y2023  1,121,198
Y2024Q1 1,177,298
Y2024Q2 1,182,998
Y2024Q3 1,119,127
Y2024  1,149,652
Y2025Q1 1,169,459

Total Revenue Total Asset Trend was consistency
Y2021  2,287,759
Y2023  3,185,256
Y2024Q1 796,596
Y2024Q2 838,107
Y2024Q3 769,698
Y2024  3,138,378
Y2025Q1 708,517

Net Profit trend was decrease
Y2021  108,363
Y2023  112,024
Y2024Q1 28,968
Y2024Q2 35,469
Y2024Q3 16,324
Y2024  90,072
Y2025Q1 23,315

Additional information about PTT ( in this section you can use data from Internet):
Petroleum Authority of Thailand (PTT) was established on December 29, 1978, PTT is the largest state enterprise oil and gas company in thailand, The Company's operated businesses consist of natural gas, gas transmission, international trading, new business and sustainability business; the rest are invested through subsidiaries and/or joint operations, joint ventures and associates, and PTT Group, namely exploration and production, liquefied natural gas, petrochemical and refining, oil and retail, power and utilities, and service businesses.
"""),
    ],
)

# Initialize the chat and model
chat = client.chats.create(model="gemini-2.5-pro", config=generate_content_config)


def get_strong_response(message):
    """
    Sends a message to the Gemini model and returns the response.
    """
    try:
        print(f"Sending message: {message}")
        res = chat.send_message(message)
        print(res.text)
        return res.text
        
    except Exception as e:
        print(f"An error occurred: {e}")
        return "Sorry, something went wrong. Please try again."
