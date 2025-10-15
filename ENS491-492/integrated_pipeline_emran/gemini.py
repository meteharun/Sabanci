import google.generativeai as genai
import pathlib
import textwrap
import os
from dotenv import load_dotenv
from IPython.display import display
from IPython.display import Markdown
import PIL.Image


load_dotenv()

def to_markdown(text):
  text = text.replace('•', '  *')
  return Markdown(textwrap.indent(text, '> ', predicate=lambda _: True))

GOOGLE_API_KEY=os.getenv('GEMINI_API_KEY')
genai.configure(api_key=GOOGLE_API_KEY)
model = genai.GenerativeModel('gemini-pro')
visual_model = genai.GenerativeModel('gemini-pro-vision')

def gemini_integration(prompt):
    response = model.generate_content(prompt)
    return response.text

def gemini_visual(img_path):
    img = PIL.Image.open(img_path)
    response = visual_model.generate_content(["Give me the html code of this email, with all of its sytlings. Use inline css for styling.", img])
    response.resolve()
    print(response.text)
    


