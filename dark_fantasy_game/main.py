#!/usr/bin/env python3
"""
Dark Fantasy Game - Main Entry Point
A dark fantasy 2.5D first-person adventure game prototype built using Panda3D engine.
Set in a gothic medieval world filled with supernatural creatures, ancient magic, and mysterious dungeons.
"""

import sys
import os

# Add the game directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'game'))

from game.application import DarkFantasyGame

def main():
    """Main entry point for the Dark Fantasy Game"""
    try:
        print("=== Dark Fantasy Game ===")
        print("Initializing dark gothic realm...")

        # Create and run the game application
        game = DarkFantasyGame()
        game.run()

    except KeyboardInterrupt:
        print("\nGame interrupted by user")
        return 0
    except ImportError as e:
        print(f"Import error: {e}")
        print("Make sure Panda3D is properly installed.")
        return 1
    except Exception as e:
        print(f"Fatal error: {e}")
        import traceback
        traceback.print_exc()
        return 1

    return 0

if __name__ == "__main__":
    sys.exit(main())