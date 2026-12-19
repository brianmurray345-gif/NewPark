"""Typing Park Lessons - builds lessons-data.js (the whole course) from the plan in
OneDrive/Documents/Typing Park/Lessons/elementary_typing_curriculum_240_lesson_breakdown.txt.

Grades 1-5, 232 lessons (the breakdown's 240 minus its 9 mini-game lessons, which you asked to skip).
All practice text is written here (Typing Park's own), drills are made from the keys learned so far, word
practice only uses words made of keys already learned. Run:  python make_course.py   (writes ../lessons-data.js)

Special keys inside a line: \\n = Enter, \\b = Backspace, \\t = Tab.
Lesson options: name (the child types their own name), eyesUp (no key hints), shiftRule (use the other hand's
Shift), seconds (a timed check), goal (accuracy % to reach)."""
import json, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
rng = random.Random(2026)

# ---------------------------------------------------------------- words (common, friendly)
WORDS = """
a add ads age ago aid air all also and ant any ape are arm art as ask at ate away
baby back bad bag bake ball band bank bark barn bat bath be bead beak bean bear bed bee been bell belt best big bike
bird bit bite black blue boat body bone book boot both bowl box boy bread brick bring brown bug build bus but buy by
cake call came camp can cap car card care cart case cat catch cave cent chair chalk chat chin chip city clap class
clay clean clock close cloud clown coat cold come cook cool corn could cow crab cry cub cup cut
dad dark dash day dear deep desk did dig dish do does dog doll done door dot down draw dream dress drink drum duck
each ear early earth east eat egg eight end eye
face fact fair fall far farm fast feed feel feet fell few fig fill find fine fire first fish fit five flag flat
fly fog food foot for fork form four fox free friend frog from fruit full fun
game garden gas gate gave get gift girl give glad glass go goat gold good got grab grape grass gray great green grew
grow gum
had half hall hand hard has hat have he head hear heart help hen her here hide high hill him his hit hold hole home
hop hope horse hot house how hug huge hunt hut
ice idea if in ink into is it its
jam jar jet job jog join joke joy jug jump just
keep kept key kick kid kind king kit kite kiss knee know
lad lake lamp land lap large last late laugh lead leaf left leg lemon less let lid life lift light like line lion lip
list little live long look lost lot loud love low lunch
mad made mail make man many map mask mat may me meal meat met mice milk mind mix mom moon more most mouse mud mug music
my
nap near neck need nest net new next nice night nine no nod north nose not note now nut
oak oat ocean of off old on once one only open or our out oven over owl
pad page paint pal pan paper park part past pat path paw pay pea peach pen pet pick pie pig pin pink plan plant play
plum pond pool pop pot pull pup purple push put
queen quick quiet quit quite
rabbit race rag rain ran rat read ready red rest rice rich ride right ring river road rock rode roof room rope rose
round row rub rug run
sad safe said sail salad salt same sand sat save saw say school sea seal seat see seed sell send set shall she shell
ship shoe shop short show shut sick side sing sink sip sit six size skip sky sled sleep slide slow small smile snow
so sock sofa soft some son song soon sort soup south space speak spot star stay step stick still stop story street
sun swim
table tag tail take talk tall tap task tea team tell ten tent test than that the them then there they thin thing
think this three tide time tip to toad today toe told tooth top toy tree trip truck try tub turn two
under up us use
van very vest
wag walk wall want warm was wash water wave way we wear web week well went west wet what when where which white who
why wide will win wind wing wish with wolf wood word work world worm would write
yak yard year yell yellow yes yet you young your
zebra zero zip zoo
""".split()

HOME = "asdfghjkl;"

def only(letters):
    s = set(letters)
    return [w for w in WORDS if set(w) <= s]

def wrap(text, width=24):
    """Split text into lines of whole words, at most `width` characters."""
    out, cur = [], ""
    for w in text.split(" "):
        if cur and len(cur) + 1 + len(w) > width:
            out.append(cur); cur = w
        else:
            cur = (cur + " " + w) if cur else w
    if cur: out.append(cur)
    return out

def drill(keys, lines=7, group=(2, 4), width=15):
    """Random little groups of the given keys ('fj' -> 'ffj jfj ...'), every key used."""
    out = []
    for _ in range(lines):
        line = ""
        while True:
            g = "".join(rng.choice(keys) for _ in range(rng.randint(*group)))
            if len(line) + len(g) + (1 if line else 0) > width: break
            line = (line + " " + g) if line else g
        out.append(line)
    return out

