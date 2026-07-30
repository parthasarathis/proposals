import Quartz
from Foundation import NSURL
import os, sys

pdf_path = os.path.abspath("ppt_converted.pdf")
pdf_url = NSURL.fileURLWithPath_(pdf_path)
pdf_doc = Quartz.CGPDFDocumentCreateWithURL(pdf_url)
page_count = Quartz.CGPDFDocumentGetNumberOfPages(pdf_doc)
print(f"Converting {page_count} slides to PNG and JPEG...")

os.makedirs("ppt_slides_png", exist_ok=True)
os.makedirs("ppt_slides_jpg", exist_ok=True)

for i in range(1, page_count + 1):
    page = Quartz.CGPDFDocumentGetPage(pdf_doc, i)
    rect = Quartz.CGPDFPageGetBoxRect(page, Quartz.kCGPDFMediaBox)
    scale = 2.0
    width = int(rect.size.width * scale)
    height = int(rect.size.height * scale)
    
    color_space = Quartz.CGColorSpaceCreateDeviceRGB()
    ctx = Quartz.CGBitmapContextCreate(None, width, height, 8, width * 4, color_space, Quartz.kCGImageAlphaPremultipliedLast)
    Quartz.CGContextSetRGBFillColor(ctx, 1.0, 1.0, 1.0, 1.0)
    Quartz.CGContextFillRect(ctx, Quartz.CGRectMake(0, 0, width, height))
    Quartz.CGContextScaleCTM(ctx, scale, scale)
    Quartz.CGContextDrawPDFPage(ctx, page)
    image_ref = Quartz.CGBitmapContextCreateImage(ctx)
    
    png_path = os.path.abspath(f"ppt_slides_png/slide_{i:02d}.png")
    jpg_path = os.path.abspath(f"ppt_slides_jpg/slide_{i:02d}.jpg")
    
    png_url = NSURL.fileURLWithPath_(png_path)
    jpg_url = NSURL.fileURLWithPath_(jpg_path)
    
    dest_png = Quartz.CGImageDestinationCreateWithURL(png_url, "public.png", 1, None)
    Quartz.CGImageDestinationAddImage(dest_png, image_ref, None)
    Quartz.CGImageDestinationFinalize(dest_png)
    
    dest_jpg = Quartz.CGImageDestinationCreateWithURL(jpg_url, "public.jpeg", 1, None)
    Quartz.CGImageDestinationAddImage(dest_jpg, image_ref, None)
    Quartz.CGImageDestinationFinalize(dest_jpg)
    print(f"Rendered slide_{i:02d}.png and slide_{i:02d}.jpg")

