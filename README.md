# German A1-A2 Anki Deck Generator

A simple Python script that converts a vocabulary JSON file into an Anki `.apkg` deck with generated German audio using `gTTS`.

## What this project expects

The script reads a JSON file from `vocab/` and creates:
- audio files in `audio/<vocab_file_name>/`
- an Anki package file in `decks`

## Required input schema

The vocabulary file must be a JSON array of objects. Each object should contain the following fields:

- `german` (string) – German word or phrase
- `english` (string) – English translation
- `sentence_de` (string) – example sentence in German
- `sentence_en` (string) – example sentence in English
- `type` (string) – word type or grammar label
- `past_tense` (string) – past tense form or blank if not applicable

Example:

```json
[
  {
    "german": "aufstehen",
    "english": "to get up",
    "sentence_de": "Ich stehe jeden Morgen um 7 Uhr auf.",
    "sentence_en": "I get up every morning at 7 o'clock.",
    "type": "Verb (trennbar)",
    "past_tense": "bin ... aufgestanden"
  }
]
```

Notes:
- `past_tense` can be an empty string if the vocabulary item does not need it.
- The field names must match the script unless you modify the code.

## Variables to update for reuse

In `gen_anki_deck.py`, change these values for a new vocabulary set:

- `vocab_file_name` – base name of the JSON file without extension
- `vocab_file_path` – path to the JSON file, typically `f"vocab/{vocab_file_name}.json"`
- `deck = genanki.Deck(deck_id, "German A1-A2 Intensive Course")` – change the deck title
- `output_path = f"German_A1-A2_{vocab_file_name}.apkg"` – change the output file name if needed

The script also creates audio folders automatically:
- `audio/`
- `audio/<vocab_file_name>/`

If you want a reusable workflow, change `vocab_file_name` and optionally the deck title and output path.

## Run instructions

Install dependencies:

```bash
uv sync
```

Then run:

```bash
python3 gen_anki_deck.py
```

## Example prompt to generate the vocabulary objects

Use this prompt when you want an LLM to convert raw material into the required JSON structure:

```text
You are a JSON generator for a German vocabulary deck.
Given the following material, produce a valid JSON array of objects with exactly these fields: german, english, sentence_de, sentence_en, type, past_tense.
Use simple learner-friendly German and English. Do not add extra fields or comments.

Material:
- aufstehen: to get up; Ich stehe jeden Morgen um 7 Uhr auf.; I get up every morning at 7 o'clock.; Verb (trennbar); bin ... aufgestanden
- einkaufen: to shop; Wir kaufen am Samstag im Supermarkt ein.; We go shopping at the supermarket on Saturday.; Verb (trennbar); habe ... eingekauft

Return only valid JSON.

{
    "german": "aufstehen",
    "english": "to get up",
    "sentence_de": "Ich stehe jeden Morgen um 7 Uhr auf.",
    "sentence_en": "I get up every morning at 7 o'clock.",
    "type": "Verb (trennbar)",
    "past_tense": "bin ... aufgestanden"
}
```

If you have raw text or lesson material, format each vocabulary item as one object with the six fields above.

## File layout

- `gen_anki_deck.py` — main script
- `vocab/` — source JSON files
- `audio/` — generated MP3 audio files
- `decks/*.apkg` — generated Anki deck output
