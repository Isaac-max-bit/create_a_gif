from PIL import Image

# List of images (must be in the same folder as this .py file)
filenames = ['moon.jpg', 'cartoon-sun-vector.jpg']
images = []

# Open all images and resize them to the size of the first one
base_img = Image.open(filenames[0])
base_size = base_img.size
images.append(base_img)

for filename in filenames[1:]:
    img = Image.open(filename).resize(base_size)
    images.append(img)

# Save the GIF
images[0].save(
    'mygif.gif',             # output file name
    save_all=True,
    append_images=images[1:],
    duration=500,            # 500ms = 0.5 seconds between frames
    loop=0                   # infinite loop
)

print("✅ GIF created: mygif.gif")
