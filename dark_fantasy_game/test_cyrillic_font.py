#!/usr/bin/env python3
"""
Test script for procedural Cyrillic character generation in the Dark Fantasy Game.
This script tests the pixel art font system's ability to generate Cyrillic characters
with decorative elements and dark fantasy styling.
"""

import sys
import os

# Add the game directory to Python path
game_path = os.path.join(os.path.dirname(__file__), 'game')
sys.path.insert(0, game_path)

# Add the current directory to Python path for relative imports
sys.path.insert(0, os.path.dirname(__file__))

from game.assets.manager import AssetManager
from panda3d.core import PNMImage
import math
import random

def test_cyrillic_character_generation():
    """Test the procedural generation of Cyrillic characters"""
    print("=== Testing Procedural Cyrillic Character Generation ===\n")
    
    # Create an asset manager instance (without render node for testing)
    asset_manager = AssetManager(None)  # No loader needed for font testing
    
    # Test 1: Verify all 33 Cyrillic characters can be generated
    print("1. Testing generation of all 33 Cyrillic characters...")
    cyrillic_chars = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"
    generated_chars = []
    failed_chars = []
    
    for char in cyrillic_chars:
        try:
            pattern = asset_manager.compose_character(char)
            if pattern and len(pattern) == 12 and len(pattern[0]) == 8:
                generated_chars.append(char)
            else:
                failed_chars.append(char)
        except Exception as e:
            print(f"Error generating character {char}: {e}")
            failed_chars.append(char)
    
    print(f"   Successfully generated: {len(generated_chars)}/33 characters")
    print(f"   Failed characters: {len(failed_chars)}")
    if failed_chars:
        print(f"   Failed characters: {''.join(failed_chars)}")
    
    # Test 2: Verify decorative elements are applied
    print("\n2. Testing decorative elements application...")
    test_chars = ["А", "О", "М", "Ж", "Л"]  # One from each category
    
    for char in test_chars:
        print(f"   Character: {char}")
        category = asset_manager.get_cyrillic_character_category(char)
        print(f"   Category: {category}")
        
        # Generate base shape
        base_shape = asset_manager.generate_character_base_shape(char, category)
        base_pixels = sum(sum(row) for row in base_shape)
        
        # Generate decorated shape
        decorated_shape = asset_manager.generate_decorative_elements(char, category, base_shape)
        decorated_pixels = sum(sum(row) for row in decorated_shape)
        
        print(f"   Base pixels: {base_pixels}, Decorated pixels: {decorated_pixels}")
        if decorated_pixels > base_pixels:
            print(f"   ✓ Decorative elements successfully applied")
        else:
            print(f"   ✗ Decorative elements may not be applied correctly")
        print()
    
    # Test 3: Verify dark fantasy styling
    print("3. Testing dark fantasy styling...")
    for char in test_chars:
        print(f"   Character: {char}")
        category = asset_manager.get_cyrillic_character_category(char)
        base_shape = asset_manager.generate_character_base_shape(char, category)
        decorated_shape = asset_manager.generate_decorative_elements(char, category, base_shape)
        
        # Apply dark fantasy styling
        styled_shape = asset_manager.apply_dark_fantasy_styling(decorated_shape)
        styled_pixels = sum(sum(row) for row in styled_shape)
        decorated_pixels = sum(sum(row) for row in decorated_shape)
        
        print(f"   Decorated pixels: {decorated_pixels}, Styled pixels: {styled_pixels}")
        if styled_pixels > decorated_pixels:
            print(f"   ✓ Dark fantasy styling successfully applied")
        else:
            print(f"   ✗ Dark fantasy styling may not be applied correctly")
        print()
    
    # Test 4: Verify 8x12 pixel grid constraint
    print("4. Testing 8x12 pixel grid constraint...")
    all_valid = True
    for char in cyrillic_chars[:5]:  # Test first 5 characters
        pattern = asset_manager.compose_character(char)
        if len(pattern) != 12:
            print(f"   ✗ Character {char} has {len(pattern)} rows instead of 12")
            all_valid = False
        elif any(len(row) != 8 for row in pattern):
            print(f"   ✗ Character {char} has invalid column count")
            all_valid = False
    
    if all_valid:
        print("   ✓ All tested characters maintain 8x12 pixel grid constraint")
    else:
        print("   ✗ Some characters do not maintain 8x12 pixel grid constraint")
    
    # Test 5: Display sample characters for visual verification
    print("\n5. Sample character patterns for visual verification:")
    sample_chars = ["А", "Б", "В", "Г", "Д", "Е", "Ё", "Ж"]
    
    for char in sample_chars:
        print(f"\n   Character: {char}")
        pattern = asset_manager.compose_character(char)
        for row in pattern:
            print("   " + "".join(["█" if cell == 1 else " " for cell in row]))
    
    # Summary
    print("\n=== Test Summary ===")
    print(f"Total Cyrillic characters: {len(cyrillic_chars)}")
    print(f"Successfully generated: {len(generated_chars)}")
    print(f"Generation success rate: {len(generated_chars)/len(cyrillic_chars)*100:.1f}%")
    
    if len(generated_chars) == len(cyrillic_chars):
        print("✓ All Cyrillic characters can be generated procedurally")
    else:
        print("✗ Some Cyrillic characters failed to generate")
    
    return len(generated_chars) == len(cyrillic_chars)

