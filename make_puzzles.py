from datetime import date, timedelta
from itertools import combinations, product
from pathlib import Path
from random import Random


START_DATE = date(2026, 11, 19)
OUTPUT_FILE = Path(__file__).parent / "backend" / "puzzles.py"

# Each line is a pool of eight words related to one possible anchor.
# A puzzle takes four words from each of three different pools.

NATURE = (
    "cedar fern moss sapling birch canopy redwood grove",               # forest
    "reef tide kelp coral lagoon current seawater wave",               # ocean
    "ember flame spark ash blaze cinder smoke wildfire",               # fire
    "frost snow sleet icicle blizzard snowflake slush snowdrift",      # winter
    "dune cactus oasis sand mirage sandstorm mesa arroyo",             # desert
    "orbit comet nebula asteroid galaxy planet meteor moon",           # space
    "creek stream tributary delta rapids brook waterfall estuary",     # river
    "summit peak ridge cliff crag slope alpine foothill",              # mountain
    "mulch seedling compost trellis flowerbed soil planter greenhouse", # garden
    "thunder lightning gust downpour hail squall cyclone tempest",     # storm
    "stalactite cavern grotto stalagmite limestone bat sinkhole tunnel", # cave
    "shore shell surf sandcastle driftwood seagull boardwalk coastline", # beach
)

LIVING_THINGS_AND_FOOD = (
    "feather beak wing talon nest plumage fledgling perch",            # bird
    "beetle moth ant cricket termite dragonfly wasp cicada",           # insect
    "mane hoof saddle bridle stirrup foal reins gallop",               # horse
    "whisker kitten meow purr feline tabby tomcat catnip",             # cat
    "blubber fluke blowhole baleen humpback beluga orca flipper",      # whale
    "gecko iguana python tortoise viper crocodile skink alligator",    # reptile
    "peach plum mango pear apricot papaya banana nectarine",           # fruit
    "cinnamon cumin paprika nutmeg clove turmeric cardamom coriander", # spice
    "tulip daisy orchid lily iris peony poppy marigold",               # flower
    "cheddar brie gouda feta ricotta mozzarella parmesan provolone",  # cheese
    "espresso latte roast mocha cappuccino arabica robusta decaf",     # coffee
    "loaf crust crumb sourdough baguette ciabatta rye brioche",        # bread
)

ARTS_AND_SPORTS = (
    "melody rhythm harmony chord chorus tempo bass treble",            # music
    "canvas easel pigment palette watercolor brush acrylic gouache",  # painting
    "needle thread thimble seam stitch hem bobbin spool",              # sewing
    "clay kiln glaze stoneware porcelain terracotta earthenware slip", # pottery
    "stage curtain actor script rehearsal backstage spotlight audience", # theater
    "paragraph draft prose chapter sentence manuscript essay stanza",  # writing
    "lens shutter aperture exposure tripod negative portrait darkroom", # photography
    "pawn rook bishop knight checkmate king queen castling",           # chess
    "pitcher batter dugout inning catcher outfield shortstop bunt",    # baseball
    "bow arrow quiver fletching nock bullseye archer bowstring",       # archery
    "mast sail rudder keel rigging jib hull tiller",                   # sailing
    "pedal spoke handlebar sprocket bicycle derailleur kickstand crank", # cycling
)

EVERYDAY_LIFE = (
    "locomotive rail caboose carriage sleeper station freight boxcar", # train
    "dial pendulum tick chime hour minute second timepiece",           # clock
    "moat turret keep rampart battlement drawbridge portcullis fortress", # castle
    "shelf catalog librarian bookcase archive checkout index bookmark", # library
    "croissant muffin pastry cupcake scone bagel turnover tart",       # bakery
    "sawdust chisel timber mallet lathe lumber plywood workbench",     # carpentry
    "skillet spatula ladle saucepan whisk grater colander oven",       # kitchen
    "runway terminal hangar airliner boarding takeoff landing pilot",  # airport
    "stamp envelope postmark parcel postage mailbox letter postcard", # mail
    "dosage tablet vaccine prescription capsule ointment syringe pharmacy", # medicine
    "coin banknote penny dime nickel quarter currency cash",           # money
    "backstroke freestyle breaststroke butterfly goggles kickboard relay lap", # swimming
)

topic_families = (NATURE, LIVING_THINGS_AND_FOOD, ARTS_AND_SPORTS, EVERYDAY_LIFE)
rng = Random(365)

# Pick from three separate families so the daily topics have some variety.
topic_triples = []
for first, second, third in combinations(topic_families, 3):
    topic_triples.extend(product(first, second, third))

rng.shuffle(topic_triples)

puzzles = {}

for day_number, topics in enumerate(topic_triples[:365]):
    words = []

    for topic in topics:
        words.extend(rng.sample(topic.split(), 4))

    # Mix the words so their starting order doesn't reveal the groups.
    rng.shuffle(words)

    puzzle_date = START_DATE + timedelta(days=day_number)
    puzzles[puzzle_date.isoformat()] = words

assert len(puzzles) == 365
assert all(len(words) == len(set(words)) == 12 for words in puzzles.values())
assert len({frozenset(words) for words in puzzles.values()}) == 365

# "x" creates the file only if it doesn't already exist.
# This protects any puzzles you've already written or edited.
if OUTPUT_FILE.exists():
    raise SystemExit(f"{OUTPUT_FILE} already exists. Your existing puzzles were preserved.")

with OUTPUT_FILE.open("x", encoding="utf-8") as file:
    file.write("puzzles = {\n")
    for puzzle_date, words in puzzles.items():
        file.write(f"    {puzzle_date!r}: {words!r},\n")
    file.write("}\n")

print(f"Created {OUTPUT_FILE} with {len(puzzles)} daily puzzles.")