def pairs(a, b, lines=6):
    """The classic warm-up for a new pair: aaa bbb, ab ab, ..."""
    base = [f"{a*3} {b*3} {a*3} {b*3}", f"{a} {b} {a} {b} {a} {b}", f"{a}{a} {b}{b} {a}{a} {b}{b}",
            f"{a}{b} {a}{b} {b}{a} {b}{a}", f"{a}{a}{b} {b}{b}{a} {a}{b}{a}", f"{b}{a}{b} {a}{b}{b} {b}{a}{a}"]
    return base[:lines]

def wordlines(letters, n=6, width=22, must=""):
    pool = only(letters)
    if must:
        pool2 = [w for w in pool if any(c in w for c in must)]
        if len(pool2) >= 6: pool = pool2
    if not pool: return []
    out = []
    for _ in range(n):
        line = ""
        while True:
            w = rng.choice(pool)
            if len(line) + len(w) + (1 if line else 0) > width: break
            line = (line + " " + w) if line else w
        out.append(line)
    return out

course = {"grades": [], "units": [], "lessons": []}
def grade(gid, name, target, minutes):
    course["grades"].append({"id": gid, "name": name, "short": gid.upper(), "target": target, "minutes": minutes})
def unit(uid, gid, title):
    course["units"].append({"id": uid, "grade": gid, "title": title})
counter = {}
def lesson(uid, title, lines, keys=(), intro="", **opt):
    gid = uid.split("-")[0]
    counter[gid] = counter.get(gid, 0) + 1
    l = {"id": f"{gid}-{counter[gid]:02d}", "grade": gid, "unit": uid, "num": counter[gid], "title": title,
         "keys": list(keys), "intro": intro, "lines": [x for x in lines if x]}
    l.update({k: v for k, v in opt.items() if v is not None})
    course["lessons"].append(l)

POSTURE = "Sit up tall, feet flat on the floor, and keep your wrists floating just above the keys."
HOME_TIP = "Put your fingers on the home row: A S D F for your left hand and J K L ; for your right. Thumbs rest on the space bar."

# ================================================================ GRADE 1
grade("g1", "Grade 1", "about 5 words a minute, no rush", "5-10 minutes")
unit("g1-a", "g1", "Getting Ready")
lesson("g1-a", "Meet the keyboard", ["a s d f", "j k l ;", "a s d f j k l ;", "f j f j", "a ; a ;", "s l s l"],
       keys="asdfjkl;", intro="Hello! This is your keyboard. " + POSTURE + " Let's say hello to the home row keys.")
lesson("g1-a", "Find the bumps", pairs("f", "j"), keys="fj",
       intro="Feel the F and J keys. Each one has a little bump! Your pointer fingers rest there, so you can find home without looking.")
lesson("g1-a", "The space bar", ["f f f f", "j j j j", "f j f j", "ff jj ff jj", "f  j  f  j", "fj fj fj fj"], keys=" fj",
       intro="The long key at the bottom is the space bar. Tap it with your thumb to put a space between letters.")
lesson("g1-a", "Enter and Backspace", ["f\n", "j\n", "fj\n", "fk\bj", "jd\bf", "ff\n", "jk\bj\n"], keys="\n\b",
       intro="Enter starts a new line: reach with your right pinky. Backspace takes back a mistake: when you see the arrow, press Backspace, then type the right letter.")
lesson("g1-a", "Left hand, right hand", ["asdf jkl;", "fdsa ;lkj", "a ; s l d k f j", "asdf ;lkj", "fj dk sl a;", "ad jk sf l;"],
       keys="asdfjkl;", intro="Your left hand types the keys on the left side, and your right hand types the keys on the right side. Watch which helper hops!")

unit("g1-b", "g1", "Letter Hunt")
for i, n in enumerate([5, 6, 7]):
    lesson("g1-b", f"Left-hand letter hunt {i + 1}", drill("asdfg", n, (1, 2 + i)), keys="asdfg",
           intro="Find A, S, D, F and G with your left hand. G is just one step to the right of F: reach with your pointer finger.")
for i, n in enumerate([5, 6, 7]):
    lesson("g1-b", f"Right-hand letter hunt {i + 1}", drill("hjkl;", n, (1, 2 + i)), keys="hjkl;",
           intro="Find H, J, K, L and ; with your right hand. H is one step to the left of J: reach with your pointer finger.")
