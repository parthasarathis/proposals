#!/usr/bin/env python3
import os
import subprocess
import glob

TEX_DIR = "/Users/admin/Desktop/COMPANY/UDYOG/tex"
SLIDES_DIR = os.path.join(TEX_DIR, "slides")
RENDER_DIR = os.path.join(TEX_DIR, "rendered_slides")

os.makedirs(RENDER_DIR, exist_ok=True)

swift_render_code = """
import Foundation
import PDFKit
import CoreGraphics
import UniformTypeIdentifiers

let args = CommandLine.arguments
guard args.count >= 3 else {
    print("Usage: swift render.swift <input.pdf> <output.png>")
    exit(1)
}

let pdfUrl = URL(fileURLWithPath: args[1])
let outUrl = URL(fileURLWithPath: args[2])

guard let document = PDFDocument(url: pdfUrl), let page = document.page(at: 0) else {
    print("Failed to load PDF or page")
    exit(1)
}

let bounds = page.bounds(for: .mediaBox)
let scale: CGFloat = 2.0
let width = Int(bounds.width * scale)
let height = Int(bounds.height * scale)

let colorSpace = CGColorSpaceCreateDeviceRGB()
guard let context = CGContext(data: nil, width: width, height: height, bitsPerComponent: 8, bytesPerRow: width * 4, space: colorSpace, bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue) else { exit(1) }

context.setFillColor(CGColor(red: 1, green: 1, blue: 1, alpha: 1))
context.fill(CGRect(x: 0, y: 0, width: width, height: height))
context.scaleBy(x: scale, y: scale)
page.draw(with: .mediaBox, to: context)

if let cgImage = context.makeImage(), let dest = CGImageDestinationCreateWithURL(outUrl as CFURL, "public.png" as CFString, 1, nil) {
    CGImageDestinationAddImage(dest, cgImage, nil)
    CGImageDestinationFinalize(dest)
    print("Successfully rendered \(outUrl.path)")
}
"""

swift_script_path = os.path.join(RENDER_DIR, "render_page.swift")
with open(swift_script_path, "w") as f:
    f.write(swift_render_code)

# 1. Compile each slide individually
for i in range(1, 16):
    slide_filename = f"slide_{i:02d}.tex"
    slide_path = os.path.join(SLIDES_DIR, slide_filename)
    print(f"--- Compiling {slide_filename} ---")
    
    cmd = ["pdflatex", "-interaction=nonstopmode", slide_filename]
    res = subprocess.run(cmd, cwd=SLIDES_DIR, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    
    pdf_name = f"slide_{i:02d}.pdf"
    compiled_pdf = os.path.join(SLIDES_DIR, pdf_name)
    if os.path.exists(compiled_pdf):
        print(f"Successfully compiled {pdf_name}")
        png_out = os.path.join(RENDER_DIR, f"slide_{i:02d}.png")
        r_res = subprocess.run(["swift", swift_script_path, compiled_pdf, png_out], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        print(r_res.stdout.strip())
    else:
        print(f"FAILED to compile {slide_filename}")

# 2. Compile Master Presentation
print("\n=== Compiling Master Presentation ===")
cmd_master = ["pdflatex", "-interaction=nonstopmode", "master_presentation.tex"]
res_m = subprocess.run(cmd_master, cwd=TEX_DIR, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

master_pdf = os.path.join(TEX_DIR, "master_presentation.pdf")
if os.path.exists(master_pdf):
    print(f"SUCCESS: Master PDF compiled at {master_pdf}")
    # Render all master slides
    swift_master_code = """
import Foundation
import PDFKit
import CoreGraphics

let args = CommandLine.arguments
let pdfUrl = URL(fileURLWithPath: args[1])
let outDir = args[2]

guard let document = PDFDocument(url: pdfUrl) else { exit(1) }
for i in 0..<document.pageCount {
    guard let page = document.page(at: i) else { continue }
    let bounds = page.bounds(for: .mediaBox)
    let scale: CGFloat = 2.0
    let width = Int(bounds.width * scale)
    let height = Int(bounds.height * scale)
    let colorSpace = CGColorSpaceCreateDeviceRGB()
    guard let context = CGContext(data: nil, width: width, height: height, bitsPerComponent: 8, bytesPerRow: width * 4, space: colorSpace, bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue) else { continue }
    context.setFillColor(CGColor(red: 1, green: 1, blue: 1, alpha: 1))
    context.fill(CGRect(x: 0, y: 0, width: width, height: height))
    context.scaleBy(x: scale, y: scale)
    page.draw(with: .mediaBox, to: context)
    if let cgImage = context.makeImage() {
        let outUrl = URL(fileURLWithPath: "\(outDir)/master_slide_\(String(format: "%02d", i + 1)).png")
        if let dest = CGImageDestinationCreateWithURL(outUrl as CFURL, "public.png" as CFString, 1, nil) {
            CGImageDestinationAddImage(dest, cgImage, nil)
            CGImageDestinationFinalize(dest)
        }
    }
}
print("All master slides rendered to PNG")
"""
    swift_master_path = os.path.join(RENDER_DIR, "render_master.swift")
    with open(swift_master_path, "w") as f:
        f.write(swift_master_code)
    subprocess.run(["swift", swift_master_path, master_pdf, RENDER_DIR])
else:
    print("FAILED to compile master presentation:")
    print(res_m.stdout[-1500:] if res_m.stdout else res_m.stderr[-1500:])
