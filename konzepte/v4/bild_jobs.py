# Bild-Jobs Neubau V4 (27.11.2026): F = HAARSCHARF Friseur (SB2), B = Barbershop (SB4)
import json
PH = ("Real photograph, full-frame camera, natural true skin texture and individual hair strands, subtle film grain, "
      "true-to-life colours, editorial magazine quality, NOT CGI, NOT illustration, no plastic or waxy skin. "
      "No text, no letters, no logos, no watermark. ")
NOC = ("NO clichés: NO barber pole, NO handlebar moustache, NO vintage skull or straight-razor imagery, NO thumbs up, NO posing with scissors. "
       "Every door has exactly ONE handle. ")
GREY = "seamless warm light grey studio paper background (#d8d5ce), soft large window key light from front-left, gentle floor shadow, "
LEON = ("a young man about 23 with dark brown textured wavy hair on top, a fresh mid skin fade on the sides, short neat stubble, "
        "wearing a plain black crew-neck t-shirt and a thin silver chain")
CON = "raw light concrete walls (#cbc7c0), black barber chairs, a bright linear grid of ceiling light strips, "
J = []
def j(i, ar, res, p): J.append({"id": i, "ar": ar, "res": res, "p": i + ". " + p})

# ---- HAARSCHARF Friseur (Studio-Grau + Lackrot)
j("HS4-F-HERO", "16:9", "4K", PH + "Studio portrait of " + LEON + ", front view, head and shoulders centred in the frame, looking straight into the camera with a calm confident expression, " + GREY + "85mm lens, lots of empty grey space left and right of him. " + NOC)
j("HS4-F-TEAM", "16:9", "4K", PH + "Group portrait of four young hair stylists standing relaxed together on a low round light grey turntable platform in a photo studio: a woman about 30 with dark blonde hair in a loose bun and a black knit top, a man about 28 with a short beard and a black overshirt, a woman about 25 with a sleek black bob and a dark grey blazer, a man about 35 with short grey-blonde hair and a black t-shirt; clean black trousers, white sneakers, full bodies visible, friendly confident expressions, " + GREY + "space above them. " + NOC)
j("HS4-F-CHAIR", "16:9", "2K", PH + "An empty modern black leather hydraulic salon chair with chrome base, turned three-quarter to the camera, standing alone on " + GREY + "the chair placed in the left third, empty grey space on the right. " + NOC)
j("HS4-F-BERATUNG", "16:9", "2K", PH + "In a bright minimal hair salon with light grey walls, one deep red chair and a large frameless mirror, a female stylist about 30 (dark blonde loose bun, black knit top) stands behind a seated young woman client and gently lifts a strand of her shoulder-length brown hair while both look into the mirror and talk, consultation before the cut, soft daylight. " + NOC)
j("HS4-F-FARBE", "16:9", "2K", PH + "Close medium shot in a bright minimal salon: a colourist wearing black gloves paints a warm copper hair colour onto sections of a young woman's long hair with a tint brush, foil strips, a black mixing bowl and a small row of hair colour swatches on the light grey counter, the woman wears a black cape and smiles, soft daylight. " + NOC)
j("HS4-F-AUSBILDUNG", "16:9", "2K", PH + "A bright modern salon academy with light grey walls: a young female apprentice about 18 in a black t-shirt cuts hair on a mannequin training head clamped to the counter, comb and scissors in her hands, an experienced stylist about 35 with grey-blonde short hair stands beside her and shows the angle with his hand, focused and relaxed. " + NOC)
j("HS4-F-SALON", "16:9", "2K", PH + "Wide interior of a minimal modern hair salon in daylight: light warm grey walls and floor, four large frameless mirrors, black salon chairs, one single deep red lacquered reception desk, a few green plants, a large shop window on the left with soft daylight, nobody inside, calm and clean. " + NOC)
LOOK = PH + "Studio portrait, head and shoulders, three-quarter view, " + GREY + "85mm lens, relaxed natural expression, plain black top. "
j("HS4-F-L1", "2:3", "2K", LOOK + "A young Black man about 22 with a short even buzz cut and a crisp sharp hairline line-up. " + NOC)
j("HS4-F-L2", "2:3", "2K", LOOK + "A young East Asian man about 24 with a textured French crop on top, short fringe and a low skin fade. " + NOC)
j("HS4-F-L3", "2:3", "2K", LOOK + "A young man about 21 with a modern soft mullet: tousled textured top, short tapered sides, longer wavy hair at the neck. " + NOC)
j("HS4-F-L4", "2:3", "2K", LOOK + "A young man about 25 with tight dark curls on top and a clean curly taper fade on the sides. " + NOC)
j("HS4-F-L5", "2:3", "2K", LOOK + "A young woman about 26 with long layered chestnut brown hair with soft curtain bangs and movement. " + NOC)
j("HS4-F-L6", "2:3", "2K", LOOK + "A young woman about 24 with a sleek glossy chin-length black bob with a blunt cut line. " + NOC)
j("HS4-F-COLOR", "2:3", "2K", PH + "Studio portrait of a young woman about 25 with long glossy wavy hair in a rich warm copper colour, three-quarter turn looking over her shoulder toward the camera, the hair falling over her back and shoulder clearly visible, plain black top, " + GREY + "85mm lens. " + NOC)

