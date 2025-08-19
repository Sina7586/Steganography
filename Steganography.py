from PIL import Image, ImageDraw, ImageFont

#yor image path
image = Image.open("C:\\Users\\Sina\\Desktop\\bike.PNG")

draw = ImageDraw.Draw(image)
text = "Life is like riding a bicycle. To keep your balance, you must keep moving :)"

try:
    font = ImageFont.truetype("arial.ttf", 10)  #Font and size
except:
    font = ImageFont.load_default()

#Size of image
width, height = image.size

#Location of text: Lower left
#Distance from the edge
x = 10   
y = height - 30  

#Color of text
gray = (40, 45, 70)

draw.text((x, y), text, font=font, fill=gray)

#Save and show
output_path = r"C:\Users\Sina\Desktop\output_with_text.PNG"
image.save(output_path)
image.show()

#Sina Afshar
#Github --> @Sina7586
