#!/usr/bin/env python3
"""
Build 1000 track metadata (tracks_1000.json) for batch music generation.

Generates:
  - 700 instrumental BGM tracks (35 per category x 20 categories)
  - 300 vocal tracks (20 per category x 15 categories)

Usage:
    python build_tracks.py
    python build_tracks.py --out custom_tracks.json
    python build_tracks.py --stats   # print category breakdown only
"""

import json
import random
import argparse
from pathlib import Path

random.seed(42)  # reproducible; change or remove for variety

OUTPUT_FILE = Path(__file__).parent / "tracks_1000.json"

# ============================================================================
# Instrumental BGM categories (20 categories x 35 tracks = 700)
# ============================================================================
BGM_CATEGORIES = [
    {
        "name": "Upbeat Pop",
        "moods": ["Happy", "Bright", "Fun", "Cheerful", "Lively", "Energetic"],
        "bpm": (110, 130),
        "instruments_pool": [
            "Piano", "Claps", "Synth Bass", "Electric Guitar", "Drums",
            "Ukulele", "Brass Stabs", "Strings", "Shaker", "Organ",
        ],
        "use_cases": ["Travel Vlog", "Morning Routine", "Lifestyle", "Party", "Celebration", "Dance", "Shopping"],
        "energy": (3, 5),
        "prompt_style": "upbeat pop instrumental",
    },
    {
        "name": "Chill & Lounge",
        "moods": ["Calm", "Relaxed", "Smooth", "Mellow", "Serene", "Breezy"],
        "bpm": (70, 95),
        "instruments_pool": [
            "Rhodes", "Soft Pad", "Brushed Drums", "Nylon Guitar", "Flute",
            "Vibraphone", "Ambient Synth", "Soft Bass", "Harp", "Cello",
        ],
        "use_cases": ["Spa", "Lifestyle", "ASMR", "Night Routine", "Skincare", "Reading", "Sunset"],
        "energy": (1, 3),
        "prompt_style": "chill lounge instrumental",
    },
    {
        "name": "Cinematic Epic",
        "moods": ["Dramatic", "Powerful", "Grand", "Triumphant", "Intense", "Majestic"],
        "bpm": (80, 140),
        "instruments_pool": [
            "Orchestra", "Brass", "Timpani", "Choir", "Strings", "Taiko Drums",
            "French Horn", "War Drums", "Piano", "Sub Bass",
        ],
        "use_cases": ["Movie Trailer", "Gaming", "Action", "Fantasy", "Documentary", "Sports Highlight"],
        "energy": (3, 5),
        "prompt_style": "cinematic epic instrumental",
    },
    {
        "name": "Electronic & EDM",
        "moods": ["Energetic", "Groovy", "Futuristic", "Pulsing", "Intense", "Euphoric"],
        "bpm": (120, 145),
        "instruments_pool": [
            "Synth", "808", "Arpeggios", "Hi-Hats", "Bass Drop", "Drum Machine",
            "Pluck Synth", "Acid Synth", "Vocal Chops", "Reverb FX",
        ],
        "use_cases": ["Dance", "Fashion", "Club", "Gym", "Tech Review", "Festival"],
        "energy": (3, 5),
        "prompt_style": "electronic EDM instrumental",
    },
    {
        "name": "Lo-fi & Study",
        "moods": ["Mellow", "Cozy", "Focused", "Nostalgic", "Dreamy", "Hazy"],
        "bpm": (70, 90),
        "instruments_pool": [
            "Vinyl Piano", "Soft Beat", "Jazz Guitar", "Rhodes", "Lo-fi Drums",
            "Tape Hiss", "Ambient Pad", "Muted Bass", "Flute Sample", "Chiptune",
        ],
        "use_cases": ["Study", "Work From Home", "Coding", "Reading", "Late Night", "Campus"],
        "energy": (1, 2),
        "prompt_style": "lo-fi chill hop instrumental",
    },
    {
        "name": "Corporate & Tech",
        "moods": ["Inspiring", "Professional", "Clean", "Confident", "Modern", "Optimistic"],
        "bpm": (100, 120),
        "instruments_pool": [
            "Acoustic Guitar", "Piano", "Light Drums", "Claps", "Strings",
            "Synth Pad", "Whistling", "Click Track", "Soft Brass", "Light Beat",
        ],
        "use_cases": ["Presentation", "Product Demo", "Explainer", "Tutorial", "Brand Story", "Keynote"],
        "energy": (2, 4),
        "prompt_style": "corporate motivational instrumental",
    },
    {
        "name": "Acoustic & Folk",
        "moods": ["Warm", "Nostalgic", "Organic", "Intimate", "Heartfelt", "Rustic"],
        "bpm": (90, 110),
        "instruments_pool": [
            "Acoustic Guitar", "Banjo", "Harmonica", "Fiddle", "Mandolin",
            "Stomp Box", "Ukulele", "Whistling", "Cello", "Finger Snaps",
        ],
        "use_cases": ["Outdoor", "Camping", "Cooking", "Road Trip", "Homecoming", "Garden"],
        "energy": (2, 3),
        "prompt_style": "acoustic folk instrumental",
    },
    {
        "name": "Hip-Hop Beats",
        "moods": ["Cool", "Confident", "Urban", "Smooth", "Driven", "Bold"],
        "bpm": (85, 105),
        "instruments_pool": [
            "808 Bass", "Trap Hi-Hats", "Dark Synth", "Boom Bap Drums", "Funk Bass",
            "Scratch FX", "Horn Stabs", "Flute Melody", "Vocal Chops", "Soul Guitar",
        ],
        "use_cases": ["Street Fashion", "Sports", "Night Drive", "Hustle", "Breakdance", "Luxury"],
        "energy": (3, 5),
        "prompt_style": "hip-hop beat instrumental",
    },
    {
        "name": "Kids & Playful",
        "moods": ["Cute", "Fun", "Cheerful", "Magical", "Bouncy", "Whimsical"],
        "bpm": (100, 125),
        "instruments_pool": [
            "Xylophone", "Ukulele", "Toy Piano", "Glockenspiel", "Celesta",
            "Pizzicato Strings", "Claps", "Marimba", "Music Box", "Kazoo",
        ],
        "use_cases": ["Kids Content", "Unboxing", "Pets", "Birthday", "Learning", "Fantasy"],
        "energy": (2, 4),
        "prompt_style": "kids playful instrumental",
    },
    {
        "name": "Dark & Suspense",
        "moods": ["Tense", "Mysterious", "Eerie", "Ominous", "Creepy", "Paranoid"],
        "bpm": (60, 100),
        "instruments_pool": [
            "Dark Pad", "Reverse Cymbal", "Sub Bass", "Low Strings", "Sparse Piano",
            "Pipe Organ", "Glitch FX", "Metallic Hits", "Wind FX", "Whisper Choir",
        ],
        "use_cases": ["Horror", "Thriller", "Crime", "Mystery", "Dark Fantasy", "True Crime Podcast"],
        "energy": (1, 4),
        "prompt_style": "dark suspense instrumental",
    },
    {
        "name": "Jazz & Swing",
        "moods": ["Smooth", "Sophisticated", "Groovy", "Swinging", "Elegant", "Laid-back"],
        "bpm": (100, 140),
        "instruments_pool": [
            "Saxophone", "Upright Bass", "Brushed Drums", "Jazz Piano", "Trumpet",
            "Vibraphone", "Clarinet", "Ride Cymbal", "Walking Bass", "Guitar",
        ],
        "use_cases": ["Cafe", "Night Life", "Cocktail Party", "Restaurant", "Fashion", "Vintage"],
        "energy": (2, 4),
        "prompt_style": "jazz swing instrumental",
    },
    {
        "name": "Classical & Orchestral",
        "moods": ["Elegant", "Emotional", "Graceful", "Serene", "Majestic", "Tender"],
        "bpm": (60, 120),
        "instruments_pool": [
            "Strings", "Piano", "Woodwinds", "Harp", "Cello", "Violin",
            "Oboe", "French Horn", "Flute", "Timpani",
        ],
        "use_cases": ["Wedding", "Film Score", "Art Gallery", "Ballet", "Ceremony", "Fine Dining"],
        "energy": (1, 4),
        "prompt_style": "classical orchestral instrumental",
    },
    {
        "name": "Latin & Tropical",
        "moods": ["Festive", "Warm", "Danceable", "Passionate", "Vibrant", "Spicy"],
        "bpm": (95, 130),
        "instruments_pool": [
            "Bongos", "Trumpet", "Acoustic Guitar", "Congas", "Timbales",
            "Maracas", "Latin Bass", "Flute", "Claves", "Steel Drums",
        ],
        "use_cases": ["Beach Party", "Latin Dance", "Travel", "Summer", "Carnival", "Fiesta"],
        "energy": (3, 5),
        "prompt_style": "latin tropical instrumental",
    },
    {
        "name": "Ambient & Meditation",
        "moods": ["Peaceful", "Ethereal", "Spacious", "Transcendent", "Floating", "Still"],
        "bpm": (50, 80),
        "instruments_pool": [
            "Pad", "Singing Bowl", "Nature Sounds", "Drone", "Soft Bells",
            "Wind Chimes", "Reverb Piano", "Breath Texture", "Ocean Waves", "Rain Ambience",
        ],
        "use_cases": ["Meditation", "Yoga", "Sleep", "Mindfulness", "Spa", "Healing"],
        "energy": (1, 2),
        "prompt_style": "ambient meditation instrumental",
    },
    {
        "name": "Retro & Synthwave",
        "moods": ["Nostalgic", "Neon", "Dreamy", "Retro-futuristic", "Cool", "Electric"],
        "bpm": (100, 125),
        "instruments_pool": [
            "Retro Synth", "Drum Machine", "Bass", "Arpeggios", "Pad Synth",
            "Gated Reverb Snare", "Analog Lead", "FM Bass", "Vocoder", "Chorus Synth",
        ],
        "use_cases": ["80s Aesthetic", "Night Drive", "Retro Gaming", "Vaporwave", "Neon Art", "Cyberpunk"],
        "energy": (3, 4),
        "prompt_style": "retro synthwave instrumental",
    },
    {
        "name": "Funk & Soul",
        "moods": ["Groovy", "Warm", "Punchy", "Soulful", "Funky", "Smooth"],
        "bpm": (95, 115),
        "instruments_pool": [
            "Funk Guitar", "Bass", "Organ", "Clavinet", "Horns",
            "Wah Guitar", "Drums", "Tambourine", "Rhodes", "Trumpet",
        ],
        "use_cases": ["Dance", "Cooking Show", "Fashion", "Retro", "Party", "Street Performance"],
        "energy": (3, 5),
        "prompt_style": "funk soul instrumental",
    },
    {
        "name": "Reggae & Dub",
        "moods": ["Laid-back", "Sunny", "Tropical", "Chill", "Positive", "Groovy"],
        "bpm": (70, 95),
        "instruments_pool": [
            "Offbeat Guitar", "Bass", "Rimshot", "Organ", "Melodica",
            "Dub Delay FX", "Bongos", "Trombone", "Skank Guitar", "Echo Snare",
        ],
        "use_cases": ["Beach", "Island Life", "Surfing", "Barbecue", "Vacation", "Chill Content"],
        "energy": (2, 3),
        "prompt_style": "reggae dub instrumental",
    },
    {
        "name": "Country & Americana",
        "moods": ["Rustic", "Heartfelt", "Open", "Warm", "Honest", "Free"],
        "bpm": (90, 120),
        "instruments_pool": [
            "Pedal Steel", "Fiddle", "Acoustic Guitar", "Banjo", "Dobro",
            "Upright Bass", "Harmonica", "Drums", "Mandolin", "Slide Guitar",
        ],
        "use_cases": ["Country Life", "Road Trip", "Ranch", "Pickup Truck", "BBQ", "Sunset"],
        "energy": (2, 4),
        "prompt_style": "country Americana instrumental",
    },
    {
        "name": "World & Ethnic",
        "moods": ["Cultural", "Diverse", "Rich", "Exotic", "Mystical", "Tribal"],
        "bpm": (80, 120),
        "instruments_pool": [
            "Sitar", "Koto", "Djembe", "Flute", "Oud", "Kalimba",
            "Tabla", "Erhu", "Didgeridoo", "Pan Pipes",
        ],
        "use_cases": ["Travel", "Cultural Documentary", "World Cuisine", "Festival", "Heritage", "Dance"],
        "energy": (2, 4),
        "prompt_style": "world ethnic instrumental",
    },
    {
        "name": "Holiday & Seasonal",
        "moods": ["Festive", "Joyful", "Warm", "Cozy", "Magical", "Celebratory"],
        "bpm": (90, 120),
        "instruments_pool": [
            "Bells", "Strings", "Choir Pad", "Sleigh Bells", "Piano",
            "Harp", "Glockenspiel", "Celesta", "Warm Pad", "Trumpet",
        ],
        "use_cases": ["Christmas", "New Year", "Thanksgiving", "Valentine", "Halloween", "Spring Festival"],
        "energy": (2, 4),
        "prompt_style": "holiday seasonal instrumental",
    },
]

