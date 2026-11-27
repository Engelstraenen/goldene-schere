# Look-Finder getrennt Männer/Frauen (27.11.2026): 2 neue Männer-, 4 neue Frauen-Looks, gleicher Studio-Look wie HS4-F-L1..L6
import json, importlib.util, os
spec = importlib.util.spec_from_file_location('bj', os.path.join(os.path.dirname(__file__), 'bild_jobs.py')); bj = importlib.util.module_from_spec(spec); spec.loader.exec_module(bj)
LOOK, NOC = bj.LOOK, bj.NOC
J = []
def j(i, p): J.append({"id": i, "ar": "2:3", "res": "2K", "ref": None, "p": i + ". " + LOOK + p + " " + NOC})
j("HS4-F-L7", "A young man about 26 with a textured quiff: medium length on top brushed up and back with volume and natural texture, short tapered sides, clean neckline.")
j("HS4-F-L8", "A young man about 27 with long straight dark blond hair to his shoulders tucked behind one ear, healthy ends, natural middle part, light stubble.")
j("HS4-F-L9", "A young woman about 25 with a short textured pixie cut, longer soft side-swept fringe, tapered neck, dark brown hair.")
j("HS4-F-L10", "A young woman about 27 with a shoulder-length curly shag: defined natural curls, layered with face-framing curtain fringe, dark brown curly hair.")
j("HS4-F-L11", "A young woman about 24 with a collarbone-length wavy lob (long bob) with soft undone beach waves, light honey blonde hair.")
j("HS4-F-L12", "A young Black woman about 26 with long natural voluminous curls past her shoulders, shaped curl cut with rounded layers, healthy defined coils.")
open(__file__.replace('look_jobs.py', 'look-jobs.json'), 'w').write(json.dumps(J, ensure_ascii=False, indent=1))
print(len(J))
