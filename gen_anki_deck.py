#!/usr/bin/env python3
import os
import json
import random
import genanki
from gtts import gTTS

# JSON where the array of dicts are stored
vocab_file_name = "0402"
vocab_file_path = f"vocab/{vocab_file_name}.json"
with open(vocab_file_path, "rb") as f:
    vocabulary = json.load(f)

# Create output directory for audio files
os.makedirs("audio", exist_ok=True)
os.makedirs(f"audio/{vocab_file_name}", exist_ok=True)


# Define model for German-English cards with audio
model_id = random.randrange(1 << 30, 1 << 31)
german_english_model = genanki.Model(
    model_id,
    "German A1-A2 with Audio",
    fields=[
        {"name": "German"},
        {"name": "English"},
        {"name": "Sentence_DE"},
        {"name": "Sentence_EN"},
        {"name": "Audio_Word"},
        {"name": "Audio_Sentence"},
        {"name": "WordType"},
        {"name": "PastTense"},
        {"name": "Audio_PastTense"},
    ],
    templates=[
        {
            "name": "German → English",
            "qfmt": """
                <div class="card">
                    <div class="word-type">{{WordType}}</div>
                    <div class="german">{{German}}</div>
                    <div class="audio">{{Audio_Word}}</div>
                </div>
            """,
            "afmt": """
                <div class="card">
                    <div class="word-type">{{WordType}}</div>
                    <div class="german">{{German}}</div>
                    <div class="german">{{PastTense}}</div>
                    <div class="audio">{{Audio_PastTense}}</div>
                    <div class="audio">{{Audio_Word}}</div>
                    <hr>
                    <div class="english">{{English}}</div>
                    <div class="sentence-de">{{Sentence_DE}}</div>
                    <div class="audio">{{Audio_Sentence}}</div>
                    <div class="sentence-en">{{Sentence_EN}}</div>
                </div>
            """,
        },
        {
            "name": "English → German",
            "qfmt": """
                <div class="card">
                    <div class="word-type">{{WordType}}</div>
                    <div class="english">{{English}}</div>
                </div>
            """,
            "afmt": """
                <div class="card">
                    <div class="word-type">{{WordType}}</div>
                    <div class="english">{{English}}</div>
                    <hr>
                    <div class="german">{{German}}</div>
                    <div class="audio">{{Audio_Word}}</div>
                    <div class="german">{{PastTense}}</div>
                    <div class="audio">{{Audio_PastTense}}</div>
                    <div class="sentence-de">{{Sentence_DE}}</div>
                    <div class="audio">{{Audio_Sentence}}</div>
                    <div class="sentence-en">{{Sentence_EN}}</div>
                </div>
            """,
        },
    ],
    css="""
        .card {
            font-family: arial;
            font-size: 24px;
            text-align: center;
            color: var(--text-fg);
            background-color: var(--bg-color);
            padding: 20px;
        }
        .german {
            font-size: 32px;
            font-weight: bold;
            color: var(--accent-fg);
            margin: 20px 0;
        }
        .english {
            font-size: 28px;
            color: var(--important-fg);
            margin: 20px 0;
        }
        .sentence-de {
            font-size: 20px;
            color: var(--cloze-fg);
            margin: 15px 0;
            font-style: italic;
        }
        .sentence-en {
            font-size: 18px;
            color: var(--text-fg);
            margin: 10px 0;
            opacity: 0.8;
        }
        .word-type {
            font-size: 14px;
            color: var(--wrong-fg);
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-bottom: 10px;
        }
        .audio {
            margin: 10px 0;
        }
        hr {
            border: 0;
            height: 2px;
            background: var(--border-color);
            margin: 20px 0;
        }
    """,
)


def generate_audio(text, filename):
    """Generate audio file from text using gTTS"""
    try:
        tts = gTTS(text=text, lang="de", slow=False)
        filepath = f"audio/{vocab_file_name}/{filename}"
        tts.save(filepath)
        return filepath
    except Exception as e:
        print(f"Error generating audio for '{text}': {e}")
        return None


# Create deck
deck_id = random.randrange(1 << 30, 1 << 31)
deck = genanki.Deck(deck_id, "German A1-A2 Intensive Course")

# Add notes with audio
media_files = []

for idx, vocab in enumerate(vocabulary):
    # Generate audio files
    word_audio_filename = f"word_{idx}.mp3"
    past_tense_audio_filename = f"past_tense_word_{idx}.mp3"
    sentence_audio_filename = f"sentence_{idx}.mp3"

    word_audio = generate_audio(vocab["german"], word_audio_filename)
    sentence_audio = generate_audio(
        vocab["sentence_de"], sentence_audio_filename
    )
    if vocab.get("past_tense"):
        past_tense_audio = generate_audio(
            vocab["past_tense"], past_tense_audio_filename
        )
    else:
        past_tense_audio = ""
        vocab["past_tense"] = ""

    sentence_audio = generate_audio(
        vocab["sentence_de"], sentence_audio_filename
    )

    if word_audio:
        media_files.append(f"{word_audio}")
    if sentence_audio:
        media_files.append(f"{sentence_audio}")
    if past_tense_audio:
        media_files.append(f"{past_tense_audio}")

    # Create note
    note = genanki.Note(
        model=german_english_model,
        fields=[
            vocab["german"],
            vocab["english"],
            vocab["sentence_de"],
            vocab["sentence_en"],
            f"[sound:{word_audio_filename}]" if word_audio else "",
            f"[sound:{sentence_audio_filename}]" if sentence_audio else "",
            vocab["type"],
            vocab["past_tense"],
            f"[sound:{past_tense_audio_filename}]" if past_tense_audio else "",
        ],
        tags=[f"{vocab_file_name}", "A1-A2", "Intensive"],
    )

    deck.add_note(note)

# Create package
package = genanki.Package(deck)
package.media_files = media_files

# Save the deck
output_path = f"decks/German_A1-A2_{vocab_file_name}.apkg"
package.write_to_file(output_path)

print("✓ Anki deck created successfully!")
print(f"✓ Total vocabulary items: {len(vocabulary)}")
print(f"✓ Total cards: {len(vocabulary) * 2} (German→English + English→German)")
print(f"✓ Audio files: {len(media_files)}")
print(f"✓ Output file: {output_path}")