# ============================================================================
# Vocal categories (15 categories x 20 tracks = 300)
# ============================================================================
VOCAL_CATEGORIES = [
    {
        "name": "Pop (Female)",
        "voice_type": "Female",
        "voice_desc": "clear bright female vocals",
        "moods": ["Happy", "Catchy", "Bright", "Playful", "Uplifting", "Sweet"],
        "bpm": (100, 128),
        "instruments_pool": [
            "Piano", "Synth", "Drums", "Bass", "Claps", "Guitar",
            "Strings", "Brass Stabs", "Shaker", "Tambourine",
        ],
        "use_cases": ["Dance", "Lifestyle", "Party", "Morning Routine", "Shopping"],
        "energy": (3, 5),
        "prompt_style": "catchy pop, bright female vocals",
    },
    {
        "name": "Pop (Male)",
        "voice_type": "Male",
        "voice_desc": "clear bright male vocals",
        "moods": ["Happy", "Catchy", "Energetic", "Cool", "Uplifting", "Confident"],
        "bpm": (100, 128),
        "instruments_pool": [
            "Piano", "Synth", "Drums", "Bass", "Electric Guitar", "Claps",
            "Organ", "Trumpet", "Shaker", "Strings",
        ],
        "use_cases": ["Dance", "Sports", "Motivation", "Party", "Summer"],
        "energy": (3, 5),
        "prompt_style": "catchy pop, bright male vocals",
    },
    {
        "name": "R&B / Soul (Female)",
        "voice_type": "Female",
        "voice_desc": "soft sultry female vocals",
        "moods": ["Sultry", "Smooth", "Romantic", "Dreamy", "Tender", "Warm"],
        "bpm": (75, 100),
        "instruments_pool": [
            "Rhodes", "808 Bass", "Soft Snare", "Strings", "Jazz Piano",
            "Ambient Synth", "Finger Snaps", "Brushed Drums", "Guitar", "Pad",
        ],
        "use_cases": ["Night Aesthetic", "Fashion", "Romance", "Beauty", "Chill"],
        "energy": (2, 3),
        "prompt_style": "smooth R&B soul, sultry female vocals",
    },
    {
        "name": "R&B / Soul (Male)",
        "voice_type": "Male",
        "voice_desc": "deep soulful male vocals",
        "moods": ["Smooth", "Cool", "Soulful", "Romantic", "Mellow", "Deep"],
        "bpm": (75, 100),
        "instruments_pool": [
            "Rhodes", "Bass", "Brushed Drums", "Jazz Piano", "Guitar",
            "Strings", "Organ", "Soft Pad", "Finger Snaps", "Trumpet",
        ],
        "use_cases": ["Night Life", "Urban", "Romance", "Smooth Content", "City Vibes"],
        "energy": (2, 4),
        "prompt_style": "smooth R&B soul, deep male vocals",
    },
    {
        "name": "Rock (Male)",
        "voice_type": "Male",
        "voice_desc": "powerful raw male vocals",
        "moods": ["Energetic", "Rebellious", "Fierce", "Anthemic", "Gritty", "Bold"],
        "bpm": (110, 145),
        "instruments_pool": [
            "Electric Guitar", "Bass Guitar", "Power Drums", "Distortion",
            "Crash Cymbal", "Organ", "Riff Guitar", "Tom Drums", "Feedback", "Stomp",
        ],
        "use_cases": ["Sports", "Adventure", "Extreme Sports", "Motivation", "Road Trip"],
        "energy": (4, 5),
        "prompt_style": "energetic rock, powerful male vocals",
    },
    {
        "name": "Indie / Dream Pop (Female)",
        "voice_type": "Female",
        "voice_desc": "ethereal airy female vocals",
        "moods": ["Ethereal", "Dreamy", "Wistful", "Airy", "Melancholic", "Free"],
        "bpm": (85, 110),
        "instruments_pool": [
            "Reverb Guitar", "Synth Pad", "Soft Beat", "Electric Piano",
            "Ambient Synth", "Shimmering Strings", "Delay Guitar", "Bells", "Bass", "Tambourine",
        ],
        "use_cases": ["Art Film", "Night Sky", "Ocean", "Fashion", "Aesthetic"],
        "energy": (2, 3),
        "prompt_style": "indie dream pop, ethereal female vocals",
    },
    {
        "name": "Hip-Hop / Rap (Male)",
        "voice_type": "Male",
        "voice_desc": "confident rap male vocals",
        "moods": ["Confident", "Powerful", "Cool", "Aggressive", "Bold", "Swaggering"],
        "bpm": (80, 100),
        "instruments_pool": [
            "808 Bass", "Trap Hi-Hats", "Dark Synth", "Boom Bap Drums",
            "Horn Stabs", "Scratch FX", "Flute Melody", "Sub Bass", "Claps", "Snare",
        ],
        "use_cases": ["Street", "Motivation", "Hustle", "Sports", "Fashion"],
        "energy": (3, 5),
        "prompt_style": "hip-hop trap, confident male rap vocals",
    },
    {
        "name": "Ballad (Female)",
        "voice_type": "Female",
        "voice_desc": "emotional delicate female vocals",
        "moods": ["Emotional", "Tender", "Heartfelt", "Melancholic", "Touching", "Vulnerable"],
        "bpm": (65, 85),
        "instruments_pool": [
            "Piano", "Strings", "Soft Drums", "Cello", "Harp",
            "Acoustic Guitar", "Choir Pad", "Warm Pad", "Bells", "Flute",
        ],
        "use_cases": ["Emotional Story", "Wedding", "Romance", "Memorial", "Film"],
        "energy": (1, 3),
        "prompt_style": "emotional ballad, delicate female vocals",
    },
    {
        "name": "Ballad (Male)",
        "voice_type": "Male",
        "voice_desc": "emotional sincere male vocals",
        "moods": ["Emotional", "Sincere", "Heartfelt", "Warm", "Tender", "Soulful"],
        "bpm": (65, 85),
        "instruments_pool": [
            "Piano", "Strings", "Acoustic Guitar", "Soft Drums", "Cello",
            "Organ", "Warm Pad", "Bass", "Harmonica", "Violin",
        ],
        "use_cases": ["Emotional Story", "Romance", "Reflection", "Wedding", "Film"],
        "energy": (1, 3),
        "prompt_style": "emotional ballad, sincere male vocals",
    },
    {
        "name": "J-Pop / K-Pop (Female)",
        "voice_type": "Female",
        "voice_desc": "sweet cute female vocals",
        "moods": ["Sweet", "Nostalgic", "Cute", "Bright", "Dreamy", "Sparkly"],
        "bpm": (100, 130),
        "instruments_pool": [
            "Piano", "Strings", "Bells", "Synth", "Light Drums",
            "Glockenspiel", "Bass", "Electric Guitar", "Choir Pad", "Harp",
        ],
        "use_cases": ["Anime", "Japanese Aesthetic", "K-Beauty", "Idol", "Cute Content"],
        "energy": (3, 4),
        "prompt_style": "J-pop style, sweet cute female vocals",
    },
    {
        "name": "Folk / Acoustic (Male)",
        "voice_type": "Male",
        "voice_desc": "warm gentle male vocals",
        "moods": ["Warm", "Sincere", "Nostalgic", "Cozy", "Melancholic", "Free"],
        "bpm": (85, 110),
        "instruments_pool": [
            "Acoustic Guitar", "Harmonica", "Light Percussion", "Ukulele",
            "Banjo", "Mandolin", "Soft Drums", "Whistling", "Cello", "Piano",
        ],
        "use_cases": ["Road Trip", "Outdoor", "Coffee Shop", "Reflective", "Camping"],
        "energy": (2, 3),
        "prompt_style": "folk acoustic, warm male vocals",
    },
    {
        "name": "Electro Pop (Female)",
        "voice_type": "Female",
        "voice_desc": "powerful dynamic female vocals",
        "moods": ["Energetic", "Bold", "Electric", "Fierce", "Empowering", "Dazzling"],
        "bpm": (118, 135),
        "instruments_pool": [
            "Synth", "Bass Drop", "Electronic Drums", "Arpeggios", "Vocal Chops",
            "Pluck Synth", "808", "Hi-Hats", "Pad", "Filter Sweep",
        ],
        "use_cases": ["Club", "Party", "Dance", "Fashion Show", "Workout"],
        "energy": (4, 5),
        "prompt_style": "electro pop dance, powerful female vocals",
    },
    {
        "name": "Latin Pop (Female)",
        "voice_type": "Female",
        "voice_desc": "passionate warm female vocals",
        "moods": ["Passionate", "Warm", "Fiery", "Sensual", "Vibrant", "Joyful"],
        "bpm": (95, 120),
        "instruments_pool": [
            "Acoustic Guitar", "Bongos", "Trumpet", "Congas", "Bass",
            "Claves", "Piano", "Strings", "Timbales", "Maracas",
        ],
        "use_cases": ["Latin Dance", "Beach", "Summer", "Romance", "Fiesta"],
        "energy": (3, 5),
        "prompt_style": "latin pop, passionate female vocals",
    },
    {
        "name": "Country (Male)",
        "voice_type": "Male",
        "voice_desc": "warm rugged male vocals",
        "moods": ["Rustic", "Heartfelt", "Honest", "Free", "Warm", "Down-to-earth"],
        "bpm": (90, 115),
        "instruments_pool": [
            "Acoustic Guitar", "Pedal Steel", "Fiddle", "Drums", "Bass",
            "Banjo", "Harmonica", "Dobro", "Mandolin", "Stomp",
        ],
        "use_cases": ["Country Life", "Road Trip", "Ranch", "BBQ", "Pickup Truck"],
        "energy": (2, 4),
        "prompt_style": "country, warm male vocals",
    },
    {
        "name": "Duet (Female+Male)",
        "voice_type": "Duet (Female+Male)",
        "voice_desc": "female and male vocal duet harmonizing",
        "moods": ["Romantic", "Magical", "Tender", "Passionate", "Warm", "Uplifting"],
        "bpm": (80, 120),
        "instruments_pool": [
            "Piano", "Strings", "Soft Synth", "Acoustic Guitar", "Drums",
            "Cello", "Harp", "Organ", "Bells", "Bass",
        ],
        "use_cases": ["Romance", "Wedding", "Fantasy", "Love Story", "Anniversary"],
        "energy": (2, 4),
        "prompt_style": "romantic duet, female and male vocals harmonizing",
    },
]

