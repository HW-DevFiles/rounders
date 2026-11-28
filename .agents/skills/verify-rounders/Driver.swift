import XCTest

final class VerificationDriver: XCTestCase {
    @MainActor func testDrive() throws {
        continueAfterFailure = false
        let app = XCUIApplication(bundleIdentifier: "dev.rounders.game")
        let url = Bundle(for: Self.self).url(forResource: "plan", withExtension: "json")!
        let steps = try JSONSerialization.jsonObject(with: Data(contentsOf: url)) as! [[String: Any]]
        func capture(_ name: String) {
            let tree = XCTAttachment(string: app.debugDescription)
            tree.name = name + "-accessibility"; tree.lifetime = .keepAlways; add(tree)
            let image = XCTAttachment(screenshot: XCUIScreen.main.screenshot())
            image.name = name; image.lifetime = .keepAlways; add(image)
        }
        app.activate()
        for (index, s) in steps.enumerated() {
            let op = s["op"] as! String
            XCTContext.runActivity(named: "\(index): \(op) \(s)") { _ in
                switch op {
                case "launch":
                    app.terminate(); app.launchArguments = s["args"] as? [String] ?? []; app.launch()
                case "tap", "assert":
                    let element = app.descendants(matching: .any).matching(identifier: s["id"] as! String).firstMatch
                    XCTAssertTrue(element.waitForExistence(timeout: s["timeout"] as? Double ?? 10))
                    if op == "tap" { capture("before-\(index)"); element.tap() }
                    else if let text = s["contains"] as? String { XCTAssertTrue(element.label.contains(text), element.label) }
                case "capture": capture(s["name"] as? String ?? "state-\(index)")
                case "hold":
                    app.coordinate(withNormalizedOffset: CGVector(dx: s["x"] as! Double, dy: s["y"] as! Double))
                        .press(forDuration: s["seconds"] as? Double ?? 0.15)
                case "wait": Thread.sleep(forTimeInterval: s["seconds"] as! Double)
                case "orientation": XCUIDevice.shared.orientation = s["value"] as? String == "right" ? .landscapeRight : .landscapeLeft
                default: XCTFail("Unknown operation \(op)")
                }
            }
        }
        capture("final")
    }
}
