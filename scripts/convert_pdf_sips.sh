mkdir -p ppt_slides_png ppt_slides_jpg
# Using sips to extract pdf pages:
sips -s format png ppt_converted.pdf --out ppt_slides_png/slide.png
sips -s format jpeg ppt_converted.pdf --out ppt_slides_jpg/slide.jpg
ls -la ppt_slides_png ppt_slides_jpg
