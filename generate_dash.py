import requests
from PIL import Image, ImageDraw, ImageFont
from datetime import datetime

# --- CONFIGURATION ---
TODOIST_TOKEN = 'your_todoist_api_key_here'
WEATHER_KEY = 'your_openweather_api_key_here'
CITY = 'Winston-Salem'
FONT_PATH = 'JosefinSans-Regular.ttf'

def fetch_weather():
    url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={WEATHER_KEY}&units=imperial"
    response = requests.get(url).json()
    try:
        temp = round(response['main']['temp'])
        desc = response['weather'][0]['description'].title()
        return f"{temp}°F - {desc}"
    except:
        return "Weather Unavailable"

def fetch_tasks():
    headers = {"Authorization": f"Bearer {TODOIST_TOKEN}"}
    response = requests.get("https://api.todoist.com/rest/v2/tasks", headers=headers).json()
    try:
        # Grab the first 8 tasks
        return [task['content'] for task in response[:8]]
    except:
        return ["No tasks today", "Or API key is missing"]

def generate_image():
    # 1. Create a blank 1404x1872 white canvas (reMarkable 2 resolution)
    img = Image.new('L', (1404, 1872), color=255)
    draw = ImageDraw.Draw(img)
    
    # 2. Load the Josefin Sans font
    font_large = ImageFont.truetype(FONT_PATH, 120)
    font_medium = ImageFont.truetype(FONT_PATH, 70)
    font_small = ImageFont.truetype(FONT_PATH, 50)

    # 3. Draw Date & Time
    now = datetime.now()
    current_time = now.strftime("%I:%M %p")
    current_date = now.strftime("%A, %B %d")
    
    draw.text((100, 150), current_time, font=font_large, fill=0)
    draw.text((100, 300), current_date, font=font_medium, fill=100)

    # 4. Draw Weather
    weather_text = fetch_weather()
    draw.text((100, 450), weather_text, font=font_medium, fill=0)

    # 5. Draw To-Do List
    draw.text((100, 700), "Today's Focus:", font=font_medium, fill=0)
    tasks = fetch_tasks()
    y_offset = 820
    for task in tasks:
        draw.text((120, y_offset), f"- {task}", font=font_small, fill=0)
        y_offset += 80

    # 6. Save the image to the repository
    img.save('dashboard.png')

if __name__ == "__main__":
    generate_image()
