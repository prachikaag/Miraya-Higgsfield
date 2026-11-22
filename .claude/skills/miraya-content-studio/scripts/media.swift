// Miraya media helper - native macOS (CoreGraphics / ImageIO / AVFoundation). No ffmpeg needed.
// Compiled automatically by miraya.py into scripts/.bin/miraya-media.
//
//   probe <file>                                        -> JSON {width,height,duration}
//   prep-logo <in.png> <out.png>                        -> keep gold peacock + wordmark, drop tagline, trim
//   image <in> <out> <tw> <th> [<logo> <lw> <cx> <bottomY>]   -> cover-crop to tw x th, optional logo
//   video <in> <out> <tw> <th> [<logo> <lw> <cx> <bottomY>]   -> cover-crop to tw x th (H.264 mp4), optional logo
//   frames <video> <outdir> [fps]                       -> JPEG frames for review
// Logo geometry: lw = logo width px, cx = logo centre x px, bottomY = logo bottom edge measured from the TOP (px).
import Foundation
import AVFoundation
import CoreGraphics
import ImageIO
import QuartzCore

let LOGO_OPACITY: CGFloat = 0.88
let SHADOW_OPACITY: CGFloat = 0.30   // x 0.88 logo opacity = ~0.26 effective (spec 25-30%)
let SHADOW_BLUR: CGFloat = 5          // px at 1080 wide
let SHADOW_DY: CGFloat = 2            // px down

func fail(_ m: String) -> Never { FileHandle.standardError.write((m + "\n").data(using: .utf8)!); exit(1) }

func loadImage(_ path: String) -> CGImage {
    guard let src = CGImageSourceCreateWithURL(URL(fileURLWithPath: path) as CFURL, nil),
          let img = CGImageSourceCreateImageAtIndex(src, 0, [kCGImageSourceShouldAllowFloat: false] as CFDictionary)
    else { fail("cannot read image \(path)") }
    return img
}

func saveImage(_ img: CGImage, _ path: String) {
    let ext = (path as NSString).pathExtension.lowercased()
    let type = (ext == "jpg" || ext == "jpeg") ? "public.jpeg" : "public.png"
    guard let dst = CGImageDestinationCreateWithURL(URL(fileURLWithPath: path) as CFURL, type as CFString, 1, nil)
    else { fail("cannot write \(path)") }
    CGImageDestinationAddImage(dst, img, [kCGImageDestinationLossyCompressionQuality: 0.95] as CFDictionary)
    if !CGImageDestinationFinalize(dst) { fail("cannot finalize \(path)") }
}

func rgbaContext(_ w: Int, _ h: Int) -> CGContext {
    guard let ctx = CGContext(data: nil, width: w, height: h, bitsPerComponent: 8, bytesPerRow: w * 4,
                              space: CGColorSpace(name: CGColorSpace.sRGB)!,
                              bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)
    else { fail("cannot create context") }
    ctx.interpolationQuality = .high
    return ctx
}

/// Rect (CG coords, origin bottom-left) for the logo, from top-based spec values.
func logoRect(_ logo: CGImage, lw: CGFloat, cx: CGFloat, bottomFromTop: CGFloat, canvasH: CGFloat) -> CGRect {
    let lh = lw * CGFloat(logo.height) / CGFloat(logo.width)
    return CGRect(x: cx - lw / 2, y: canvasH - bottomFromTop, width: lw, height: lh)
}

func report(_ r: CGRect, canvasH: CGFloat) {
    // x, y = top-left corner measured from the top-left of the frame
    let top = canvasH - r.maxY
    print(String(format: "LOGO x=%.0f y=%.0f width=%.0f height=%.0f centre_x=%.0f bottom_edge_y=%.0f",
                 r.minX, top, r.width, r.height, r.midX, top + r.height))
}