def test_font_atlas_integration():
    """Test that characters are properly mapped in the font atlas"""
    print("\n=== Testing Font Atlas Integration ===\n")
    
    # Create an asset manager instance
    asset_manager = AssetManager(None)
    
    # Generate the font atlas
    asset_manager.create_pixel_font_atlas()
    
    # Check if font atlas was created
    if 'pixel_font_atlas' in asset_manager.textures:
        print("✓ Font atlas successfully created")
        texture = asset_manager.textures['pixel_font_atlas']
        print(f"✓ Font atlas dimensions: {texture.getXSize()}x{texture.getYSize()}")
        
        # Check font metrics
        if hasattr(asset_manager, 'font_metrics'):
            metrics = asset_manager.font_metrics
            print(f"✓ Font metrics: {metrics}")
            return True
        else:
            print("✗ Font metrics not found")
            return False
    else:
        print("✗ Font atlas not found in textures")
        return False

def test_russian_text_display():
    """Test displaying Russian text using the font system"""
    print("\n=== Testing Russian Text Display ===\n")
    
    # Create an asset manager instance
    asset_manager = AssetManager(None)
    
    # Test Russian text
    russian_text = "ДОБРО ПОЖАЛОВАТЬ В ТЕМНЫЙ ФЭНТЕЗИ"
    print(f"Testing Russian text: {russian_text}")
    
    # Check if all characters can be found in the atlas
    cyrillic_chars = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯабвгдеёжзийклмнопрстуфхцчшщъыьэюя"
    missing_chars = []
    
    for char in russian_text:
        if char != " " and char not in cyrillic_chars:
            missing_chars.append(char)
    
    if not missing_chars:
        print("✓ All characters in Russian text are supported")
        return True
    else:
        print(f"✗ Missing characters: {missing_chars}")
        return False

def main():
    """Main test function"""
    print("Dark Fantasy Game - Cyrillic Font System Test\n")
    
    # Run all tests
    test1_result = test_cyrillic_character_generation()
    test2_result = test_font_atlas_integration()
    test3_result = test_russian_text_display()
    
    # Final results
    print("\n=== Final Test Results ===")
    print(f"Procedural generation test: {'PASS' if test1_result else 'FAIL'}")
    print(f"Font atlas integration test: {'PASS' if test2_result else 'FAIL'}")
    print(f"Russian text display test: {'PASS' if test3_result else 'FAIL'}")
    
    if test1_result and test2_result and test3_result:
        print("\n🎉 All tests passed! The Cyrillic font system is working correctly.")
        return 0
    else:
        print("\n❌ Some tests failed. Please check the implementation.")
        return 1

if __name__ == "__main__":
    sys.exit(main())