# ============================================================================
# Title word pools (for programmatic title generation)
# ============================================================================
TITLE_ADJECTIVES = [
    "Golden", "Silver", "Electric", "Neon", "Midnight", "Crystal", "Velvet",
    "Crimson", "Silent", "Endless", "Cosmic", "Frozen", "Burning", "Dancing",
    "Wild", "Lost", "Hidden", "Rising", "Fading", "Spinning", "Glowing",
    "Shining", "Floating", "Falling", "Broken", "Perfect", "Gentle", "Fierce",
    "Bright", "Dark", "Sweet", "Bitter", "Soft", "Heavy", "Light", "Deep",
    "Warm", "Cool", "Sacred", "Ancient", "Modern", "Digital", "Analog",
    "Phantom", "Sapphire", "Amber", "Ivory", "Emerald", "Ruby", "Jade",
]

TITLE_NOUNS = [
    "Sky", "Night", "Dream", "Horizon", "Echo", "Storm", "River",
    "Fire", "Wind", "Wave", "Shadow", "Light", "Star", "Moon",
    "Sun", "Rain", "Snow", "Ocean", "Forest", "Mountain", "City",
    "Garden", "Desert", "Kingdom", "Road", "Bridge", "Tower", "Door",
    "Heart", "Soul", "Spirit", "Flame", "Pulse", "Glow", "Spark",
    "Chase", "Dance", "Flight", "Journey", "Voyage", "Quest", "Drift",
    "Bloom", "Breeze", "Whisper", "Thunder", "Daybreak", "Twilight", "Dawn",
]

