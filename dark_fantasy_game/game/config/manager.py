"""
Configuration Manager
Handles loading and providing access to game settings from JSON files.
"""

import json
from panda3d.core import Filename

class ConfigManager:
    """
    Manages loading and accessing configuration settings from a JSON file.
    """
    
    def __init__(self, config_path):
        """
        Initialize the ConfigManager and load the configuration.
        
        :param config_path: The path to the configuration file.
        """
        self.config_path = Filename.fromOsSpecific(config_path)
        self.settings = {}
        self.load_config()
        
    def load_config(self):
        """
        Load the configuration from the JSON file.
        """
        try:
            with open(self.config_path.toOsSpecific(), 'r') as f:
                self.settings = json.load(f)
            print(f"Configuration loaded from: {self.config_path.toOsSpecific()}")
        except FileNotFoundError:
            print(f"Error: Configuration file not found at {self.config_path.toOsSpecific()}")
            self.settings = self.get_default_settings()
            self.save_config()
        except json.JSONDecodeError:
            print(f"Error: Could not decode JSON from {self.config_path.toOsSpecific()}")
            self.settings = self.get_default_settings()
            
    def get_setting(self, category, key):
        """
        Get a specific setting from the configuration.
        
        :param category: The category of the setting (e.g., "movement").
        :param key: The key of the setting (e.g., "forward").
        :return: The value of the setting, or None if not found.
        """
        return self.settings.get(category, {}).get(key)
        
    def get_default_settings(self):
        """
        Get default settings if the config file is missing or corrupted.
        """
        return {
            "movement": {
                "forward": "w",
                "backward": "s",
                "left": "a",
                "right": "d",
                "sprint": "lshift",
                "jump": "space"
            },
            "actions": {
                "primary_action": "mouse1",
                "secondary_action": "mouse3",
                "interact": "e"
            },
            "camera": {
                "toggle_mouse_look": "tab"
            },
            "weapons": {
                "weapon_1": "1",
                "weapon_2": "2",
                "weapon_3": "3"
            }
        }
        
    def save_config(self):
        """
        Save the current configuration to the JSON file.
        """
        try:
            with open(self.config_path.toOsSpecific(), 'w') as f:
                json.dump(self.settings, f, indent=4)
            print(f"Configuration saved to: {self.config_path.toOsSpecific()}")
        except IOError as e:
            print(f"Error saving configuration: {e}")
