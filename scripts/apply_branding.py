from pathlib import Path
import sys
root=Path(sys.argv[1])
p=root/'client/ui/qml/Modules/Style/AmneziaStyle.qml'
s=p.read_text(encoding='utf-8')
for a,b in {'#FDBA74':'#C9A3FF','#F59E0B':'#A76BFF','#D97706':'#8645D8','#101012':'#0C0914','#18181B':'#151021','#1F1F23':'#20162F','#313136':'#38264D','#3F3F46':'#493365','#FBB751':'#A855F7'}.items():
    s=s.replace(a,b)
p.write_text(s,encoding='utf-8')
p=root/'client/ui/qml/main2.qml'
p.write_text(p.read_text(encoding='utf-8').replace('title: "AmneziaVPN"','title: "Gtudi VPN"'),encoding='utf-8')

# Hide commercial offers; preserve existing subscription validation.
def patch(relative, replacements):
    p = root / 'client/ui/qml' / relative
    s = p.read_text(encoding='utf-8')
    for old, new in replacements:
        if old not in s:
            raise RuntimeError(f'Expected UI element missing: {relative}: {old}')
        s = s.replace(old, new)
    p.write_text(s, encoding='utf-8')

patch('Pages2/PageSetupWizardApiServicesList.qml', [
    ('property bool hideCard: isPremium && !hasSubscriptionPlans', 'property bool hideCard: isPremium'),
    ('qsTr("VPN by Amnezia")', 'qsTr("Gtudi VPN")'),
])
patch('Pages2/PageSettingsApiServerInfo.qml', [
    ('visible: root.showRenewButton', 'visible: false'),
    ('visible: root.showRenewLink', 'visible: false'),
])
patch('Components/SubscriptionExpiredDrawer.qml', [
    ('visible: root.isRenewalAvailable', 'visible: false'),
    ('root.isRenewalAvailable ? qsTr("Renew to continue using VPN") : ""', '""'),
])