# ============================================================================
# Lyric themes and templates (~50 themes)
# ============================================================================
LYRIC_THEMES = [
    {
        "theme": "love",
        "verses": [
            "Your eyes light up the midnight sky\nI hold you close and wonder why\nEvery heartbeat sings your name\nNothing here will be the same",
            "When you smile the world stands still\nA gentle warmth I always feel\nTwo hearts beating side by side\nIn your love I want to hide",
            "I found you in a crowded place\nTime stopped when I saw your face\nEvery word you say to me\nSets my restless spirit free",
            "Under stars we share a kiss\nMoments wrapped in tender bliss\nYour hand in mine feels just right\nLove is shining through the night",
        ],
        "choruses": [
            "Love is all we ever need\nPlanting every hopeful seed\nTogether we will find our way\nLoving you more every day",
            "Can you feel it in the air\nLove is flowing everywhere\nHold me close and don't let go\nThis is all I need to know",
            "Falling deeper into you\nEvery word and feeling true\nLove will carry us along\nYou and I where we belong",
        ],
    },
    {
        "theme": "night",
        "verses": [
            "City lights paint the dark sky gold\nStories that are left untold\nShadows dance on every wall\nI can hear the night time call",
            "Neon signs flicker and glow\nMidnight secrets start to flow\nWalking down an empty street\nBass is pounding through the beat",
            "Stars appear one by one\nThe day is gone the night's begun\nQuiet moments in the dark\nListening to a distant spark",
            "Moonlight pouring through the glass\nHours of silence slowly pass\nThe world sleeps but I'm awake\nNight time thoughts for my own sake",
        ],
        "choruses": [
            "Tonight the world is ours to keep\nDreaming wide awake not sleep\nUnder neon under stars\nWe are free from who we are",
            "In the midnight hour we shine\nEvery star is yours and mine\nDancing under purple sky\nLet the night go passing by",
            "When the night falls we come alive\nFeel the rhythm feel the vibe\nNothing matters but right now\nLet the darkness show us how",
        ],
    },
    {
        "theme": "summer",
        "verses": [
            "Bare feet on the burning sand\nIce cream melting in my hand\nWaves are crashing on the shore\nSummer days I'm living for",
            "Windows down and music loud\nSunshine breaking through the cloud\nSalty air and golden skin\nLet the summer days begin",
            "Barbecue smoke fills the air\nLaughter ringing everywhere\nFrisbee flying sunset glow\nNowhere else I'd rather go",
            "Palm trees swaying in the breeze\nSipping something cold with ease\nEvery hour feels so long\nSummer plays its sweetest song",
        ],
        "choruses": [
            "Summer never say goodbye\nEndless blue across the sky\nEvery day a brand new high\nSummer love will never die",
            "Oh this summer feeling right\nDancing underneath the light\nSoak it in before it's gone\nSummer keeps on moving on",
            "Living for the sunshine days\nLost inside a golden haze\nNothing but the open road\nSummer stories to be told",
        ],
    },
    {
        "theme": "rain",
        "verses": [
            "Raindrops tapping on the glass\nWatching as the grey clouds pass\nPuddles forming on the ground\nPeace is in the rainfall sound",
            "Umbrella opens colors bloom\nWashing away the afternoon\nPetrichor upon the breeze\nRainfall dancing through the trees",
            "Running through a sudden pour\nLaughing like we did before\nSoaking wet but feeling free\nRain brings out the best in me",
            "Thunder rolls across the sky\nLightning flashing way up high\nCurled up warm beside the fire\nListening as the rain climbs higher",
        ],
        "choruses": [
            "Let it rain let it pour\nWash away what came before\nEvery drop a fresh new start\nRain is healing for the heart",
            "Dancing in the pouring rain\nWashing off the hurt and pain\nLet the sky cry for us both\nUnder rain we find our growth",
            "Rain falls down like silver tears\nClearing out the cloudy fears\nAfter rain the sun will shine\nEverything will be just fine",
        ],
    },
    {
        "theme": "dream",
        "verses": [
            "Close my eyes and drift away\nTo a world where colors play\nFlying high above it all\nIn my dreams I'll never fall",
            "Castles float on candy clouds\nMusic plays for dreaming crowds\nNothing here can hold me down\nDreaming in my sleepy town",
            "Between the stars and morning light\nDreams unfold throughout the night\nEverything is possible\nIn this world invisible",
            "Whispers from a distant shore\nDreams of things I'm searching for\nClockwork turns but time stands still\nDreaming bends to my free will",
        ],
        "choruses": [
            "Dream on dream on through the night\nChasing every ray of light\nNothing here can hold us down\nDreamers rule this sleeping town",
            "In my dreams I fly so high\nTouching rainbows in the sky\nWake me up or let me stay\nDreaming takes the pain away",
            "Close your eyes and dream with me\nAnywhere we want to be\nDreams are wings that help us soar\nAlways reaching wanting more",
        ],
    },
    {
        "theme": "freedom",
        "verses": [
            "Break the chains and cut the rope\nClimbing on a brand new hope\nOpen road beneath my feet\nFreedom tastes so bittersweet",
            "No more walls no more fences\nLeaving all my old defenses\nWind is pushing at my back\nRunning down the open track",
            "Spread my arms and feel the air\nNothing left for me to care\nEvery step a brand new mile\nFreedom wears a crooked smile",
            "Left behind the noise and rush\nIn the silence there's no hush\nJust the sound of being free\nThis is who I'm meant to be",
        ],
        "choruses": [
            "Free at last free at last\nLeaving all the hurt in the past\nNothing stopping me today\nI was born to find my way",
            "Running wild and running free\nThis is where I want to be\nNo one tells me where to go\nFreedom is the only thing I know",
            "Break away and feel alive\nOpen road and open skies\nFreedom calls my name tonight\nEverything will be alright",
        ],
    },
    {
        "theme": "heartbreak",
        "verses": [
            "Empty room and silent phone\nNever thought I'd be alone\nPictures fading on the wall\nMemories of our last fall",
            "Your goodbye still echoes here\nHaunting words I didn't hear\nShould have held you closer then\nNow I'll never feel again",
            "Traces of you everywhere\nYour perfume still in the air\nHalf a cup of coffee cold\nStories that will go untold",
            "Broken glass on the kitchen floor\nFootsteps heading for the door\nPromises like paper thin\nCan't believe we gave up in the end",
        ],
        "choruses": [
            "Broken hearts don't break the same\nBurning out like dying flame\nI'll pick up the pieces slow\nLearning how to let you go",
            "Why did we fall apart\nYou took half of my heart\nNow I'm standing in the rain\nPutting myself back together again",
            "Was it all a beautiful lie\nTears are falling from my eyes\nBut I know I'll be okay\nHeartbreak fades another day",
        ],
    },
    {
        "theme": "adventure",
        "verses": [
            "Packed a bag and hit the road\nLeft behind the heavy load\nMap says north but I go west\nChasing what I love the best",
            "Mountain peaks and valley low\nPlaces only wanderers know\nCamping under open stars\nTracing light from passing cars",
            "Every border every line\nCrossed them all and I feel fine\nLanguages I cannot speak\nBut the world is not that deep",
            "Train is moving through the fog\nWriting pages in my log\nNew horizons every day\nAdventure leads I follow its way",
        ],
        "choruses": [
            "Adventure calls and I must go\nThrough the rain and through the snow\nEvery day a brand new place\nSmile upon my wandering face",
            "Take me somewhere I've never been\nShow me things I've never seen\nLife is short the world is wide\nAdventure is my faithful guide",
            "On this journey never ending\nEvery corner every bending\nLife's an adventure don't you see\nThe whole world is waiting for me",
        ],
    },
    {
        "theme": "dancing",
        "verses": [
            "Feel the rhythm in my bones\nMoving to electric tones\nFloor is shaking lights are bright\nDancing through the neon night",
            "Spin me once and spin me twice\nEvery move feels like paradise\nSweating glowing feeling free\nDancing is the best of me",
            "Beat drops and I lose control\nMusic playing in my soul\nHands up reaching for the sky\nTime flies when the tempo's high",
            "Left right left the groove is tight\nMoving bodies left and right\nEveryone becomes a friend\nDancing till the very end",
        ],
        "choruses": [
            "Dance dance dance the night away\nNothing left for me to say\nFeel the beat inside your chest\nDancing is what I do best",
            "Move your body feel the sound\nFeet are barely on the ground\nDance until the morning light\nEverything is gonna be alright",
            "We could dance forever more\nThis is what the night is for\nLet the music take the lead\nDancing is all that we need",
        ],
    },
    {
        "theme": "city_life",
        "verses": [
            "Sirens echo down the block\nCoffee shops around the clock\nSkyscrapers that touch the clouds\nSwallowed in the rushing crowds",
            "Subway rattles underground\nA million hearts a million sounds\nStreet performers play their song\nIn this city we belong",
            "Taxi yellow bright and bold\nStories bought and stories sold\nEvery corner something new\nCity life in every view",
            "Fire escapes and rooftop bars\nCloser to the moon and stars\nNeon buzzing through the haze\nLost inside the city maze",
        ],
        "choruses": [
            "City lights are calling me\nThis is where I'm meant to be\nMillion faces million dreams\nNothing's ever what it seems",
            "Living in the concrete wild\nRunning like a restless child\nThis city never goes to sleep\nPromises it cannot keep",
            "Every street a different song\nIn this city I belong\nBuildings rise and people fall\nBut the city holds us all",
        ],
    },
    {
        "theme": "motivation",
        "verses": [
            "Fell down seven stood up eight\nNever gonna accept my fate\nEvery scar a lesson learned\nEvery bridge I've ever burned",
            "They said I couldn't make it through\nBut I kept fighting like I do\nBlood and sweat and tears and pride\nNothing's gonna break my stride",
            "Started from the bottom low\nBut I had somewhere to go\nDiamond made from pressure deep\nPromises I'm gonna keep",
            "Alarm goes off I hit the floor\nEvery day I'm wanting more\nGrinding hard no shortcuts here\nVision getting crystal clear",
        ],
        "choruses": [
            "Rise up rise up hear me now\nI will make it I don't care how\nNothing stops a burning fire\nClimbing higher and higher",
            "I won't stop until I'm done\nI was built to chase the sun\nEvery doubt will fade away\nThis is gonna be my day",
            "Stronger than I was before\nKnocking down another door\nEvery step brings me closer\nI'm a fighter I'm a soldier",
        ],
    },
    {
        "theme": "ocean",
        "verses": [
            "Salty waves against the shore\nOcean deep and so much more\nTides that pull me out to sea\nBlue horizon calling me",
            "Seashells scattered on the sand\nWater reaching for my hand\nWhale song echoes far below\nSecrets only oceans know",
            "Sailing into sunset gold\nStories that the waves have told\nDolphins dancing by the bow\nLiving in the here and now",
            "Deep below the surface calm\nCoral gardens soft as balm\nFish of every shade and hue\nOcean painted aqua blue",
        ],
        "choruses": [
            "Ocean take me far away\nWhere the dolphins sing and play\nEndless blue as far as I can see\nThe ocean sets my spirit free",
            "Waves keep rolling to the shore\nAlways wanting something more\nOcean deep and ocean wide\nI will follow every tide",
            "Underneath the ocean sky\nWhere the seabirds learn to fly\nSalt and sun upon my face\nThe ocean is my happy place",
        ],
    },
    {
        "theme": "nostalgia",
        "verses": [
            "Old photographs on the shelf\nSmiling at my younger self\nPlayground swings and summer days\nLooking back through golden haze",
            "That old song is playing again\nReminds me of way back when\nInnocent and wild and free\nThe person that I used to be",
            "Grandma's house on Sunday noon\nHumming her favorite tune\nCookies baking fill the air\nSimpler times beyond compare",
            "Dusty records on the floor\nMemories behind every door\nYesterday feels far away\nBut in my heart it chose to stay",
        ],
        "choruses": [
            "Take me back to yesterday\nWhere the children used to play\nSimple days and simple nights\nChasing firefly lights",
            "Memories like faded gold\nStories waiting to be told\nI would give it all to see\nThe way things used to be",
            "Looking back with teary eyes\nWatching as the time just flies\nYesterday won't come again\nBut I'll hold it close until the end",
        ],
    },
    {
        "theme": "empowerment",
        "verses": [
            "Standing tall in my own skin\nBattle scars and crooked grin\nNo one else can write my story\nI define my own glory",
            "Mirror mirror on the wall\nI'm the bravest of them all\nEvery flaw a work of art\nStrength is beating in my heart",
            "Voices tried to pull me down\nBut I turned the world around\nCrown is sitting on my head\nQueen of every word I've said",
            "Walked through fire came out gold\nBolder than I've ever told\nNo permission no applause\nFighting for my own cause",
        ],
        "choruses": [
            "I am powerful I am strong\nI have known it all along\nNo one dims my shining light\nI was born to win this fight",
            "Watch me rise above the noise\nI have found my inner voice\nNothing breaks me nothing will\nStanding on my mountain still",
            "This is me and I'm enough\nMade of diamonds made of tough\nLet the whole world hear me say\nI'm unstoppable today",
        ],
    },
    {
        "theme": "spring",
        "verses": [
            "Cherry blossoms paint the air\nPetals floating everywhere\nBirds are singing morning songs\nWinter's gone where it belongs",
            "First green shoots push through the snow\nLife is starting fresh to grow\nSunlight warmer on my face\nSpring has found its gentle place",
            "Open windows morning dew\nEverything feels bright and new\nButtercups and daffodils\nSpring is climbing up the hills",
            "Bike ride down the flower lane\nAfter months of cold and rain\nEverything is waking up\nSpring pours joy inside my cup",
        ],
        "choruses": [
            "Spring is here the flowers bloom\nChasing away the winter gloom\nEvery petal every breeze\nSpring puts my heart at ease",
            "Oh the season starts anew\nGreen and pink and baby blue\nSpring reminds us every year\nBrighter days are finally here",
            "Dancing through the springtime rain\nFeeling young and free again\nBlossoms falling soft and light\nSpring makes everything feel right",
        ],
    },
    {
        "theme": "party",
        "verses": [
            "Speakers blasting through the wall\nDancing queens and kings stand tall\nGlitter falling from above\nTonight we celebrate with love",
            "Countdown starting five four three\nEverybody's feeling free\nDJ drops the beat so hard\nWe're the kings of the boulevard",
            "Red cups raised up to the sky\nWe're not asking reasons why\nLaughter echoes through the night\nHold on to this feeling tight",
            "Disco ball is spinning round\nShaking up the underground\nEvery stranger is a friend\nDon't want this night to ever end",
        ],
        "choruses": [
            "Party all night long\nSing along to every song\nHands up in the air\nLike we just don't care",
            "This is our night to be alive\nFeel the energy and thrive\nDance until the sunrise breaks\nParty for the party's sake",
            "We're on top of the world tonight\nEverything is feeling right\nTurn it up and let it go\nThis is our party and our show",
        ],
    },
    {
        "theme": "travel",
        "verses": [
            "Passport stamped another land\nForeign soil beneath my hand\nLanguages I cannot read\nBut a smile is all I need",
            "Train windows rushing by\nPainted fields and open sky\nEvery station something new\nChasing horizons through and through",
            "Market smells from far away\nColors bright in grand display\nSpices herbs and handmade art\nTravel fills my wandering heart",
            "Postcards sent from every town\nSun goes up and sun goes down\nDifferent beds but always home\nEverywhere I choose to roam",
        ],
        "choruses": [
            "Take me somewhere far away\nWhere the sun shines every day\nPassport ready bags are packed\nNever ever looking back",
            "Travel is a state of mind\nLeaving all the stress behind\nEvery road a story new\nThe world is waiting me and you",
            "Miles and miles of open road\nLightening every heavy load\nTravel sets my spirit free\nThis is how it's meant to be",
        ],
    },
    {
        "theme": "lonely",
        "verses": [
            "Table set for only one\nWatching through the window sun\nSilent rooms and empty halls\nTalking to the painted walls",
            "Scrolling through our photographs\nRemembering all the laughs\nNow the silence fills the space\nMissing your familiar face",
            "Walking home through streets alone\nCold wind cutting to the bone\nEveryone is paired tonight\nI'm a solo satellite",
            "Three AM the ceiling stares\nCounting all the empty chairs\nMusic plays but no one hears\nLonely nights and quiet tears",
        ],
        "choruses": [
            "Lonely but I'm still alive\nSomehow I will learn to thrive\nEmpty spaces teach me strength\nI can go to any length",
            "All alone but standing tall\nCatching pieces as they fall\nLonely hearts still beat the same\nBurning like a quiet flame",
            "Is anybody out there too\nFeeling lonely feeling blue\nMaybe we can find each other\nTwo lost souls like no other",
        ],
    },
    {
        "theme": "fire",
        "verses": [
            "Spark ignites inside my chest\nBurning hotter than the rest\nFlames are climbing reaching high\nSmoke signals across the sky",
            "Born from ashes born from heat\nEvery failure made complete\nPhoenix rising from the ground\nFire makes a roaring sound",
            "Candle burning in the dark\nEvery flame begins a spark\nWarmth that fills the coldest night\nFire turns the wrong to right",
            "Wildfire spreading through the field\nNothing here is going to yield\nPower surging through my veins\nFire breaking all the chains",
        ],
        "choruses": [
            "Set the world on fire tonight\nBurn so bright burn so bright\nNothing left but ash and gold\nFire stories to be told",
            "I'm on fire can you see\nBurning wild and burning free\nEvery spark a chance to rise\nFire dancing in my eyes",
            "Fire inside won't burn out\nThis is what I'm all about\nFlames are rising hear me roar\nI am fire nothing more",
        ],
    },
    {
        "theme": "sunshine",
        "verses": [
            "Morning rays through curtain white\nWaking up to golden light\nBirds outside my window sing\nSunshine makes me feel like a king",
            "Coffee warming in my hands\nSunshine painting golden bands\nEvery shadow fades away\nToday will be a perfect day",
            "Flowers turn to chase the sun\nA brand new day has just begun\nStepping out with nothing planned\nSunshine guides me by the hand",
            "Blue sky stretching overhead\nSunshine bouncing off the red\nRoof tops glowing afternoon\nWishing this won't end too soon",
        ],
        "choruses": [
            "Sunshine on my face today\nChasing all the clouds away\nGolden warm and oh so bright\nSunshine makes the world feel right",
            "Follow the sunshine follow the glow\nWherever it leads I'm ready to go\nBright as the morning warm as the noon\nSunshine I'll see you soon",
            "You're my sunshine after rain\nTaking away the hurt and pain\nEvery ray a brand new start\nSunshine living in my heart",
        ],
    },
    {
        "theme": "midnight",
        "verses": [
            "Clock strikes twelve the world goes still\nMidnight air gives me a thrill\nStreet lamps flicker orange glow\nWhere the midnight wanderers go",
            "After hours secrets bloom\nDancing in a darkened room\nMidnight turns the world around\nSilence is the sweetest sound",
            "Between today and yesterday\nMidnight takes the pain away\nStars align above my head\nThinking of the words unsaid",
            "Taxi cabs and closing bars\nCounting constellations stars\nMidnight owns a different soul\nDarkness making me feel whole",
        ],
        "choruses": [
            "Midnight calling out my name\nNothing here will be the same\nIn the dark I find my light\nLiving for the midnight night",
            "After midnight we are free\nYou and me and the city\nStars above and streets below\nMidnight steals the show",
            "When the clock strikes twelve I know\nThis is where I need to go\nMidnight magic in the air\nNothing else can compare",
        ],
    },
    {
        "theme": "nature",
        "verses": [
            "Rivers flowing soft and deep\nMountain giants fast asleep\nForest whispers ancient tales\nWind is singing through the vales",
            "Eagle soaring way up high\nPainted clouds across the sky\nDewdrops shining morning bright\nNature is a perfect sight",
            "Wildflowers growing free and wild\nNature smiling like a child\nEvery leaf a shade of green\nMost beautiful I've ever seen",
            "Thunderstorm across the plain\nNature washing off the stain\nRainbow arching through the grey\nNature finds a brighter way",
        ],
        "choruses": [
            "Nature holds us in her arms\nKeeping us from worldly harms\nListen to the forest song\nIn nature we all belong",
            "Back to nature back to earth\nRemembering what life is worth\nBreathing deep the mountain air\nNature's beauty everywhere",
            "Green and gold and ocean blue\nNature paints a perfect view\nSlow down listen can you hear\nMother nature whispering near",
        ],
    },
    {
        "theme": "hope",
        "verses": [
            "Darkest hour before the dawn\nHolding on when hope seems gone\nA tiny light across the way\nPromising a better day",
            "Seeds beneath the frozen ground\nWaiting patiently to be found\nEven in the coldest night\nHope will always find the light",
            "Letters never sent or read\nWords of hope inside my head\nOne day everything will change\nNothing is beyond our range",
            "Rainbow hiding in the storm\nKeeping weary hearts so warm\nHope is patient hope is kind\nPeace of heart and peace of mind",
        ],
        "choruses": [
            "Hope will carry us through the night\nHold on tight to every light\nAfter rain comes sunshine bright\nHope will make it alright",
            "I believe in brighter days\nWalking through the morning haze\nHope is singing can you hear\nBetter days are almost here",
            "Never give up never fall\nHope is standing ten feet tall\nEven when the world says no\nHope says yes and helps us grow",
        ],
    },
    {
        "theme": "confidence",
        "verses": [
            "Walking in with head held high\nNever gonna wonder why\nEvery step I take is mine\nFeeling good and feeling fine",
            "Mirror says I look the part\nConfidence inside my heart\nCrown is sitting on my head\nI believe in every word I've said",
            "Haters talk but I don't hear\nConfidence removes the fear\nBuilt myself from ground to sky\nWatch me as I'm passing by",
            "Suit pressed shoes are shining bright\nReady for the spotlight light\nNothing shakes me nothing can\nI'm the one with the master plan",
        ],
        "choruses": [
            "Confidence is my middle name\nPlaying every winning game\nWatch me walk and watch me shine\nThis whole world is going to be mine",
            "I believe in who I am\nStronger than they understand\nConfidence is all I need\nWatch me take the lead",
            "Nothing stops me nothing will\nConfidence and iron will\nBorn to win and born to rise\nSee the fire in my eyes",
        ],
    },
    {
        "theme": "galaxy",
        "verses": [
            "Stardust running through my veins\nFloating past the astral planes\nPlanets spinning round and round\nIn the cosmos I am found",
            "Nebula of purple light\nWormholes opening in the night\nSpaceship cruising past the moon\nWe'll be landing very soon",
            "Milky Way a river bright\nConstellations out of sight\nBlack holes pulling time apart\nGalaxy inside my heart",
            "Alien skies of orange hue\nTwo suns rising into view\nGravity can't hold me down\nFloating without any sound",
        ],
        "choruses": [
            "Lost in the galaxy tonight\nStars are shining oh so bright\nFloating through the endless space\nEvery planet every place",
            "Galaxy of dreams unfold\nStories that the stars have told\nWe are children of the light\nGalaxy shine bright tonight",
            "Take me to the stars above\nFloating on a wave of love\nGalaxy of you and me\nInfinite as we can be",
        ],
    },
    {
        "theme": "autumn",
        "verses": [
            "Leaves are falling red and gold\nAutumn stories being told\nCrisp air bites my rosy cheeks\nNature plays a game of seek",
            "Pumpkin spice and cozy socks\nWalking through the colored blocks\nBonfire smoke curls to the sky\nAutumn days just passing by",
            "Harvest moon is shining full\nScarecrows standing dutiful\nApple cider in my cup\nAutumn fills my spirit up",
            "Sweater weather finally here\nMy favorite season of the year\nMisty mornings golden haze\nAutumn and its golden days",
        ],
        "choruses": [
            "Autumn leaves are falling down\nCovering the sleeping ground\nGold and red a painted scene\nMost beautiful I've ever seen",
            "Oh autumn you're my favorite song\nColoring the days so long\nEvery leaf a gentle sign\nAutumn you are simply divine",
            "Catch a leaf and make a wish\nAutumn serves my favorite dish\nCozy days and cooler nights\nAutumn wraps me up so tight",
        ],
    },
    {
        "theme": "hustle",
        "verses": [
            "Five AM the alarm goes off\nNo time for taking days off\nGrinding hard and stacking up\nCoffee filling up my cup",
            "Keyboard clicking through the night\nChasing goals with all my might\nEvery no just fuels my drive\nHustle keeps the dream alive",
            "Started broke without a dime\nEvery penny every time\nBuilding empires brick by brick\nHustle makes the difference stick",
            "Meetings calls and late night grind\nLeaving doubt and fear behind\nSuccess is earned not handed free\nHustle is the recipe",
        ],
        "choruses": [
            "Hustle hard and never stop\nClimbing all the way to the top\nEvery day I'm getting closer\nGame face on like a soldier",
            "Rise and grind that's my motto\nWinning big not playing lotto\nHustle flowing through my veins\nVictory outweighs the pains",
            "Working while they're sleeping tight\nBurning oil through the night\nHustle is my way of life\nCutting through like a knife",
        ],
    },
    {
        "theme": "winter",
        "verses": [
            "Snowflakes falling soft and white\nBlanketing the world in light\nFrozen breath and rosy nose\nWinter's magic never slows",
            "Icicles on window panes\nFrost is painting crystal lanes\nChildren building snowmen tall\nWinter is the best of all",
            "Hot cocoa by the fire warm\nSafe inside from winter's storm\nBlankets wrapped around us tight\nCandles flickering soft light",
            "Skating on the frozen lake\nEvery step a chance to take\nWinter stars shine crystal clear\nThe most magical time of year",
        ],
        "choruses": [
            "Winter wonderland so white\nSparkle in the morning light\nSnow is falling all around\nPeace is in the winter sound",
            "Let it snow let it fall\nWinter is the best of all\nWrapped up warm from head to toe\nDancing in the falling snow",
            "Winter nights and firelight\nEverything just feels so right\nFrozen world so pure and clean\nWinter paints the prettiest scene",
        ],
    },
    {
        "theme": "friendship",
        "verses": [
            "Side by side through thick and thin\nThat's where every story begins\nLaughing till our stomachs ache\nFriends forever no mistake",
            "Late night talks and secret shared\nSomeone who has always cared\nThrough the tears through the joy\nFriendship nothing can destroy",
            "Remember when we ran so fast\nMaking memories meant to last\nEvery high and every low\nTogether watch us grow",
            "Distance doesn't change a thing\nFriendship has no limits bring\nOne phone call and we're back there\nFriends who truly really care",
        ],
        "choruses": [
            "Friends forever you and me\nEverything we're meant to be\nThrough the storms and sunny days\nFriendship always finds a way",
            "We ride together we ride strong\nFriends since forever all along\nNothing breaks this bond we share\nAlways knowing you'll be there",
            "Raise a glass to friends tonight\nEverything will be alright\nAs long as we are side by side\nFriendship is our greatest pride",
        ],
    },
    {
        "theme": "moonlight",
        "verses": [
            "Silver moonlight on the lake\nEverything is still awake\nShadows playing in the glow\nMoonlight puts on quite a show",
            "Crescent moon above the trees\nGentle whisper of the breeze\nMoonlit paths through garden rows\nWhere the midnight flower grows",
            "Full moon rising big and bright\nOwls are calling in the night\nEverything looks silver blue\nMoonlight painting me and you",
            "Dancing in the lunar glow\nFootsteps soft upon the snow\nMoonlight catches every tear\nMaking all the shadows disappear",
        ],
        "choruses": [
            "Moonlight shining down on me\nBeautiful and wild and free\nSilver light across the land\nMoonlight help me understand",
            "Under moonlight we are one\nDancing till the night is done\nSilver rivers in the sky\nMoonlight never says goodbye",
            "Moonlight take me far away\nWhere the dreamers like to stay\nSilver magic in the air\nMoonlight moonlight everywhere",
        ],
    },
    {
        "theme": "gratitude",
        "verses": [
            "Thank you for the morning sun\nThank you for the battles won\nEvery breath a gift so sweet\nGratitude makes life complete",
            "Simple things like morning dew\nSmiles from people that I knew\nCoffee warm and bread that's fresh\nGrateful for the very best",
            "Hard times taught me how to see\nAll the good surrounding me\nEvery lesson every scar\nI'm grateful for just who we are",
            "Holding hands around the table\nGrateful kind and always able\nFamily friends and love so deep\nBlessings that I'll always keep",
        ],
        "choruses": [
            "Grateful for this life I lead\nEvery blessing every deed\nThank you for the sun and rain\nGrateful even for the pain",
            "I am thankful every day\nFor the love that comes my way\nGratitude inside my heart\nA beautiful place to start",
            "Count your blessings one by one\nGrateful for the rising sun\nLife is short but love is long\nGratitude my daily song",
        ],
    },
    {
        "theme": "rebirth",
        "verses": [
            "From the ashes something new\nBurning bright in every hue\nYesterday has come and gone\nA brand new chapter moving on",
            "Cocoon is breaking open wide\nButterfly emerging pride\nEvery ending starts again\nRebirth washing off the pain",
            "Old skin shedding like the snake\nEvery step a risk to take\nWho I was is not who I'll be\nRebirth has finally set me free",
            "Flowers pushing through the stone\nStrength in every seed that's sown\nDarkest night will meet the dawn\nRebirth carries us along",
        ],
        "choruses": [
            "Born again a brand new me\nStronger than I used to be\nRising from the ground below\nWatch me blossom watch me grow",
            "This is my rebirth today\nWashing all the past away\nPhoenix fire in my chest\nReborn and feeling blessed",
            "Rebirth is calling here I come\nBecoming who I will become\nEvery scar a story told\nReborn in silver and in gold",
        ],
    },
    {
        "theme": "road",
        "verses": [
            "Asphalt stretching mile on mile\nDriving with a crooked smile\nRadio plays our favorite song\nSinging loud and singing wrong",
            "Gas station coffee for the road\nLeaving every heavy load\nHighway signs in neon green\nChasing places in between",
            "Winding roads through mountain pass\nLooking through the windshield glass\nEvery turn a new surprise\nOpen road and open skies",
            "Night driving headlights cutting through\nReflectors shining red and blue\nThe road ahead is dark and long\nBut the journey makes me strong",
        ],
        "choruses": [
            "Hit the road and don't look back\nLife is more than staying on track\nEvery mile a memory made\nOn this road that never fades",
            "Road trip sing along with me\nWindows down and running free\nDestination doesn't matter\nIt's the journey that's the chapter",
            "Open road just you and me\nDriving toward infinity\nEvery exit every sign\nThis road trip feeling oh so fine",
        ],
    },
    {
        "theme": "magic",
        "verses": [
            "Wand in hand and words to say\nMagic turns the night to day\nSparkles floating in the air\nEnchantment lingers everywhere",
            "Potion brewing colors swirl\nMagic changes all the world\nBooks of spells and ancient lore\nUnlocking every secret door",
            "Invisible but I can feel\nMagic making everything real\nStars aligning just for me\nMagic sets my spirit free",
            "Mirror glowing crystal ball\nMagic answers every call\nWhisper softly make a wish\nMagic grants your every wish",
        ],
        "choruses": [
            "Magic in the air tonight\nEverything is shining bright\nClose your eyes and make a wish\nMagic serves the sweetest dish",
            "Believe in magic and you'll see\nAnything that you want to be\nSparkle shimmer shine and glow\nMagic helps your spirit grow",
            "Abracadabra hocus pocus\nMagic helps us keep our focus\nWonderland is just a step\nMagic is the best thing yet",
        ],
    },
    {
        "theme": "sunset",
        "verses": [
            "Orange pink and purple sky\nSun is waving us goodbye\nSilhouettes against the light\nDay is fading into night",
            "Sitting on the rooftop high\nWatching colors paint the sky\nEvery sunset different art\nNature's beauty breaks my heart",
            "Beach at dusk the waves go still\nSunset casting golden thrill\nSand between my tired toes\nDay is coming to a close",
            "Two glasses raised against the glow\nSunset burning soft and slow\nMoments that we'll never forget\nGolden hour and sunset",
        ],
        "choruses": [
            "Sunset painting the sky for me\nMost beautiful thing I'll ever see\nGold and red before the night\nSunset hold me tight",
            "Watch the sunset fade away\nPromising another day\nColors bleeding through the sky\nSunset saying soft goodbye",
            "Every sunset is a gift\nGiving my tired heart a lift\nTomorrow brings a brand new dawn\nBut tonight the sunset's song plays on",
        ],
    },
    {
        "theme": "memories",
        "verses": [
            "Photographs inside a box\nTicking of the vintage clocks\nMoments captured long ago\nFaces from a picture show",
            "Your laughter echoes in my mind\nA treasured gift I'll always find\nEvery place we used to go\nMemories in a golden glow",
            "Childhood home is still the same\nWritten in the window frame\nEvery scratch and every mark\nMemories inside the dark",
            "Songs that take me back in time\nEvery melody every rhyme\nClosing eyes I'm there again\nMemories of way back when",
        ],
        "choruses": [
            "Memories are all I keep\nSafe inside where feelings sleep\nYesterday will always stay\nMemories won't fade away",
            "Remember when the world was small\nWe had dreams of having it all\nMemories like golden thread\nWeaving through the life we've led",
            "Hold on to the memories tight\nThey will keep you warm at night\nEven when the world moves on\nMemories will carry on",
        ],
    },
    {
        "theme": "dawn",
        "verses": [
            "First light breaking through the grey\nA brand new start a brand new day\nBirds awaken one by one\nSinging to the rising sun",
            "Mist is lifting from the lake\nAll the world begins to wake\nDewdrops sparkling diamond bright\nDawn erasing all the night",
            "Coffee steam and morning news\nPainted sky in orange hues\nSilence breaks with city sound\nDawn has come and we are found",
            "Stretching arms to greet the day\nYesterday has gone away\nEvery dawn a chance to start\nFresh beginnings for the heart",
        ],
        "choruses": [
            "Dawn is breaking hear the call\nNew beginnings for us all\nYesterday is history\nDawn reveals the mystery",
            "Every dawn a brand new page\nWriting on life's empty stage\nGolden light will lead the way\nWelcome to a brand new day",
            "Dawn reminds us we're alive\nAnother day another drive\nSun is rising watch it glow\nDawn is putting on a show",
        ],
    },
    {
        "theme": "storm",
        "verses": [
            "Thunder rolling through the clouds\nLightning cracking screaming loud\nWind is howling bending trees\nStorm is bringing me to my knees",
            "Dark clouds gathering above\nTesting everything I love\nRain is pounding on the roof\nStorm is showing me the truth",
            "Waves are crashing wild and free\nStorm is raging out at sea\nShip is rocking side to side\nHolding on with all my pride",
            "Sirens wailing through the night\nFlashing red and flashing white\nStorm is testing what I'm made of\nStanding strong with heart of love",
        ],
        "choruses": [
            "Through the storm I'll find my way\nSunshine comes another day\nEvery storm will pass I know\nAfter rain the flowers grow",
            "Storm can rage but I won't break\nBending but not gonna shake\nI have weathered worse before\nStorm can't touch me anymore",
            "Dancing in the eye of the storm\nKeeping my heart safe and warm\nThunder can't drown out my voice\nIn the storm I make my choice",
        ],
    },
    {
        "theme": "wonder",
        "verses": [
            "Look up at the endless sky\nWonder fills my curious eye\nHow do birds know where to fly\nWonder never asking why",
            "Snowflake patterns one of a kind\nWonders of the human mind\nEvery sunrise every star\nWonder at how small we are",
            "Child's eyes seeing for the first\nEvery moment like a burst\nMagic hiding everywhere\nWonder floating through the air",
            "Ocean deep and mountain tall\nWonder at the world so small\nEvery creature every cell\nWonder has a tale to tell",
        ],
        "choruses": [
            "Wonder wonder everywhere\nMagic hiding in plain air\nOpen up your eyes and see\nWonder lives inside of me",
            "I wonder about everything\nWhat tomorrow's gonna bring\nEvery question leads me higher\nWonder feeds my heart's desire",
            "Never lose the sense of wonder\nLightning hiding in the thunder\nWorld is full of mysteries\nWonder riding on the breeze",
        ],
    },
    {
        "theme": "stars",
        "verses": [
            "Looking up at midnight clear\nConstellations drawing near\nEvery star a sun so bright\nBurning through the endless night",
            "Shooting star across the black\nMake a wish no turning back\nMillions of them sparkling high\nDiamonds scattered in the sky",
            "Lying on the rooftop cold\nStars above a sight to behold\nConnecting dots of ancient light\nStargazing through the night",
            "Navigation by the stars\nSailors chasing near and far\nPolaris pointing always north\nStars have guided us back and forth",
        ],
        "choruses": [
            "Stars above are shining down\nLighting up this sleepy town\nMake a wish upon the light\nStars will guide you through the night",
            "We are all made of stars\nDiamond hearts and golden scars\nShining bright in darkest night\nWe are stars burning bright",
            "Look up at the starry sky\nNever stop and wonder why\nEvery star a distant dream\nBrighter than they ever seem",
        ],
    },
    {
        "theme": "youth",
        "verses": [
            "Running barefoot through the grass\nWishing moments wouldn't pass\nScraping knees and climbing trees\nYouth was doing what we please",
            "Ice cream dripping down my hand\nBuilding castles in the sand\nBicycle without the brakes\nYouth was making big mistakes",
            "School bell ringing end of day\nEvery minute time to play\nHiding seeking chasing round\nYouth was every little sound",
            "First crush and a nervous heart\nDoodling notes as works of art\nPassing secrets in the hall\nYouth was having it all",
        ],
        "choruses": [
            "Youth is golden youth is wild\nInside us lives that little child\nHold on tight and don't let go\nYouth reminds us how to glow",
            "Young and reckless young and free\nThis is who we're meant to be\nYouth is fleeting but it stays\nInside us for all our days",
            "Remember when we felt so young\nEvery song that we have sung\nYouth may pass but never dies\nLiving on behind our eyes",
        ],
    },
    {
        "theme": "flowers",
        "verses": [
            "Rose petals on the morning dew\nEvery color every hue\nGarden blooming row by row\nWatch the flowers start to grow",
            "Sunflower turning to the light\nStanding tall and holding tight\nDaisy chains around my wrist\nEvery flower has been kissed",
            "Lavender fields purple haze\nLost inside a floral maze\nSweet perfume upon the breeze\nFlowers swaying with such ease",
            "Tulips standing red and proud\nRising up above the crowd\nEvery bloom a work of art\nFlowers always warm my heart",
        ],
        "choruses": [
            "Flowers bloom where love is sown\nSeeds of kindness we have grown\nEvery petal every stem\nFlowers are the earth's best gem",
            "Like a flower I will bloom\nEven in the darkest room\nReaching for the golden sun\nBlooming bright for everyone",
            "Garden of a thousand flowers\nPassing away the peaceful hours\nBeauty growing from the ground\nFlowers make the sweetest sound",
        ],
    },
    {
        "theme": "home",
        "verses": [
            "Front door opens arms spread wide\nEverything I need's inside\nSmell of dinner fills the air\nHome is knowing someone's there",
            "Creaky stairs and painted walls\nFamily pictures in the halls\nEvery room a memory\nHome is where I'm meant to be",
            "Kitchen table worn with years\nShared with laughter shared with tears\nRocking chair on the front porch\nHome is where I light my torch",
            "Far away but thinking clear\nHome is always oh so near\nEvery road leads back to you\nHome with a familiar view",
        ],
        "choruses": [
            "Home is where the heart will stay\nNo matter how far I go away\nEvery road will bring me back\nHome keeps my life on track",
            "Take me home where I belong\nWhere the love is always strong\nFour walls and a roof above\nHome is built with endless love",
            "Nothing feels like coming home\nAfter everywhere I've roamed\nDoor swings open light shines through\nHome I've been missing you",
        ],
    },
    {
        "theme": "sky",
        "verses": [
            "Endless blue from east to west\nThe sky puts my mind to rest\nClouds like cotton floating high\nDreaming as the world goes by",
            "Painted sky at dawn and dusk\nAmber gold and evening musk\nEvery color nature knows\nThe sky puts on a daily show",
            "Airplane trails like silver lines\nWriting messages and signs\nBirds are soaring way up there\nFlying free without a care",
            "Grey sky crying silver rain\nWashing clean the dusty lane\nStorm clouds rolling dark and deep\nSecrets that the sky will keep",
        ],
        "choruses": [
            "Look up at the open sky\nRemind yourself that you can fly\nNo ceiling nothing holding down\nThe sky is where our dreams are found",
            "Sky so wide and sky so blue\nBig enough for me and you\nEvery cloud will drift away\nBlue sky is here to stay",
            "Underneath this open sky\nI spread my wings and learn to fly\nNothing but the air and light\nSky makes everything feel right",
        ],
    },
]