// ---------------------------------------------------------------- prep-logo
func prepLogo(_ inPath: String, _ outPath: String) {
    let img = loadImage(inPath)
    let w = img.width, h = img.height
    let ctx = rgbaContext(w, h)
    ctx.draw(img, in: CGRect(x: 0, y: 0, width: w, height: h))
    let p = ctx.data!.bindMemory(to: UInt8.self, capacity: w * h * 4)
    var minX = w, minY = h, maxX = -1, maxY = -1
    var sr = 0.0, sg = 0.0, sb = 0.0, n = 0.0
    for y in 0..<h {
        for x in 0..<w {
            let i = (y * w + x) * 4
            let a = Double(p[i + 3])
            if a < 1 { continue }
            let r = Double(p[i]) * 255 / a, g = Double(p[i + 1]) * 255 / a, b = Double(p[i + 2]) * 255 / a
            // gold = warm and saturated; the tagline is near-white / grey -> removed
            let gold = a > 40 && (r - b) > 45 && r > 90
            if gold {
                if x < minX { minX = x }; if x > maxX { maxX = x }
                if y < minY { minY = y }; if y > maxY { maxY = y }
                if a > 200 { sr += r; sg += g; sb += b; n += 1 }
            } else {
                p[i] = 0; p[i + 1] = 0; p[i + 2] = 0; p[i + 3] = 0
            }
        }
    }
    if maxX < 0 { fail("no gold pixels found in logo") }
    // Split into horizontal bands separated by >= 8 empty rows; drop thin bands (tagline remnants).
    var rowCount = [Int](repeating: 0, count: h)
    var total = 0
    for y in 0..<h { for x in 0..<w where p[(y * w + x) * 4 + 3] > 0 { rowCount[y] += 1 } ; total += rowCount[y] }
    var bands: [(Int, Int, Int)] = []   // start, end, count
    var y0 = -1, gap = 0, cnt = 0, last = -1
    for y in 0..<h {
        if rowCount[y] > 0 {
            if y0 < 0 { y0 = y }
            if gap >= 8 && last >= 0 { bands.append((y0, last, cnt)); y0 = y; cnt = 0 }
            cnt += rowCount[y]; last = y; gap = 0
        } else { gap += 1 }
    }
    if y0 >= 0 { bands.append((y0, last, cnt)) }
    minY = h; maxY = -1
    for b in bands {
        if Double(b.2) < 0.03 * Double(total) {
            for y in b.0...b.1 { for x in 0..<w { let i = (y * w + x) * 4; p[i] = 0; p[i + 1] = 0; p[i + 2] = 0; p[i + 3] = 0 } }
        } else { minY = min(minY, b.0); maxY = max(maxY, b.1) }
    }
    minX = w; maxX = -1
    for y in max(0, minY)...max(0, maxY) { for x in 0..<w where p[(y * w + x) * 4 + 3] > 0 { minX = min(minX, x); maxX = max(maxX, x) } }
    let pad = 2
    minX = max(0, minX - pad); minY = max(0, minY - pad); maxX = min(w - 1, maxX + pad); maxY = min(h - 1, maxY + pad)
    // bitmap rows are top-down in memory; CGImage.cropping uses top-left origin
    let full = ctx.makeImage()!
    let crop = full.cropping(to: CGRect(x: minX, y: minY, width: maxX - minX + 1, height: maxY - minY + 1))!
    saveImage(crop, outPath)
    print(String(format: "prepped logo %dx%d (aspect %.3f) gold avg #%02X%02X%02X", crop.width, crop.height,
                 Double(crop.width) / Double(crop.height), Int(sr / n), Int(sg / n), Int(sb / n)))
}

// ---------------------------------------------------------------- image
func coverRect(srcW: CGFloat, srcH: CGFloat, tw: CGFloat, th: CGFloat) -> CGRect {
    let s = max(tw / srcW, th / srcH)
    let w = srcW * s, h = srcH * s
    return CGRect(x: (tw - w) / 2, y: (th - h) / 2, width: w, height: h)
}

