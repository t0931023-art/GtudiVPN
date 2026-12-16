"""Reproduce the Gtudi VPN visual changes on a fresh AmneziaVPN checkout.

No network operations. Only modifies QML appearance, window title and logo.
"""
from pathlib import Path
import sys

root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path.cwd()

def change(path, old, new):
    target = root / path
    source = target.read_text(encoding='utf-8')
    if old not in source:
        raise RuntimeError(f'Could not find expected original text in {path}: {old[:100]!r}')
    target.write_text(source.replace(old, new), encoding='utf-8')

style = 'client/ui/qml/Modules/Style/AmneziaStyle.qml'
recolors = {
    '#FAFAFA':'#F8F4FF', '#E4E4E7':'#E9DEFF', '#A1A1AA':'#B5A6CE',
    '#86868F':'#9586AD', '#09090B':'#10091C', '#FDBA74':'#C9A3FF',
    '#101012':'#0C0914', '#18181B':'#151021', '#1F1F23':'#20162F',
    '#313136':'#38264D', '#3F3F46':'#493365', '#52525B':'#62477F',
    '#8009090B':'#8010091C', '#14FAFAFA':'#14F8F4FF',
    '#1AFAFAFA':'#1AF8F4FF', '#14FDBA74':'#14C9A3FF',
    '#D4D4D8':'#D5B9FF', '#4DD97706':'#4D8645D8',
    '#F59E0B':'#A76BFF', '#D97706':'#8645D8', '#78350F':'#47247D',
    '#FBB751':'#A855F7',
}
for old, new in recolors.items():
    change(style, old, new)

button = 'client/ui/qml/Components/ConnectButton.qml'
change(button, 'implicitWidth: 190', 'implicitWidth: 220')
change(button, 'implicitHeight: 190', 'implicitHeight: 220')
change(button, ': AmneziaStyle.color.borderEmphasis', ': AmneziaStyle.color.accentDefault')
needle = '''    background: Item {
        implicitWidth: 220
        implicitHeight: 220
'''
replacement = needle + '''
        Rectangle {
            anchors.fill: parent
            anchors.margins: 9
            radius: width / 2
            border.width: 1
            border.color: AmneziaStyle.color.borderSoft
            gradient: Gradient {
                GradientStop { position: 0; color: root.down ? AmneziaStyle.color.bgPanel : AmneziaStyle.color.bgSurfaceAlt }
                GradientStop { position: 1; color: AmneziaStyle.color.bgBase }
            }
        }
'''
change(button, needle, replacement)
change('client/ui/qml/main2.qml', 'title: "AmneziaVPN"', 'title: "Gtudi VPN"')
change('client/ui/qml/Pages2/PageHome.qml',
'''            spacing: 0

            HomeInfoButton {''',
'''            spacing: 0

            Text {
                Layout.alignment: Qt.AlignHCenter
                Layout.topMargin: 16
                text: "GTUDI VPN"
                color: AmneziaStyle.color.textPrimary
                font.pixelSize: 24
                font.bold: true
                font.letterSpacing: 3
            }

            HomeInfoButton {''')
logo = '''<svg xmlns="http://www.w3.org/2000/svg" width="153" height="131" viewBox="0 0 153 131"><defs><linearGradient id="g" x2="1" y2="1"><stop stop-color="#e9deff"/><stop offset="1" stop-color="#8645d8"/></linearGradient></defs><path d="M76.5 5 120 22v31c0 25-17 43-43.5 55C50 96 33 78 33 53V22Z" fill="#20162f" stroke="url(#g)" stroke-width="4"/><path d="M91 40a23 23 0 1 0 3 32V56H77" fill="none" stroke="#c9a3ff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><text x="76.5" y="127" fill="#e9deff" font-family="sans-serif" font-size="15" font-weight="bold" text-anchor="middle">GTUDI VPN</text></svg>'''
(root / 'client/images/gtudiLogo.svg').write_text(logo, encoding='utf-8')
change('client/images/images.qrc', '<file>amneziaLogo.svg</file>', '<file>amneziaLogo.svg</file>\n        <file>gtudiLogo.svg</file>')
change('client/ui/qml/Pages2/PageSetupWizardStart.qml', 'source: "qrc:/images/amneziaLogo.svg"', 'source: "qrc:/images/gtudiLogo.svg"')
print('Applied Gtudi VPN visual theme to AmneziaVPN checkout.')