# ============================================================================
# Use-case / title noun pools per BGM category style
# ============================================================================
USE_CASE_NOUNS = [
    "Vlog", "Montage", "Intro", "Outro", "Background", "Backdrop",
    "Underscore", "Theme", "Score", "Groove", "Beat", "Vibes",
]


# ============================================================================
# Helper functions
# ============================================================================
def pick(lst, n=1):
    """Pick n unique random items from a list."""
    return random.sample(lst, min(n, len(lst)))


def rand_bpm(bpm_range):
    return random.randint(bpm_range[0], bpm_range[1])


def rand_energy(energy_range):
    return random.randint(energy_range[0], energy_range[1])


def rand_duration():
    """Random duration between 90 and 120 seconds."""
    return random.randint(90, 120)


def generate_title(category_name, index, used_titles):
    """Generate a unique title combining adjective + noun."""
    for _ in range(200):
        adj = random.choice(TITLE_ADJECTIVES)
        noun = random.choice(TITLE_NOUNS)
        title = f"{adj} {noun}"
        if title not in used_titles:
            used_titles.add(title)
            return title
    # Fallback: use category + index
    fallback = f"{category_name} {index + 1}"
    used_titles.add(fallback)
    return fallback


def build_prompt(style, mood_pair, instruments, bpm):
    """Build a generation prompt string."""
    inst_str = ", ".join(instruments)
    mood_str = " ".join(mood_pair).lower()
    return f"{mood_str} {style}, {inst_str}, {bpm} BPM"