SIGHT = ["a", "is", "at", "go", "to"]
for i in range(3):
    ws = SIGHT if i == 0 else SIGHT * 2
    lines = []
    for _ in range(5 + i):
        line = ""
        while True:
            w = rng.choice(ws)
            if len(line) + len(w) + 1 > 15: break
            line = (line + " " + w) if line else w
        lines.append(line)
    lesson("g1-b", f"First words {i + 1}", lines, keys="aisgot",
           intro="Now letters make words! Type the little words: a, is, at, go and to. Look at the keyboard to find the new letters.")
lesson("g1-b", "My first name", [], name="first",
       intro="Type your first name! Write it in the box, then type it a few times. (Your name stays on this screen and is not saved.)")
lesson("g1-b", "My last name", [], name="last",
       intro="Now your last name! Write it in the box, then type it. (Your name stays on this screen and is not saved.)")
lesson("g1-b", "My whole name", [], name="both",
       intro="Your first and last name together, with a space in between. (Your name stays on this screen and is not saved.)")

unit("g1-c", "g1", "Home Row Ready")
for i in range(3):
    lesson("g1-c", f"Hands to home {i + 1}", ["asdf jkl;", "f j", "asdf jkl;", "d k", "asdf jkl;", "s l", "asdf jkl;"][: 5 + i],
           keys="asdfjkl;", intro="Rest your hands in your lap. Now find home: pointers on the bumps of F and J, the other fingers next to them. Back to your lap, and home again!")
lesson("g1-c", "Little phrases", ["go to dad", "a sad lad", "is it a hat", "go to a hall", "dad is glad", "a lad is at a hall"],
       keys=" ", intro="Two and three words with a space between each one. Tap the space bar with your thumb.")

# ================================================================ GRADE 2
grade("g2", "Grade 2", "5-10 words a minute", "10-15 minutes")
unit("g2-a", "g2", "Home Row Keys")
stages = [("f", "j", "pointer fingers"), ("d", "k", "middle fingers"), ("s", "l", "ring fingers"), ("a", ";", "pinky fingers"), ("g", "h", "pointer fingers reach in")]
known = ""
for a, b, who in stages:
    known += a + b
    for i in range(3):
        if i == 0: lines = pairs(a, b)
        elif i == 1: lines = drill(a + b, 6, (2, 4))
        else: lines = drill(known, 7, (2, 5))
        lesson("g2-a", f"{a.upper()} and {b.upper()}" + ("" if i == 0 else f" practice {i}"), lines, keys=a + b,
               intro=f"{a.upper()} and {b.upper()} are typed by your {who}." + (" " + HOME_TIP if i == 0 and a == "f" else ""))
for i in range(4):
    lines = ["asdf jkl;", ";lkj fdsa"] + drill(HOME[:4] if i % 2 == 0 else HOME[5:], 2, (3, 4)) + drill(HOME, 3, (3, 5))
    lesson("g2-a", f"Home row echo {i + 1}", lines, keys="asdfjkl;", intro="Echo the home row: asdf with your left hand, jkl; with your right. Keep your fingers resting on home.")
HOME_WORDS = ["sad", "dad", "lad", "fall", "glass", "ask", "had", "add", "all", "gas", "has", "half", "hall", "salad", "flag", "flash", "dash", "glad", "lag", "shall"]
for i in range(4):
    lines = []
    for _ in range(6):
        line = ""
        while True:
            w = rng.choice(HOME_WORDS)
            if len(line) + len(w) + 1 > 18: break
            line = (line + " " + w) if line else w
        lines.append(line)
    lesson("g2-a", f"Home row words {i + 1}", lines, keys=HOME, intro="Real words made only of home row keys: sad, dad, fall, glass, ask, had, and more!")

unit("g2-b", "g2", "Home Row Fluency")
TIPS = ["Elbows by your sides, bent like the corner of a box.", "Eyes on the screen, not on your hands. Trust your fingers!",
        "Shoulders relaxed and wrists floating. Breathe!", "Sit back, sit tall, and feet flat on the floor."]
for i, tip in enumerate(TIPS):
    lesson("g2-b", f"Body check {i + 1}", drill(HOME, 6, (3, 5), 16), keys=HOME, intro=tip + " Then type the home row practice.")
