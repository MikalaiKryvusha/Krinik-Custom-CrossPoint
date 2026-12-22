# Makes the stand simulator follow the SDK: gray after an inverted page only where the panel driver allows it.
import sys, pathlib
p = pathlib.Path(sys.argv[1]) / 'src' / 'HalDisplay.cpp'
s = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
def sub(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a)
    s = s.replace(a, b)
sub('''HalDisplay::GrayscaleCapabilities HalDisplay::grayscaleCapabilities(
    GrayscaleMode mode) const {
''', '''// Same rule as FreeInkDisplay::grayAllowed().
static bool grayAllowed() {
  return !display.isInverted() || BoardConfig::isPicco();
}

HalDisplay::GrayscaleCapabilities HalDisplay::grayscaleCapabilities(
    GrayscaleMode mode) const {
  if (inverted && (mode != GrayscaleMode::Overlay || !grayAllowed())) return {};
''')
sub('''void HalDisplay::displayGrayBuffer(bool) {
''', '''void HalDisplay::displayGrayBuffer(bool) {
  if (!grayAllowed()) return;
''')
p.write_bytes(s.encode('utf-8'))