def build_vocal_prompt(style, mood_pair, instruments, bpm):
    """Build a vocal generation prompt string."""
    inst_str = ", ".join(instruments)
    mood_str = " ".join(mood_pair).lower()
    return f"{mood_str} {style}, {inst_str}, {bpm} BPM"


def generate_lyrics(theme_data):
    """Generate lyrics by picking one verse and one chorus from a theme."""
    verse = random.choice(theme_data["verses"])
    chorus = random.choice(theme_data["choruses"])
    return f"[verse]\n{verse}\n\n[chorus]\n{chorus}"


# ============================================================================
# Main build logic
# ============================================================================
def build_tracks():
    tracks = []
    used_titles = set()
    track_counter = 1  # BGM_0001, BGM_0002, ...

    # --- 700 Instrumental BGM tracks (35 per category) ---
    for cat in BGM_CATEGORIES:
        for i in range(35):
            title = generate_title(cat["name"], i, used_titles)
            bpm = rand_bpm(cat["bpm"])
            energy = rand_energy(cat["energy"])
            duration = rand_duration()
            moods = pick(cat["moods"], 2)
            instruments = pick(cat["instruments_pool"], random.randint(3, 5))
            use_case = random.choice(cat["use_cases"])

            prompt = build_prompt(cat["prompt_style"], moods, instruments, bpm)

            track = {
                "track_id": f"BGM_{track_counter:04d}",
                "title": title,
                "category": cat["name"],
                "mood": ", ".join(moods),
                "instruments": ", ".join(instruments),
                "use_case": use_case,
                "bpm": bpm,
                "energy_level": energy,
                "duration": duration,
                "instrumental": True,
                "prompt": prompt,
            }
            tracks.append(track)
            track_counter += 1

    # --- 300 Vocal tracks ---
    # Target split: Female 60% (180), Male 30% (90), Duet 10% (30)
    # Female categories (7): 180/7 ≈ 26 each, adjust to total 180
    # Male categories (7): 90/7 ≈ 13 each, adjust to total 90
    # Duet (1): 30
    vocal_counts = {}
    female_cats = [c["name"] for c in VOCAL_CATEGORIES if c["voice_type"] == "Female"]
    male_cats = [c["name"] for c in VOCAL_CATEGORIES if c["voice_type"] == "Male"]
    duet_cats = [c["name"] for c in VOCAL_CATEGORIES if c["voice_type"] == "Duet (Female+Male)"]

    # Distribute female: 7 cats, 180 total → 25 each + 5 extra
    base_f = 180 // len(female_cats)  # 25
    extra_f = 180 - base_f * len(female_cats)  # 5
    for idx, name in enumerate(female_cats):
        vocal_counts[name] = base_f + (1 if idx < extra_f else 0)

    # Distribute male: 7 cats, 90 total → 12 each + 6 extra
    base_m = 90 // len(male_cats)  # 12
    extra_m = 90 - base_m * len(male_cats)  # 6
    for idx, name in enumerate(male_cats):
        vocal_counts[name] = base_m + (1 if idx < extra_m else 0)

    # Duet: 30
    for name in duet_cats:
        vocal_counts[name] = 30

    themes = list(LYRIC_THEMES)  # copy
    for cat in VOCAL_CATEGORIES:
        count = vocal_counts[cat["name"]]
        for i in range(count):
            title = generate_title(cat["name"], i, used_titles)
            bpm = rand_bpm(cat["bpm"])
            energy = rand_energy(cat["energy"])
            duration = rand_duration()
            moods = pick(cat["moods"], 2)
            instruments = pick(cat["instruments_pool"], random.randint(3, 5))
            use_case = random.choice(cat["use_cases"])

            prompt = build_vocal_prompt(cat["prompt_style"], moods, instruments, bpm)

            # Pick a random lyric theme and generate lyrics
            theme_data = random.choice(themes)
            lyrics = generate_lyrics(theme_data)

            track = {
                "track_id": f"BGM_{track_counter:04d}",
                "title": title,
                "category": cat["name"],
                "mood": ", ".join(moods),
                "instruments": ", ".join(instruments),
                "use_case": use_case,
                "bpm": bpm,
                "energy_level": energy,
                "duration": duration,
                "instrumental": False,
                "voice_type": cat["voice_type"],
                "voice_desc": cat["voice_desc"],
                "prompt": prompt,
                "lyrics": lyrics,
            }
            tracks.append(track)
            track_counter += 1

    return tracks