# ---- Barbershop (Beton + Schwarz + Lime)
j("HS4-B-STREET", "16:9", "4K", PH + "Night street in a German city after rain, wet dark asphalt and pavement reflecting warm light, a minimal modern barbershop on the ground floor of a raw concrete building: one large frameless glass door with exactly one long vertical black handle, centred and seen straight on from the middle of the street, warm light inside showing a long concrete salon hall with a bright linear grid of ceiling lights and a row of black barber chairs, a thin acid lime (#d4ff3a) light line above the door without any letters, nobody on the street. NO barber pole, NO sign with letters. " + NOC)
j("HS4-B-HALL", "16:9", "4K", PH + "Symmetric one-point perspective view down a long barbershop hall from just inside the glass entrance: " + CON + "a row of black barber chairs and large mirrors on both sides, polished concrete floor, at the very far end one young barber in black works on a client in the last chair, warm and cool light mixed, quiet evening atmosphere. NO barber pole. " + NOC)
j("HS4-B-CHAIR", "16:9", "4K", PH + "Close over-the-shoulder shot at a barber chair in a raw concrete barbershop: a young barber (about 27, black t-shirt, tattooed forearm, short dark hair) blends a skin fade on the side of a young client's head with a cordless clipper with a guard, fine hair clippings on the black cape, linear ceiling light strips reflected in the mirror in front, shallow depth of field, focus on the fade line. " + NOC)
j("HS4-B-TEAM", "16:9", "4K", PH + "Four young male barbers standing in a relaxed line in a raw concrete barbershop hall, " + CON + "all wear black t-shirts or black overshirts, dark trousers, clean sneakers: one about 24 with a skin fade and thin chain, one about 30 with a full trimmed beard, one about 27 with curly hair and tattooed forearms, one about 35 with a shaved head and glasses; confident friendly expressions, symmetric composition. NO barber pole. " + NOC)
j("HS4-B-BART", "16:9", "2K", PH + "Close shot in a raw concrete barbershop: a barber's hands trim and shape a young man's dark full beard with a cordless trimmer, sharp cheek line, comb in the other hand, the client wears a black cape, soft light from linear ceiling strips. " + NOC)
j("HS4-B-RASUR", "16:9", "2K", PH + "Close shot in a raw concrete barbershop: a barber finishes a sharp neckline on a young client with a professional foil shaver, the client leans slightly forward, black cape, clean modern tools on a black tray in the background, precise and calm. " + NOC)
j("HS4-B-AKADEMIE", "16:9", "2K", PH + "Barber academy evening class in a raw concrete hall: three young apprentices (one woman, two men, about 18-22, black t-shirts) practise fades with cordless clippers on mannequin training heads at a long black counter, a master barber about 35 with a shaved head and glasses walks behind them and points at one fade, bright linear ceiling lights. " + NOC)
j("HS4-B-CLIPPER", "2:3", "2K", PH + "Black and white editorial photograph: a barber's tattooed hand holding a modern cordless clipper with a guard close to the camera, dramatic side light, concrete background out of focus, high contrast, fine grain. " + NOC)
BL = PH + "Profile portrait (exact side view), head and shoulders, against a raw light concrete wall (#cbc7c0), soft side light, black t-shirt. "
j("HS4-B-L1", "2:3", "2K", BL + "A young man about 23 with a high skin fade and short textured top. " + NOC)
j("HS4-B-L2", "2:3", "2K", BL + "A young man about 25 with a textured crop, fringe and a low taper fade. " + NOC)
j("HS4-B-L3", "2:3", "2K", BL + "A young Black man about 22 with tight curls on top and a curly drop fade with sharp line-up. " + NOC)
j("HS4-B-L4", "2:3", "2K", BL + "A man about 30 with a short buzz cut and a full, sharply contoured dark beard. " + NOC)
open(__file__.replace("bild_jobs.py", "bild-jobs.json"), "w").write(json.dumps(J, ensure_ascii=False, indent=1))
print(len(J))
