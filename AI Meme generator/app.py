from flask import Flask, render_template, request, send_from_directory, jsonify # type: ignore
from PIL import Image, ImageDraw, ImageFont # type: ignore
import os
import openai # type: ignore
import uuid

app = Flask(__name__)

# Set your OpenAI API key here or use environment variable
openai.api_key = "YOUR_OPENAI_API_KEY"

MEME_FOLDER = 'static/memes'
TEMPLATES = ['drake.jpg', 'distracted_boyfriend.jpg']  # Place these in static/memes

@app.route('/')
def index():
    return render_template('index.html', templates=TEMPLATES)

@app.route('/generate_caption', methods=['POST'])
def generate_caption():
    meme_type = request.json.get('meme_type', 'drake')
    prompt = f"Write a funny meme caption for the '{meme_type}' meme."
    response = openai.Completion.create(
        engine="text-davinci-003",
        prompt=prompt,
        max_tokens=30
    )
    caption = response.choices[0].text.strip()
    return jsonify({"caption": caption})

@app.route('/create_meme', methods=['POST'])
def create_meme():
    data = request.form
    meme_type = data.get('meme_type')
    top_text = data.get('top_text', '')
    bottom_text = data.get('bottom_text', '')
    template_path = os.path.join(MEME_FOLDER, meme_type)
    meme_id = f"{uuid.uuid4()}.jpg"
    output_path = os.path.join(MEME_FOLDER, meme_id)

    img = Image.open(template_path)
    draw = ImageDraw.Draw(img)
    font = ImageFont.truetype("arial.ttf", 40)

    # Add text
    w, h = img.size
    draw.text((w/2, 10), top_text, font=font, fill='white', anchor="ma")
    draw.text((w/2, h-50), bottom_text, font=font, fill='white', anchor="ma")

    img.save(output_path)
    return jsonify({"url": f"/static/memes/{meme_id}"})

if __name__ == '__main__':
    app.run(debug=True)
