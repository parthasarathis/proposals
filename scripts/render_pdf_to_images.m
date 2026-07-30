#import <Foundation/Foundation.h>
#import <PDFKit/PDFKit.h>
#import <CoreGraphics/CoreGraphics.h>

int main(int argc, const char * argv[]) {
    @autoreleasepool {
        NSString *pdfPath = @"/Users/admin/Desktop/COMPANY/UDYOG/ppt_converted.pdf";
        NSURL *pdfUrl = [NSURL fileURLWithPath:pdfPath];
        PDFDocument *doc = [[PDFDocument alloc] initWithURL:pdfUrl];
        if (!doc) {
            NSLog(@"Failed to load PDF");
            return 1;
        }
        
        NSFileManager *fm = [NSFileManager defaultManager];
        NSString *pngDir = @"/Users/admin/Desktop/COMPANY/UDYOG/ppt_slides_png";
        NSString *jpgDir = @"/Users/admin/Desktop/COMPANY/UDYOG/ppt_slides_jpg";
        [fm createDirectoryAtPath:pngDir withIntermediateDirectories:YES attributes:nil error:nil];
        [fm createDirectoryAtPath:jpgDir withIntermediateDirectories:YES attributes:nil error:nil];
        
        NSUInteger count = [doc pageCount];
        NSLog(@"Rendering %GT pages...", (double)count);
        
        for (NSUInteger i = 0; i < count; i++) {
            PDFPage *page = [doc pageAtIndex:i];
            CGRect bounds = [page boundsForBox:kPDFDisplayBoxMediaBox];
            CGFloat scale = 2.0;
            size_t width = (size_t)(bounds.size.width * scale);
            size_t height = (size_t)(bounds.size.height * scale);
            
            CGColorSpaceRef colorSpace = CGColorSpaceCreateDeviceRGB();
            CGContextRef ctx = CGBitmapContextCreate(NULL, width, height, 8, width * 4, colorSpace, kCGImageAlphaPremultipliedLast);
            
            CGContextSetRGBFillColor(ctx, 1.0, 1.0, 1.0, 1.0);
            CGContextFillRect(ctx, CGRectMake(0, 0, width, height));
            
            CGContextScaleCTM(ctx, scale, scale);
            [page drawWithBox:kPDFDisplayBoxMediaBox toContext:ctx];
            
            CGImageRef img = CGBitmapContextCreateImage(ctx);
            
            NSString *slideStr = [NSString stringWithFormat:@"slide_%02d", (int)(i + 1)];
            NSString *pngPath = [pngDir stringByAppendingPathComponent:[slideStr stringByAppendingPathExtension:@"png"]];
            NSString *jpgPath = [jpgDir stringByAppendingPathComponent:[slideStr stringByAppendingPathExtension:@"jpg"]];
            
            CGImageDestinationRef pngDest = CGImageDestinationCreateWithURL((CFURLRef)[NSURL fileURLWithPath:pngPath], (CFStringRef)@"public.png", 1, NULL);
            CGImageDestinationAddImage(pngDest, img, NULL);
            CGImageDestinationFinalize(pngDest);
            CFRelease(pngDest);
            
            CGImageDestinationRef jpgDest = CGImageDestinationCreateWithURL((CFURLRef)[NSURL fileURLWithPath:jpgPath], (CFStringRef)@"public.jpeg", 1, NULL);
            CGImageDestinationAddImage(jpgDest, img, NULL);
            CGImageDestinationFinalize(jpgDest);
            CFRelease(jpgDest);
            
            CGImageRelease(img);
            CGContextRelease(ctx);
            CGColorSpaceRelease(colorSpace);
            
            printf("Saved slide_%02d.png and slide_%02d.jpg\n", (int)(i+1));
        }
    }
    return 0;
}
