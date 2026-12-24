// Renders preview.png (1200x630) and apple-touch-icon.png (180x180): a star emoji on a purple gradient.
// Run from the repo root:  swift scripts/make-images.swift
import AppKit

func render(_ w: Int, _ h: Int, _ path: String, _ draw: (CGRect) -> Void) {
    let rep = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: w, pixelsHigh: h, bitsPerSample: 8, samplesPerPixel: 4,
                               hasAlpha: true, isPlanar: false, colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0)!
    NSGraphicsContext.saveGraphicsState()
    NSGraphicsContext.current = NSGraphicsContext(bitmapImageRep: rep)
    draw(CGRect(x: 0, y: 0, width: w, height: h))
    NSGraphicsContext.restoreGraphicsState()
    try! rep.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: path))
}
func background(_ r: CGRect) {
    NSGradient(colors: [NSColor(red: 0.43, green: 0.24, blue: 0.94, alpha: 1), NSColor(red: 0.13, green: 0.07, blue: 0.27, alpha: 1)])!
        .draw(in: r, angle: 300)
}
func text(_ s: String, font: NSFont, color: NSColor, at p: CGPoint) {
    (s as NSString).draw(at: p, withAttributes: [.font: font, .foregroundColor: color])
}

render(1200, 630, "preview.png") { r in
    background(r)
    text("⭐", font: NSFont(name: "Apple Color Emoji", size: 280)!, color: .white, at: CGPoint(x: 110, y: 170))
    text("Magicdle", font: NSFont.systemFont(ofSize: 150, weight: .black), color: .white, at: CGPoint(x: 460, y: 285))
    text("Guess the daily Magic card", font: NSFont.systemFont(ofSize: 46, weight: .semibold),
         color: NSColor(red: 0.85, green: 0.80, blue: 1, alpha: 1), at: CGPoint(x: 466, y: 215))
}
render(180, 180, "apple-touch-icon.png") { r in
    background(r)
    text("⭐", font: NSFont(name: "Apple Color Emoji", size: 110)!, color: .white, at: CGPoint(x: 28, y: 28))
}
print("wrote preview.png and apple-touch-icon.png")
