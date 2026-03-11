import ST7789
from PIL import Image, ImageDraw, ImageFont
import os

# Initialize display
disp = ST7789.ST7789(
    height=240,
    width=240,
    port=0,
    cs=0,
    dc=25,
    rotation=0,
    spi_speed_hz=40000000
)
disp.begin()

# Prepare drawing
image = Image.new("RGB", (disp.width, disp.height), (0, 0, 0))
draw = ImageDraw.Draw(image)
font = ImageFont.load_default()

# Main loop: display output of 'top' or any command
while True:
    os.system("clear")
    output = os.popen("uptime").read()  # example command, replace with any terminal output
    draw.rectangle((0,0,disp.width,disp.height), fill=(0,0,0))  # clear
    draw.text((0,0), output, font=font, fill=(255,255,255))
    disp.display(image)
