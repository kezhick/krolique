import json
import os

class LocalizationManager:
    def __init__(self, default_lang='en'):
        self.locales = {}
        self.current_lang = default_lang
        self.default_lang = default_lang
        self.load_locales()

    def load_locales(self):
        locales_dir = 'dark_fantasy_game/game/locales'
        if not os.path.isdir(locales_dir):
            print(f"Warning: Locales directory not found at '{locales_dir}'")
            return
            
        for filename in os.listdir(locales_dir):
            if filename.endswith('.json'):
                lang = filename.split('.')[0]
                try:
                    with open(os.path.join(locales_dir, filename), 'r', encoding='utf-8') as f:
                        self.locales[lang] = json.load(f)
                except (json.JSONDecodeError, FileNotFoundError) as e:
                    print(f"Warning: Could not load locale file '{filename}': {e}")

    def set_language(self, lang):
        if lang in self.locales:
            self.current_lang = lang
        else:
            print(f"Warning: Language '{lang}' not found. Falling back to '{self.default_lang}'.")
            self.current_lang = self.default_lang

    def translate(self, key):
        return self.locales.get(self.current_lang, {}).get(key, key)