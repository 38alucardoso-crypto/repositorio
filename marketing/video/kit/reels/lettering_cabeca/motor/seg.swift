import Vision
import CoreImage
import Foundation
import ImageIO
import UniformTypeIdentifiers
let args = CommandLine.arguments
let inDir = args[1], outDir = args[2]
let files = try! FileManager.default.contentsOfDirectory(atPath: inDir).filter{$0.hasSuffix(".jpg")}.sorted()
let ctx = CIContext()
for f in files {
  let url = URL(fileURLWithPath: inDir + "/" + f)
  let req = VNGeneratePersonSegmentationRequest()
  req.qualityLevel = .accurate
  req.outputPixelFormat = kCVPixelFormatType_OneComponent8
  let h = VNImageRequestHandler(url: url, options: [:])
  try! h.perform([req])
  guard let obs = req.results?.first else { continue }
  let ci = CIImage(cvPixelBuffer: obs.pixelBuffer)
  let sx = 1080.0 / ci.extent.width, sy = 1920.0 / ci.extent.height
  let sc = ci.transformed(by: CGAffineTransform(scaleX: sx, y: sy))
  let cs = CGColorSpaceCreateDeviceGray()
  let out = URL(fileURLWithPath: outDir + "/" + f.replacingOccurrences(of: ".jpg", with: ".png"))
  try! ctx.writePNGRepresentation(of: sc, to: out, format: .L8, colorSpace: cs)
}