func processImage(_ args: [String]) {
    let inPath = args[0], outPath = args[1]
    let tw = Int(args[2])!, th = Int(args[3])!
    let src = loadImage(inPath)
    let ctx = rgbaContext(tw, th)
    ctx.draw(src, in: coverRect(srcW: CGFloat(src.width), srcH: CGFloat(src.height), tw: CGFloat(tw), th: CGFloat(th)))
    if args.count >= 8 {
        let logo = loadImage(args[4])
        let s = CGFloat(tw) / 1080
        let r = logoRect(logo, lw: CGFloat(Double(args[5])!), cx: CGFloat(Double(args[6])!),
                         bottomFromTop: CGFloat(Double(args[7])!), canvasH: CGFloat(th))
        ctx.saveGState()
        ctx.setAlpha(LOGO_OPACITY)
        ctx.setShadow(offset: CGSize(width: 0, height: -SHADOW_DY * s), blur: SHADOW_BLUR * s,
                      color: CGColor(srgbRed: 0, green: 0, blue: 0, alpha: SHADOW_OPACITY))
        ctx.draw(logo, in: r)
        ctx.restoreGState()
        report(r, canvasH: CGFloat(th))
    }
    saveImage(ctx.makeImage()!, outPath)
    print("wrote \(outPath) \(tw)x\(th)")
}

// ---------------------------------------------------------------- video
func orientedSize(_ track: AVAssetTrack) -> CGSize {
    let r = CGRect(origin: .zero, size: track.naturalSize).applying(track.preferredTransform)
    return CGSize(width: abs(r.width), height: abs(r.height))
}

func processVideo(_ args: [String]) {
    let inPath = args[0], outPath = args[1]
    let tw = CGFloat(Int(args[2])!), th = CGFloat(Int(args[3])!)
    let asset = AVURLAsset(url: URL(fileURLWithPath: inPath))
    guard let vTrack = asset.tracks(withMediaType: .video).first else { fail("no video track in \(inPath)") }
    let comp = AVMutableComposition()
    let range = CMTimeRange(start: .zero, duration: asset.duration)
    let cv = comp.addMutableTrack(withMediaType: .video, preferredTrackID: kCMPersistentTrackID_Invalid)!
    try! cv.insertTimeRange(range, of: vTrack, at: .zero)
    for a in asset.tracks(withMediaType: .audio) {
        let ca = comp.addMutableTrack(withMediaType: .audio, preferredTrackID: kCMPersistentTrackID_Invalid)!
        try? ca.insertTimeRange(range, of: a, at: .zero)
    }
    // cover-crop: oriented -> scale -> centre
    let o = orientedSize(vTrack)
    let s = max(tw / o.width, th / o.height)
    var t = vTrack.preferredTransform
    let rr = CGRect(origin: .zero, size: vTrack.naturalSize).applying(t)
    t = t.concatenating(CGAffineTransform(translationX: -rr.minX, y: -rr.minY))
    t = t.concatenating(CGAffineTransform(scaleX: s, y: s))
    t = t.concatenating(CGAffineTransform(translationX: (tw - o.width * s) / 2, y: (th - o.height * s) / 2))
    let li = AVMutableVideoCompositionLayerInstruction(assetTrack: cv)
    li.setTransform(t, at: .zero)
    let ins = AVMutableVideoCompositionInstruction()
    ins.timeRange = range
    ins.layerInstructions = [li]
    let vc = AVMutableVideoComposition()
    vc.renderSize = CGSize(width: tw, height: th)
    let fps = vTrack.nominalFrameRate > 0 ? vTrack.nominalFrameRate : 30
    vc.frameDuration = CMTime(value: 1, timescale: CMTimeScale(fps.rounded()))
    vc.instructions = [ins]

    if args.count >= 8 {
        let logo = loadImage(args[4])
        let k = tw / 1080
        let r = logoRect(logo, lw: CGFloat(Double(args[5])!), cx: CGFloat(Double(args[6])!),
                         bottomFromTop: CGFloat(Double(args[7])!), canvasH: th)
        let parent = CALayer(), videoL = CALayer(), logoL = CALayer()
        parent.frame = CGRect(x: 0, y: 0, width: tw, height: th)
        videoL.frame = parent.frame
        logoL.frame = r
        logoL.contents = logo
        logoL.contentsGravity = .resizeAspect
        logoL.opacity = Float(LOGO_OPACITY)
        logoL.shadowColor = CGColor(srgbRed: 0, green: 0, blue: 0, alpha: 1)
        logoL.shadowOpacity = Float(SHADOW_OPACITY)
        logoL.shadowRadius = SHADOW_BLUR * k / 2
        logoL.shadowOffset = CGSize(width: 0, height: -SHADOW_DY * k)
        parent.addSublayer(videoL)
        parent.addSublayer(logoL)
        vc.animationTool = AVVideoCompositionCoreAnimationTool(postProcessingAsVideoLayer: videoL, in: parent)
        report(r, canvasH: th)
    }

    try? FileManager.default.removeItem(atPath: outPath)
    guard let ex = AVAssetExportSession(asset: comp, presetName: AVAssetExportPresetHighestQuality)
    else { fail("cannot create export session") }
    ex.outputURL = URL(fileURLWithPath: outPath)
    ex.outputFileType = .mp4
    ex.videoComposition = vc
    ex.shouldOptimizeForNetworkUse = true
    let sem = DispatchSemaphore(value: 0)
    ex.exportAsynchronously { sem.signal() }
    sem.wait()
    if ex.status != .completed { fail("export failed: \(ex.error?.localizedDescription ?? "unknown")") }
    print("wrote \(outPath) \(Int(tw))x\(Int(th)) \(String(format: "%.1f", asset.duration.seconds))s")
}

