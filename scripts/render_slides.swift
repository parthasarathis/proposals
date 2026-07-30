
import Foundation
import PDFKit
import CoreGraphics
import UniformTypeIdentifiers

let pdfUrl = URL(fileURLWithPath: "/Users/admin/Desktop/COMPANY/UDYOG/ppt_converted.pdf")
guard let document = PDFDocument(url: pdfUrl) else {
    print("Failed to load PDF")
    exit(1)
}

let pngDir = "/Users/admin/Desktop/COMPANY/UDYOG/ppt_slides_png"
let jpgDir = "/Users/admin/Desktop/COMPANY/UDYOG/ppt_slides_jpg"

for i in 0..<document.pageCount {
    guard let page = document.page(at: i) else { continue }
    let bounds = page.bounds(for: .mediaBox)
    let scale: CGFloat = 2.0 // High DPI
    let size = CGSize(width: bounds.width * scale, height: bounds.height * scale)
    
    let colorSpace = CGColorSpaceCreateDeviceRGB()
    guard let context = CGContext(data: nil, width: Int(size.width), height: Int(size.height), bitsPerComponent: 8, bytesPerRow: Int(size.width) * 4, space: colorSpace, bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue) else { continue }
    
    context.scaleBy(x: scale, y: scale)
    page.draw(with: .mediaBox, to: context)
    
    if let cgImage = context.makeImage() {
        let pngUrl = URL(fileURLWithPath: "\(pngDir)/slide_\(String(format: "%02d", i+1)).png")
        let jpgUrl = URL(fileURLWithPath: "\(jpgDir)/slide_\(String(format: "%02d", i+1)).jpg")
        
        if let pngDest = CGImageDestinationCreateWithURL(pngUrl as CFURL, "public.png" as CFString, 1, nil) {
            CGImageDestinationAddImage(pngDest, cgImage, nil)
            CGImageDestinationFinalize(pngDest)
        }
        if let jpgDest = CGImageDestinationCreateWithURL(jpgUrl as CFURL, "public.jpeg" as CFString, 1, nil) {
            CGImageDestinationAddImage(jpgDest, cgImage, nil)
            CGImageDestinationFinalize(jpgDest)
        }
        print("Rendered slide \(i+1)")
    }
}