HOME_SENT = ["dad had a salad.", "a lad has a flag.", "ask dad.", "all lads had salad.", "a glass fell.", "dad has a flask.",
             "a sad lad asks dad.", "a hall has a flag.", "dad adds salt.", "a lass had a salad.", "all fall.", "dad has a sash."]
for i in range(4):
    lesson("g2-b", f"Home row sentences {i + 1}", rng.sample(HOME_SENT, 6), keys=". ",
           intro="Sentences end with a full stop (a period). It's the key below L: reach down with your right ring finger.")
for i in range(4):
    lesson("g2-b", f"Home row goal {i + 1}", drill(HOME, 4, (3, 5), 16) + rng.sample(HOME_SENT, 3), keys=HOME, goal=90,
           intro="Goal: 90% right or better. Go steady: being right matters more than being fast.")

# ================================================================ GRADE 3
grade("g3", "Grade 3", "10-15 words a minute", "15 minutes")
unit("g3-a", "g3", "Top Row Keys")
letters = HOME.replace(";", "")
TOP = [("r", "u", "pointer fingers reach up"), ("e", "i", "middle fingers reach up"), ("w", "o", "ring fingers reach up"),
       ("q", "y", "a pinky reach and a pointer reach"), ("p", "t", "a pinky reach and a pointer reach")]
for a, b, who in TOP:
    letters += a + b
    for i in range(4):
        if i == 0: lines = pairs(a, b)
        elif i == 1: lines = drill(a + b + "fjdk", 6, (2, 4))
        elif i == 2: lines = drill(letters, 6, (2, 4), 16)
        else: lines = wordlines(letters, 6, 20, must=a + b) or drill(letters, 6, (3, 5))
        lesson("g3-a", f"{a.upper()} and {b.upper()}" + ("" if i == 0 else f" practice {i}"), lines, keys=a + b,
               intro=f"{a.upper()} and {b.upper()} are on the top row: {who}, then come back home.")
for i in range(5):
    lines = ["fr ju fr ju", "de ki de ki", "sw lo sw lo", "aq ;p aq ;p", "ft jy ft jy"][i:] + drill(letters, 3, (3, 5), 16)
    lesson("g3-a", f"Up and back {i + 1}", lines[:6], keys="", intro="Travel from the home row up to the top row and back again. Always come back home!")
for i in range(5):
    lesson("g3-a", f"Top row review {i + 1}", wordlines(letters, 6, 22), keys="", intro="Words made of home row and top row keys. You know 18 letters now!")

unit("g3-b", "g3", "Bottom Row Keys")
BOTTOM = [("v", "m", "pointer fingers reach down"), ("c", ",", "middle fingers reach down"), ("x", ".", "ring fingers reach down"),
          ("z", "/", "pinky fingers reach down"), ("b", "n", "pointer fingers reach down and in")]
for a, b, who in BOTTOM:
    letters += a + b
    for i in range(4):
        if i == 0: lines = pairs(a, b)
        elif i == 1: lines = drill(a + b + "fjdk", 6, (2, 4))
        elif i == 2: lines = drill(letters.replace(",", "").replace(".", "").replace("/", "") + a + b, 6, (2, 4), 16)
        else:
            lines = wordlines(letters, 6, 20, must=a + b) if a.isalpha() and len(only(letters)) > 10 else drill(a + b + "asdfjkl", 6, (2, 4))
            if a == "c": lines = [l.replace(" ", ", ", 1) for l in wordlines(letters, 6, 18, must="c")]
            if a == "x": lines = [l + "." for l in wordlines(letters, 6, 18, must="x")]
        lesson("g3-b", f"{a.upper()} and {b.upper()}" + ("" if i == 0 else f" practice {i}"), lines, keys=a + b,
               intro=f"{a.upper()} and {b.upper()} are on the bottom row: {who}, then come back home.")
for i in range(5):
    lines = ["fv jm fv jm", "dc k, dc k,", "sx l. sx l.", "az ;/ az ;/", "fb jn fb jn"][i:] + drill("abcdefghijklmnopqrstuvwxyz", 3, (3, 5), 16)
    lesson("g3-b", f"Up, down and back {i + 1}", lines[:6], keys="", intro="Travel between all three rows: up, home, down, home. Every finger takes a turn!")