// ---------------------------------------------------------------- probe / frames
func probe(_ path: String) {
    let ext = (path as NSString).pathExtension.lowercased()
    if ["mp4", "mov", "m4v"].contains(ext) {
        let a = AVURLAsset(url: URL(fileURLWithPath: path))
        guard let t = a.tracks(withMediaType: .video).first else { fail("no video track") }
        let s = orientedSize(t)
        print("{\"width\": \(Int(s.width)), \"height\": \(Int(s.height)), \"duration\": \(a.duration.seconds)}")
    } else {
        let i = loadImage(path)
        print("{\"width\": \(i.width), \"height\": \(i.height), \"duration\": 0}")
    }
}

func frames(_ path: String, _ outDir: String, _ fps: Double) {
    let a = AVURLAsset(url: URL(fileURLWithPath: path))
    let g = AVAssetImageGenerator(asset: a)
    g.appliesPreferredTrackTransform = true
    g.maximumSize = CGSize(width: 720, height: 720)
    g.requestedTimeToleranceBefore = .zero
    g.requestedTimeToleranceAfter = .zero
    try? FileManager.default.createDirectory(atPath: outDir, withIntermediateDirectories: true)
    let dur = a.duration.seconds
    var t = 0.0, n = 0
    while t < dur {
        if let img = try? g.copyCGImage(at: CMTime(seconds: t, preferredTimescale: 600), actualTime: nil) {
            n += 1
            saveImage(img, String(format: "%@/t%06.2fs.jpg", outDir, t))
        }
        t += 1.0 / fps
    }
    print("\(n) frames -> \(outDir) (\(String(format: "%.1f", dur))s video)")
}

let a = Array(CommandLine.arguments.dropFirst())
guard let cmd = a.first else { fail("usage: probe | prep-logo | image | video | frames") }
let rest = Array(a.dropFirst())
switch cmd {
case "probe": probe(rest[0])
case "prep-logo": prepLogo(rest[0], rest[1])
case "image": processImage(rest)
case "video": processVideo(rest)
case "frames": frames(rest[0], rest[1], rest.count > 2 ? Double(rest[2])! : 1.0)
default: fail("unknown command \(cmd)")
}
