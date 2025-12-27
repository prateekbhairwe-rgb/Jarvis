import base64
import os
from google import genai
from google.genai import types


def generate(prompt):
   client = genai.Client(
       api_key="AIzaSyDlQ4zs4aIxwMyfaW5Gbu6zwp68LgeUDQM",
   )


   model = "gemini-2.0-flash"
   contents = [
       types.Content(
           role="user",
           parts=[
               types.Part.from_text(text=prompt),
           ],
       ),
   ]
   generate_content_config = types.GenerateContentConfig(
       response_mime_type="text/plain",
   )
   Res = ""
   for chunk in client.models.generate_content_stream(
       model=model,
       contents=contents,
       config=generate_content_config,
   ):
       print(chunk.text, end="")
       Res += chunk.text


   return  Res
if __name__ == "__main__":
   generate("write a poem in hindi on ai")