for i in range(4):
    lesson("g3-b", f"The Tab key {i + 1}", ["\tcat", "\tdog", "\ta big hat", "\tsun\tfun", "\tred\tblue", "\tone\ttwo"][i:i + 4] + wordlines(letters, 2, 16),
           keys="\t", intro="Tab jumps forward a big step, like the start of a new paragraph. Reach up-left with your left pinky. Remember to stretch and rest your eyes after typing!")
for i in range(4):
    lesson("g3-b", f"Eyes up {i + 1}", wordlines("abcdefghijklmnopqrstuvwxyz", 6, 22), keys="", eyesUp=True,
           intro="No hints this time: the keyboard won't light up. Keep your eyes on the screen and let your fingers find the keys!")
lesson("g3-b", "All the letters", ["the quick fox jumps", "over a lazy dog", "pack my box with", "five dozen jugs"] + wordlines("abcdefghijklmnopqrstuvwxyz", 3, 22),
       keys="", intro="Every letter of the alphabet in a few lines. You know them all now!")
lesson("g3-b", "Alphabet goal", wordlines("abcdefghijklmnopqrstuvwxyz", 7, 22), keys="", goal=90,
       intro="Goal: 90% right or better, using the whole alphabet. Steady and careful!")

# ================================================================ GRADE 4
grade("g4", "Grade 4", "15-20 words a minute", "15 minutes")
unit("g4-a", "g4", "Warm-Ups and Sound-Alike Words")
WARM = ["Type slowly and smoothly, like a song with a steady beat.", "Check your screen: is it at eye level, about an arm away?",
        "Accuracy first: a careful typist becomes a fast typist.", "Keep every finger close to home.", "Light taps, not hard bangs!"]
for i, tip in enumerate(WARM):
    lesson("g4-a", f"Warm-up {i + 1}", wordlines("abcdefghijklmnopqrstuvwxyz", 6, 24), keys="", intro=tip)
TRICKY1 = [["i went to the park too.", "we have two dogs.", "give it to me, too.", "two cats ran to us."],
           ["i accept your gift.", "all of us except tom.", "we accept the plan.", "everyone except me sang."],
           ["my mom gave good advice.", "i advise you to rest.", "thank you for the advice.", "they advise us to wait."],
           ["you can achieve it.", "i believe in you.", "we achieve big goals.", "do you believe me?"],
           ["we went by the lake.", "say bye to grandma.", "we buy milk and bread.", "bye, see you soon."]]
for i, s in enumerate(TRICKY1):
    lesson("g4-a", ["To, too and two", "Accept and except", "Advice and advise", "Achieve and believe", "By, bye and buy"][i], s,
           keys="", intro="Some words sound alike but are spelled differently. Look closely at each one as you type it.")
for i in range(5):
    pool = [x for g in TRICKY1 for x in g]
    lesson("g4-a", f"Sound-alike practice {i + 1}", rng.sample(pool, 6), keys="", intro="Mixed practice with all the sound-alike words. Look carefully!")

unit("g4-b", "g4", "Shift and Capitals")
lesson("g4-b", "The Shift keys", ["F J F J", "Fj Jf Fj Jf", "D K D K", "Dk Kd Dk Kd", "S L S L", "Sl Ls Sl Ls"], keys="",
       shiftRule=True, intro="Shift makes capital letters. Hold Shift with one pinky and type the letter with the other hand: a left-hand letter uses the right Shift, a right-hand letter uses the left Shift.")
lesson("g4-b", "Shift with the other hand", ["A S D F", "J K L", "Aa Ss Dd Ff", "Jj Kk Ll", "Fa Ja Da Ka"], keys="", shiftRule=True,
       intro="Remember the rule: the hand that types the letter does not press Shift. The other pinky holds Shift.")
lesson("g4-b", "Shift rule practice", ["Ask Dad", "All Lads", "Glad Dad", "Dad Has Salad", "Sad Lads"], keys="", shiftRule=True,
       intro="Capitals at the start of each word. Other-hand Shift every time!")
