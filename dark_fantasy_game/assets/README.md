# Dark Fantasy Game Assets

This directory contains placeholder assets for the dark fantasy game prototype. These are basic representations that should be replaced with professional game assets for production.

## Asset Categories

### Models (`assets/models/`)
- **Weapons**: Sword, Crossbow, Magic Staff
- **Creatures**: Skeleton, Ghoul, Shadow Wraith, Undead Knight, Dark Sorcerer  
- **Environment**: Torch, Stone Pillar, Treasure Chest, Doors

### Textures (`assets/textures/`)
- **Gothic Materials**: Stone walls, stone floors, wood, metal
- **Creature Textures**: Bone, decayed flesh, shadow material
- **Magic Effects**: Crystal textures, spell effects

### Sounds (`assets/sounds/`)
- **Ambient**: Dungeon atmosphere, wind, water drips, thunder, torch crackling
- **Combat**: Weapon swings, hits, crossbow shots, staff strikes
- **Magic**: Spell casting sounds, impact effects, mana restoration
- **Creatures**: Monster growls, attacks, movement, special abilities
- **Interactive**: Doors, chests, footsteps, item pickup

## Placeholder Implementation

The current implementation uses:
- **CardMaker geometries** for 3D models (simple quads with textures)
- **Procedurally generated textures** (solid colors with proper material properties)
- **Audio file path references** (actual audio files not included)

## Replacing with Real Assets

To replace placeholder assets with professional content:

### Models
1. Export 3D models in `.egg` or `.bam` format (Panda3D native)
2. Place in appropriate `assets/models/` subdirectories
3. Update `AssetManager.load_real_models()` to load actual files
4. Ensure models have proper UV mapping and materials

### Textures  
1. Create textures in `.png`, `.jpg`, or `.dds` format
2. Recommended resolution: 512x512 or 1024x1024
3. Include normal maps and specular maps for enhanced visuals
4. Update texture loading in `AssetManager.create_real_textures()`

### Audio
1. Create audio files in `.wav` or `.ogg` format
2. Ensure 3D positioning compatibility (mono for positioned sounds)
3. Ambient sounds should be stereo and loopable
4. Update `AudioSystem` to load actual audio files

## Technical Specifications

### Model Requirements
- **Format**: Panda3D .egg or .bam files
- **Polygon Count**: 500-2000 triangles for creatures, 100-500 for weapons
- **Textures**: UV mapped with diffuse, normal, and specular maps
- **Animation**: Skeletal animation for creatures (optional for prototype)

### Texture Requirements
- **Format**: PNG with alpha channel or DDS for compressed textures
- **Resolution**: Power of 2 dimensions (256, 512, 1024)
- **Gothic Style**: Dark, weathered, medieval aesthetic
- **Compression**: DXT1/DXT5 for performance optimization

### Audio Requirements
- **Format**: OGG Vorbis recommended for compression
- **Sample Rate**: 44.1kHz for compatibility
- **Bit Depth**: 16-bit minimum
- **3D Audio**: Mono for positioned sounds, stereo for ambient
- **Length**: 1-3 seconds for effects, 30+ seconds for ambient loops

## Asset Integration

The `AssetManager` class handles all asset loading and provides:
- Texture application to geometry
- Model instantiation and positioning  
- Sound file path resolution
- Asset caching for performance
- Automatic cleanup and memory management

## Future Enhancements

For a production-ready game, consider:
- **LOD (Level of Detail)** models for performance
- **Texture atlasing** to reduce draw calls
- **Audio occlusion** for realistic 3D sound
- **Dynamic asset loading** for large worlds
- **Asset compression** and streaming
- **Procedural asset generation** for variety

## Gothic Art Direction

When creating real assets, maintain the dark fantasy aesthetic:
- **Color Palette**: Muted browns, grays, dark blues, deep purples
- **Materials**: Weathered stone, rusted metal, aged wood, mystical crystals
- **Lighting**: Dramatic shadows, flickering torchlight, magical glows
- **Architecture**: Medieval gothic style with arches, pillars, ornate details
- **Creatures**: Undead, skeletal, shadowy, with supernatural elements