def print_stats(tracks):
    """Print category breakdown."""
    from collections import Counter
    cats = Counter(t["category"] for t in tracks)
    instrumental = sum(1 for t in tracks if t.get("instrumental", True))
    vocal = len(tracks) - instrumental

    print(f"Total tracks: {len(tracks)}")
    print(f"  Instrumental: {instrumental}")
    print(f"  Vocal: {vocal}")
    print()

    if vocal > 0:
        voices = Counter(t.get("voice_type", "N/A") for t in tracks if not t.get("instrumental", True))
        print("Voice breakdown:")
        for v, c in voices.most_common():
            print(f"  {v}: {c} ({100*c/vocal:.0f}%)")
        print()

    print("Category breakdown:")
    for cat, count in sorted(cats.items(), key=lambda x: -x[1]):
        print(f"  {cat}: {count}")

    durations = [t["duration"] for t in tracks]
    print(f"\nDuration range: {min(durations)}-{max(durations)}s")
    print(f"Total duration: {sum(durations)/3600:.1f} hours")


def main():
    parser = argparse.ArgumentParser(description="Build 1000 track metadata")
    parser.add_argument("--out", type=str, default=str(OUTPUT_FILE),
                        help="Output JSON file path")
    parser.add_argument("--stats", action="store_true",
                        help="Print stats only, don't write file")
    parser.add_argument("--seed", type=int, default=42,
                        help="Random seed (default: 42)")
    args = parser.parse_args()

    random.seed(args.seed)

    tracks = build_tracks()

    if args.stats:
        print_stats(tracks)
        return

    out_path = Path(args.out)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(tracks, f, ensure_ascii=False, indent=2)

    print(f"Written {len(tracks)} tracks to {out_path}")
    print()
    print_stats(tracks)


if __name__ == "__main__":
    main()
