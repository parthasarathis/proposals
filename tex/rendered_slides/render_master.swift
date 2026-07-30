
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
