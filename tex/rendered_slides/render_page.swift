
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