CAP_HOME = [("F", "J"), ("D", "K"), ("S", "L"), ("A", ":"), ("G", "H")]
CAP_TOP = [("T", "Y"), ("R", "U"), ("E", "I"), ("W", "O"), ("Q", "P")]
CAP_BOT = [("V", "M"), ("C", "?"), ("Z", "N"), ("X", "B")]
for a, b in CAP_HOME + CAP_TOP + CAP_BOT:
    la, lb = a.lower(), b.lower() if b.isalpha() else b
    lines = [f"{a} {b} {a} {b}", f"{a}{la} {b}{lb if b.isalpha() else ''}".strip(), f"{a}{la}{la} {b}{b} {a}{a}"]
    names = [w.capitalize() for w in WORDS if w[0] in (la, lb) and len(w) <= 6]
    rng.shuffle(names)
    if names: lines += [" ".join(names[:3]), " ".join(names[3:6])]
    if b == "?": lines += ["Can you see?", "Is it cold?"]
    if b == ":": lines += ["Note: Ask Dad", "List: A, B, C"]
    unit_id = "g4-b"
    lesson(unit_id, f"Capital {a} and {b}", [x for x in lines if x.strip()], keys="", shiftRule=True,
           intro=f"Capital {a} and {b}" + ("" if b.isalpha() else f" (Shift + {'/' if b == '?' else ';'})") + ". Hold Shift with the other hand's pinky.")
lesson("g4-b", "Bottom row capitals review", ["Vic Max Zoe", "Can Ben Nat", "Xena Bob Mia", "Zip Up, Nat!", "Come Back, Ben"], keys="", shiftRule=True,
       intro="All the bottom row capitals together.")
PROPER = [["My name is Sam.", "I live in Texas.", "Mia has a cat.", "We visit Paris."],
          ["Is it Monday?", "Can Ben come too?", "Where is Lily?", "Did Max win?"],
          ["The Nile is long.", "We read about Mars.", "Leo was in Canada.", "Jen likes June."],
          ["Who is your friend?", "Tom went to Rome.", "Is Ava at home?", "We love Fridays."]]
for i, s in enumerate(PROPER):
    lesson("g4-b", ["Names of people", "Asking questions", "Names of places", "Capitals and questions"][i], s, keys="",
           intro="Names of people, places and days start with a capital letter, and so does every sentence. A question ends with a question mark.")
for i in range(3):
    pool = [x for g in PROPER for x in g]
    lesson("g4-b", f"Capitals practice {i + 1}", rng.sample(pool, 6), keys="", intro="Mixed capital letter practice. Shift with the other hand!")

unit("g4-c", "g4", "Letter Teams and Reading")
PATTERNS = ["the", "ing", "tion", "est", "and", "int", "ship", "nth", "ear", "ore"]
EXTRA = {"tion": ["action", "nation", "station", "motion", "lotion", "fiction", "mention", "section"],
         "ship": ["ship", "shipping", "friendship", "worship", "spaceship", "airship"],
         "nth": ["ninth", "tenth", "month", "seventh", "fifth", "eleventh"],
         "int": ["into", "mint", "print", "point", "paint", "hint", "pint", "winter"],
         "est": ["best", "rest", "nest", "test", "west", "biggest", "fastest", "forest"],
         "ing": ["sing", "ring", "king", "wing", "going", "playing", "reading", "jumping"],
         "ear": ["ear", "hear", "near", "year", "bear", "learn", "early", "clear"],
         "ore": ["more", "store", "shore", "score", "before", "explore", "core", "chore"],
         "the": ["the", "them", "then", "there", "other", "mother", "father", "weather"],
         "and": ["and", "hand", "sand", "band", "land", "stand", "grand", "candy"]}
for p in PATTERNS:
    ws = sorted(set(EXTRA[p] + [w for w in WORDS if p in w]))
    lines = []
    for _ in range(6):
        line = ""
        while True:
            w = rng.choice(ws)
            if len(line) + len(w) + 1 > 22: break
            line = (line + " " + w) if line else w
        lines.append(line)
    lesson("g4-c", f"Letter team: {p}", lines, keys="", intro=f"Letters that often go together: {p}. Type the team smoothly, like one quick move.")
PASSAGES4 = [("Animals: the octopus", "An octopus has eight arms. It can change color to hide from danger. It is very clever and can even open jars!"),
             ("Science: water", "Water can be a solid, a liquid or a gas. Ice is solid water. When water boils, it turns into steam."),
             ("Geography: mountains", "Mountains are very tall hills. The tallest mountain in the world is Mount Everest. It is in Asia."),
             ("Animals: bees", "Bees fly from flower to flower. They collect nectar and make honey. Bees help plants grow fruit."),
             ("Science: the moon", "The moon goes around the Earth. It has no light of its own. It shines because the sun lights it up.")]
for t, p in PASSAGES4:
    lesson("g4-c", t, wrap(p, 26), keys="", intro="A short reading to type. Read a few words ahead, and keep a steady rhythm.")
