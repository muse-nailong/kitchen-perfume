import os

ENTRY = (
    "DIY Black Opium-inspired perfume (30ml, ~20% oils). You need: perfumer's alcohol 24g, "
    "distilled water 2g, dark glass bottle. Oils: black coffee absolute 1.2g, vanilla absolute 1.8g, "
    "jasmine absolute 0.7g, orange blossom absolute 0.6g, pear accord 0.5g, pink pepper oil 0.3g, "
    "patchouli oil 0.5g, cedarwood oil 0.4g. Method: 1) Warm vanilla gently until pourable. "
    "2) Add coffee first, stir - this bitter core is the soul; too little and it turns candy, "
    "too much and it smells burnt. 3) Add patchouli and cedar as the base, then jasmine and "
    "orange blossom for the white-floral glow. 4) Finish with pear and pink pepper for sparkle. "
    "5) Top with alcohol and water, shake 1 minute. Rest dark and cool 2-4 weeks, shaking daily "
    "in week one; the coffee softens while vanilla rounds it into that addictive bitter-sweet hug. "
    "Filter if cloudy. Safety: patch-test on inner elbow, wait 24h; avoid eyes, broken skin and "
    "pregnancy; flammable, keep from flame; personal use only, not the original."
)

assert len(ENTRY) <= 1000, len(ENTRY)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(len(ENTRY))
