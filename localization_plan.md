# Localization System Design

This document outlines the plan for implementing a localization system in the Dark Fantasy game to support Russian translation.

## 1. Identified User-Facing Text

Based on the analysis of the source code, the following user-facing strings have been identified in the UI files:

### `dark_fantasy_game/game/ui/main_menu.py`
- "New Game"
- "Load Game"
- "Cyrillic Demo"
- "Settings"
- "Exit"
- "DARK FANTASY"
- "The Gothic Realm"
- "ДОБРО ПОЖАЛОВАТЬ"
- "Starting new game..."
- "Loading game..."
- "Game loaded successfully!"
- "Invalid save file"
- "No save file found, starting new game"
- "Error loading game: "
- "Showing settings..."
- "=== SETTINGS ==="
- "1. Volume: High"
- "2. Difficulty: Normal"
- "3. Graphics: Medium"
- "4. Controls: Default"
- "ESC: Return to Main Menu"
- "Settings are not fully implemented yet."
- "Exiting game..."

### `dark_fantasy_game/game/ui/gothic_hud.py`
- "VITA"
- "MANA"
- "Unarmed"
- "WEAPON"
- "FPS: "
- "Pos: "

### `dark_fantasy_game/game/ui/loading_screen.py`
- "ENTERING THE DARK REALM..."
- "DARK FANTASY"
- "%"

## 2. Proposed Localization System

I propose a simple key-value based localization system using JSON files. This approach is easy to implement, manage, and extend to other languages in the future.

### File Structure

The localization files will be stored in a new `locales` directory:

```
dark_fantasy_game/
└── game/
    ├── locales/
    │   ├── en.json
    │   └── ru.json
    └── ...
```

- `en.json`: Will contain the English strings.
- `ru.json`: Will contain the Russian translations.

### JSON File Format

Each JSON file will contain a dictionary of key-value pairs. The keys will be unique identifiers for each string, and the values will be the translated text.

**`en.json` example:**
```json
{
  "new_game": "New Game",
  "load_game": "Load Game",
  "settings": "Settings",
  "exit": "Exit",
  "title": "DARK FANTASY"
}
```

**`ru.json` example:**
```json
{
  "new_game": "Новая игра",
  "load_game": "Загрузить игру",
  "settings": "Настройки",
  "exit": "Выход",
  "title": "ТЕМНОЕ ФЭНТЕЗИ"
}
```

## 3. Implementation Plan

### Localization Manager

A new `LocalizationManager` class will be created to handle loading and retrieving translated strings.

**`dark_fantasy_game/game/localization/manager.py`:**

```python
import json
import os

class LocalizationManager:
    def __init__(self, default_lang='en'):
        self.locales = {}
        self.current_lang = default_lang
        self.load_locales()

    def load_locales(self):
        locales_dir = 'dark_fantasy_game/game/locales'
        for filename in os.listdir(locales_dir):
            if filename.endswith('.json'):
                lang = filename.split('.')[0]
                with open(os.path.join(locales_dir, filename), 'r', encoding='utf-8') as f:
                    self.locales[lang] = json.load(f)

    def set_language(self, lang):
        if lang in self.locales:
            self.current_lang = lang
        else:
            print(f"Warning: Language '{lang}' not found. Falling back to '{self.default_lang}'.")
            self.current_lang = self.default_lang

    def translate(self, key):
        return self.locales.get(self.current_lang, {}).get(key, key)

```

### Integration

The `LocalizationManager` will be instantiated in the main `Application` class. A `translate` function will be exposed to the rest of the game.

**`dark_fantasy_game/game/application.py`:**

```python
# ... existing imports
from .localization.manager import LocalizationManager

class Application:
    def __init__(self):
        # ... existing code
        self.localization_manager = LocalizationManager()
        # ...

    def translate(self, key):
        return self.localization_manager.translate(key)

    def set_language(self, lang):
        self.localization_manager.set_language(lang)
```

### Usage

All hardcoded strings will be replaced with calls to the `translate` function.

**Example in `main_menu.py`:**

```python
# Before
self.menu_options = [
    "New Game",
    "Load Game",
    "Settings",
    "Exit"
]

# After
self.menu_options = [
    self.game_app.translate("new_game"),
    self.game_app.translate("load_game"),
    self.game_app.translate("settings"),
    self.game_app.translate("exit")
]
```

## 4. Font Handling

The `atari.ttf` font will need to be loaded and used for rendering all text to ensure Cyrillic characters are displayed correctly. This will be handled in the `AssetManager` and passed to the UI components.

## 5. Next Steps

1.  Create the `locales` directory and the `en.json` and `ru.json` files.
2.  Implement the `LocalizationManager` class.
3.  Integrate the `LocalizationManager` into the `Application` class.
4.  Replace all hardcoded strings with `translate()` calls.
5.  Ensure the `atari.ttf` font is correctly loaded and applied.