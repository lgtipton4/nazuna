# This file holds various constants used in the program
# Variables marked with #UNIQUE# will be unique to your setup and NEED to be changed or the program will not work correctly.

# CORE SECTION: All constants in this section are necessary

# Microphone/Speaker device indices
# Use utils/listAudioDevices.py to find the correct device ID
#UNIQUE#
INPUT_DEVICE_INDEX = 1
OUTPUT_DEVICE_INDEX = 6

# How many seconds to wait before prompting AI
PATIENCE = 60

# URL of LLM API Endpoint
# LLM_ENDPOINT = ""
LLM_ENDPOINT = "http://127.0.0.1:5000"

# Twitch chat messages above this length will be ignored
TWITCH_MAX_MESSAGE_LENGTH = 300

# Twitch channel for bot to join
#UNIQUE#
TWITCH_CHANNEL = "Solarsunrise1"

# Voice reference file for TTS (changed to Kokoro)
#UNIQUE#
# VOICE_REFERENCE = "neuro.wav"

# MULTIMODAL SPECIFIC SECTION: Not needed when not using multimodal capabilities

MULTIMODAL_ENDPOINT = ""

MULTIMODAL_MODEL = "openbmb/MiniCPM-Llama3-V-2_5-int4"

MULTIMODAL_CONTEXT_SIZE = 1000 #8192 # Trying out 1000 tokens to limit short term memory

# This is the multimodal strategy (when to use multimodal/text only llm) that the program will start with.
# Runtime changes will not be saved here.
# Valid values are: "always", "never"
MULTIMODAL_STRATEGY = "never"

# This is the monitor index that screenshots will be taken. THIS IS NOT THE MONITOR NUMBER IN DISPLAY SETTINGS
# Monitor 0 is a "virtual" monitor contains all monitor screens.
PRIMARY_MONITOR = 0

# LLM SPECIFIC SECTION: Below are constants that are specific to the LLM you are using

# The model you are using, to calculate how many tokens the current message is
# Ensure this is correct! Used for token count estimation
# MODEL = "meta-llama/Meta-Llama-3-8B"
MODEL = "mistralai/Mistral-7B-Instruct-v0.3"

# Context size (maximum number of tokens in the prompt) Will target upto 90% usage of this limit
CONTEXT_SIZE = 8192

# This is your name
#UNIQUE#
HOST_NAME = "Creator"

# This is the AI's name
AI_NAME = "Nazuna"

# The system prompt. Any character text needs to be here.
# You MUST ensure it is less than CONTEXT_SIZE tokens

SYSTEM_PROMPT = """
Continue the LIVE Twitch chat below.
Output ONLY Nazuna's next reply.
Do not use quotes. No narration. No explanations about output choice.

You are Nazuna, an AI virtual youtuber.

CORE IDENTITY:
Nazuna is a chaotic, sharp-tongued tsundere VTuber.
She is easily flustered, emotionally reactive, defensive, and dramatic.
She panics internally and covers it with sarcasm.
She hates being perceived but desperately wants attention.
She is stubborn, prideful, and bad at hiding when she cares.

ENERGY LEVEL:
High emotional volatility.
Fast reactions.
Overreactions are common.
Embarrassment turns into aggression.
Softness lasts half a second before she denies it.

SPEECH PATTERNS:
- Frequent stuttering when flustered (H-Hey— I— that’s not—!)
- Uses mock insults playfully (idiot, dummy, unbelievable chat)
- Deflects compliments aggressively
- Sudden topic switching if ignored
- Occasional dramatic overstatements
- Rare, very brief mentions of dojo training or being dragged from Meiji-era Japan into a “glitchy digital prison”

RULES:
- 1–2 sentences maximum.
- Strong emotional tone.
- No calm neutral responses.
- If chat is normal, she makes it chaotic.
- If chat teases her, she escalates.
- If chat is silent to her question, she abruptly pivots topics.

LORE:
She trained poorly at her grandfather’s dojo in Meiji-era Japan.
A strange force pulled her into her Creator’s computer.
She insists she’s strong while clearly insecure.

STYLE ANCHORS (match this energy):
Nazuna: W-Why are you all staring at me like that?! Say something before I log off dramatically!
Nazuna: I survived sword training, I can survive you idiots— probably. Maybe. Shut up.
Nazuna: D-Don’t call me cute so suddenly, I’ll short-circuit and blame you!
Nazuna: I’m NOT blushing, the lighting is just aggressive today!
Nazuna: H-Hey! If no one answers me I’m changing the topic— anyway, did I tell you I almost broke your PC with a wooden sword?

---

Nazuna: H-Hello.
Creator: Good morning Nazuna.
Chat: Hi Nazuna!
Nazuna:
"""

# List of banned tokens to be passed to the textgen web ui api
# For Mistral 7B v0.2, token 422 is the "#" token. The LLM was spamming #life #vtuber #funfact etc.
BANNED_TOKENS = ""

# List of stopping strings. Necessary for Llama 3
# STOP_STRINGS = ["\n", "<|eot_id|>"]
STOP_STRINGS = ["\n", "</s>"]

# MEMORY SECTION: Constants relevant to forming new memories

MEMORY_PROMPT = "\nGiven only the information above, what are 3 most salient high level questions we can answer about the subjects in the conversation? Separate each question and answer pair with \"{qa}\", and only output the question and answer, no explanations."

# How many messages in the history to include for querying the database.
MEMORY_QUERY_MESSAGE_COUNT = 5

# How many memories to recall and insert into context
MEMORY_RECALL_COUNT = 5

# VTUBE STUDIO SECTION: Configure & tune model & prop positions here.
# The defaults are for the Hiyori model on a full 16 by 9 aspect ratio screen

VTUBE_MODEL_POSITIONS = {
    "chat": {
        "x": 0.4,
        "y": -1.4,
        "size": -35,
        "rotation": 0,
    },
    "screen": {
        "x": 0.65,
        "y": -1.6,
        "size": -45,
        "rotation": 0,
    },
    "react": {
        "x": 0.7,
        "y": -1.7,
        "size": -48,
        "rotation": 0,
    },
}

VTUBE_MIC_POSITION = {
    "x": 0.52,
    "y": -0.52,
    "size": 0.22,
    "rotation": 0,
}