for i in range(3):
    pool = [x for g in PROPER for x in g] + [x for g in TRICKY1 for x in g]
    lesson("g4-c", f"Careful typing {i + 1}", rng.sample(pool, 6), keys="", goal=95,
           intro="Careful typing challenge: try to get 95% right or better. Slow and steady wins!")
for i in range(2):
    t, p = PASSAGES4[i + 2]
    lesson("g4-c", f"Grade 4 check {i + 1}", wrap(p, 26), keys="", goal=92,
           intro="Grade 4 check: aim for 92% right or better and about 15 to 20 words a minute.")

# ================================================================ GRADE 5
grade("g5", "Grade 5", "20-25 words a minute", "15-20 minutes")
unit("g5-a", "g5", "Sound-Alikes and Letter Teams")
TRICKY2 = [("Lose and loose", ["Do not lose your hat.", "My tooth is loose.", "We will not lose.", "The knot came loose."]),
           ("Desert and dessert", ["A desert is dry.", "Ice cream is a dessert.", "Camels live in the desert.", "Is there dessert today?"]),
           ("Piece and peace", ["May I have a piece?", "We want peace.", "A piece of the puzzle.", "Peace and quiet at last."]),
           ("Definitely", ["I will definitely come.", "That is definitely mine.", "Definitely, yes!", "It is definitely raining."]),
           ("Sound-alike review", ["Lose a piece of dessert?", "Peace in the desert.", "Definitely not loose.", "A piece of peace."])]
for t, s in TRICKY2:
    lesson("g5-a", t, s, keys="", intro="Words that sound alike or are easy to misspell. Look at every letter.")
PAT2 = {"eal": ["meal", "real", "deal", "seal", "heal", "steal", "reveal", "cereal"],
        "ate": ["late", "gate", "plate", "skate", "state", "create", "date", "crate"],
        "ted": ["tested", "painted", "visited", "wanted", "started", "melted", "lifted", "planted"],
        "one": ["one", "done", "bone", "stone", "phone", "alone", "someone", "zone"],
        "ame": ["game", "name", "came", "same", "frame", "flame", "became", "tame"],
        "tor": ["motor", "doctor", "actor", "visitor", "story", "history", "storm", "editor"],
        "ine": ["nine", "line", "fine", "pine", "shine", "mine", "dine", "machine"],
        "ave": ["gave", "save", "wave", "cave", "brave", "have", "behave", "pave"],
        "ound": ["round", "sound", "found", "ground", "pound", "around", "hound", "mound"],
        "age": ["page", "cage", "stage", "age", "garage", "village", "message", "image"]}
for p, ws in PAT2.items():
    lines = []
    for _ in range(6):
        line = ""
        while True:
            w = rng.choice(ws)
            if len(line) + len(w) + 1 > 24: break
            line = (line + " " + w) if line else w
        lines.append(line)
    lesson("g5-a", f"Letter team: {p}", lines, keys="", intro=f"The letter team {p}: type it as one smooth move.")

unit("g5-b", "g5", "The Number Row")
NUMS = [("4", "7", "pointer fingers reach up two rows"), ("3", "8", "middle fingers reach up two rows"), ("2", "9", "ring fingers reach up two rows"),
        ("1", "0", "pinky fingers reach up two rows"), ("5", "6", "pointer fingers reach up and in")]
digits = ""
for a, b, who in NUMS:
    digits += a + b
    count = 2 if a == "5" else 3
    for i in range(count):
        if i == 0: lines = pairs(a, b)
        elif i == 1: lines = drill(a + b, 6, (2, 4))
        else: lines = [f"{rng.choice(digits)}{rng.choice(digits)} {w}" for w in rng.sample(["cats", "dogs", "apples", "kids", "books", "stars", "boats", "birds"], 6)]
        lesson("g5-b", f"Numbers {a} and {b}" + ("" if i == 0 else f" practice {i}"), lines, keys=a + b,
               intro=f"{a} and {b} are on the number row: {who}, then come back home.")
lesson("g5-b", "Number row travel", ["10 20 30 40 50", "60 70 80 90", "1234 5678 90", "12 34 56 78 90", "2026 1999 1066", "365 days a year"],
       keys="", intro="All the numbers! Up to the number row and back home again.")

