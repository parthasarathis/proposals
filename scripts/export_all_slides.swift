import Foundation
import PDFKit
import CoreGraphics
import UniformTypeIdentifiers

let pdfUrl = URL(fileURLWithPath: "/Users/admin/Desktop/COMPANY/UDYOG/ppt_converted.pdf")
guard let document = PDFDocument(url: pdfUrl) else {
    print("Failed to load PDF")
    exit(1)
}

let fm = FileManager.default
let pngDir = "/Users/admin/Desktop/COMPANY/UDYOG/ppt_slides_png"
let jpgDir = "/Users/admin/Desktop/COMPANY/UDYOG/ppt_slides_jpg"

try? fm.createDirectory(atPath: pngDir, withIntermediateDirectories: true)
try? fm.createDirectory(atPath: jpgDir, withIntermediateDirectories: true)

print("Total slides to render:", document.pageCount)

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
        let pageNum = String(format: "%02d", i + 1)
        let pngUrl = URL(fileURLWithPath: "\(pngDir)/slide_\(pageNum).png")
        let jpgUrl = URL(fileURLWithPath: "\(jpgDir)/slide_\(pageNum).jpg")
        
        if let pngDest = CGImageDestinationCreateWithURL(pngUrl as CFURL, "public.png" as CFString, 1, nil) {
            CGImageDestinationAddImage(pngDest, cgImage, nil)
            CGImageDestinationFinalize(pngDest)
        }
        if let jpgDest = CGImageDestinationCreateWithURL(jpgUrl as CFURL, "public.jpeg" as CFString, 1, nil) {
            CGImageDestinationAddImage(jpgDest, cgImage, nil)
            CGImageDestinationFinalize(jpgDest)
        }
        print("Rendered slide \(pageNum)")
    }
}
