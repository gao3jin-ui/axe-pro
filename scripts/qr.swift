// Compare QR contents locally. Only counts and a boolean leave this process.
import Foundation
import CoreImage

func fail() -> Never { exit(2) }

guard CommandLine.arguments.count == 3,
      let detector = CIDetector(ofType: CIDetectorTypeQRCode,
                                context: CIContext(options: [.useSoftwareRenderer: true]),
                                options: [CIDetectorAccuracy: CIDetectorAccuracyHigh]) else { fail() }

func readQR(_ path: String) -> Set<Data> {
    guard let image = CIImage(contentsOf: URL(fileURLWithPath: path)) else { fail() }
    let features = detector.features(in: image)
    var codes = Set<Data>()
    for feature in features {
        guard let code = feature as? CIQRCodeFeature, let text = code.messageString else { fail() }
        codes.insert(Data(text.utf8))
    }
    return codes
}

let source = readQR(CommandLine.arguments[1])
let final = readQR(CommandLine.arguments[2])
let result: [String: Any] = [
    "source_count": source.count, "final_count": final.count,
    "match": !source.isEmpty && source.isSubset(of: final)
]
FileHandle.standardOutput.write(try JSONSerialization.data(withJSONObject: result))