unit("g5-c", "g5", "Symbols")
SYM = [("$", "&", "4", "7"), ("#", "*", "3", "8"), ("@", "(", "2", "9"), ("!", ")", "1", "0"), ("%", "^", "5", "6")]
SYM_LINES = {"$": ["$4 $7 $10", "It costs $5.", "I have $20."], "&": ["you & me", "cats & dogs", "salt & pepper"],
             "#": ["#1 #2 #3", "Room #4", "Team #7"], "*": ["2 * 3", "5 * 4 = 20", "* star *"],
             "@": ["@ @ @", "6 @ $2 each", "meet @ 3"], "(": ["(a) (b) (c)", "(yes)", "(see page 9)"],
             "!": ["Wow!", "Yes! Yes!", "Hooray!"], ")": ["(1) (2) (3)", "(the end)", "(smile)"],
             "%": ["50%", "100% done", "25% off"], "^": ["2^3", "^ ^ ^", "10^2 = 100"]}
for a, b, ka, kb in SYM:
    for i in range(2):
        lines = ([f"{a} {b} {a} {b}", f"{a}{a} {b}{b} {a}{b}"] + SYM_LINES[a] + SYM_LINES[b]) if i == 0 else \
                (SYM_LINES[a] + SYM_LINES[b] + [f"{a}{b} {b}{a} {a}{b}"])
        lesson("g5-c", f"Symbols {a} and {b}" + ("" if i == 0 else " practice"), lines, keys="",
               intro=f"{a} is Shift + {ka} and {b} is Shift + {kb}. Hold Shift with the other hand's pinky.")

unit("g5-d", "g5", "Real-World Typing")
PASSAGES5 = [("History: the first flight", "In 1903, the Wright brothers flew the first airplane. The flight lasted only twelve seconds, but it changed the world."),
             ("Science: plants", "Plants make their own food from sunlight, water and air. This is called photosynthesis. Leaves are like tiny kitchens!"),
             ("Wise words", "Well done is better than well said. (Benjamin Franklin) The best way to learn is to try, try and try again."),
             ("Geography: rivers", "Rivers start high up in hills and mountains. They flow down to lakes and to the sea. Many towns grow beside rivers.")]
for t, p in PASSAGES5:
    lesson("g5-d", t, wrap(p, 28), keys="", intro="A reading passage with capitals, numbers and punctuation. Keep a steady beat.")
RELAY = [["One sunny day, a fox", "found a shiny key.", "It opened a tiny door", "in an old oak tree."],
         ["Inside the door was", "a room full of books.", "The fox read all day", "and learned to type!"],
         ["Write about your day:", "I woke up early.", "I ate my breakfast.", "Then I went to school."]]
for i, s in enumerate(RELAY):
    lesson("g5-d", f"Story relay {i + 1}", s, keys="", intro="Sentence by sentence, the story grows. Type each part of the story.")
TIMED = "Typing is like riding a bike. At first it feels slow, but every day it gets a little easier. Soon your fingers know the way, and you can type as fast as you can think. Keep your eyes on the screen and your hands on home."
for i in range(2):
    lesson("g5-d", f"One-minute check {i + 1}", wrap(TIMED, 28) * 2, keys="", seconds=60,
           intro="A one-minute typing check. Type as much as you can, as correctly as you can. Focus on rhythm and few mistakes.")
lesson("g5-d", "Typing graduation", wrap("You did it! You learned the home row, the top row, the bottom row, capitals, numbers and symbols. Now your fingers can fly. Keep practicing, and have fun typing!", 28),
       keys="", goal=95, intro="The final lesson! Type your graduation message, aiming for 95% right or better. Congratulations!")

# ---------------------------------------------------------------- checks and output
for l in course["lessons"]:
    if not l["lines"] and "name" not in l: raise SystemExit("empty lesson " + l["id"])
    for x in l["lines"]:
        if len(x) > 32: raise SystemExit(f"line too long in {l['id']}: {x!r}")
print(len(course["lessons"]), "lessons;", {g["id"]: sum(1 for l in course["lessons"] if l["grade"] == g["id"]) for g in course["grades"]})
out = os.path.join(HERE, "..", "lessons-data.js")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    f.write("/* Typing Park Lessons - the course. MADE BY src/make_course.py: change that file and run it, don't edit this one. */\n")
    f.write("window.TPCourseData = " + json.dumps(course, ensure_ascii=False, indent=0) + ";\n")
print("wrote", os.path.relpath(out, HERE), os.path.getsize(out) // 1024, "KB")
