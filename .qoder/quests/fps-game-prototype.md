# Dark Fantasy Game Prototype Design Document

## Overview

A dark fantasy 2.5D first-person adventure game prototype built using Panda3D engine. Set in a gothic medieval world filled with supernatural creatures, ancient magic, and mysterious dungeons. The player explores haunted environments, casts spells, wields medieval weapons, and battles dark creatures.

### Target Platform
- Desktop (Windows, Linux, macOS)
- Panda3D Engine
- Python-based implementation

### Core Features
- First-person exploration and combat system
- Magic spell casting system
- Medieval weapons (sword, crossbow, staff)
- Dark fantasy creatures and AI
- Atmospheric 2.5D environments (dungeons, crypts, forests)
- Gothic UI with health, mana, and spell indicators

## Architecture

### Engine Architecture

```mermaid
graph TB
    A[Panda3D Engine] --> B[Game Application]
    B --> C[Scene Manager]
    B --> D[Input Handler]
    B --> E[Game State Manager]
    
    C --> F[Camera System]
    C --> G[Rendering Pipeline]
    C --> H[Collision System]
    
    D --> I[Mouse Input]
    D --> J[Keyboard Input]
    
    E --> K[Game Loop]
    E --> L[Entity Manager]
    
    L --> M[Player Entity]
    L --> N[Enemy Entities]
    L --> O[Projectile Entities]
    L --> P[Environment Objects]
```

### Core Systems

| System | Responsibility | Dependencies |
|--------|---------------|--------------|
| Camera System | First-person view, mouse look | Input Handler, Player Entity |
| Movement System | Player locomotion, physics | Input Handler, Collision System |
| Magic System | Spell casting, mana management | Input Handler, Entity Manager |
| Combat System | Melee/ranged weapons, magic combat | Input Handler, Magic System |
| Creature AI System | Dark fantasy enemy behavior | Entity Manager, Player Entity |
| Collision System | Object interaction, hit detection | Panda3D Physics |
| Atmosphere System | Lighting, fog, particle effects | Panda3D Rendering |
| Audio System | Ambient sounds, creature noises | Panda3D Audio |
| UI System | Gothic HUD, spell book, inventory | Panda3D GUI |

## Game Systems Design

### Player System

#### First-Person Camera
- **Mouse Look**: Horizontal and vertical camera rotation
- **Movement Constraints**: Pitch limits to prevent over-rotation
- **Camera Positioning**: Attached to player entity at eye level

```mermaid
flowchart LR
    A[Mouse Input] --> B[Calculate Delta]
    B --> C[Apply Sensitivity]
    C --> D[Update Camera Rotation]
    D --> E[Clamp Pitch Angle]
    E --> F[Apply to Camera Node]
```

#### Movement System
- **WASD Controls**: Forward, backward, strafe left/right
- **Physics Integration**: Character controller with collision
- **Ground Detection**: Ensure player stays on walkable surfaces

| Control | Action | Implementation |
|---------|--------|----------------|
| W/S | Forward/Backward | Translate along camera's forward vector |
| A/D | Strafe Left/Right | Translate along camera's right vector |
| Mouse | Look Around | Rotate camera node |
| Space | Jump (optional) | Apply upward force |

### Magic & Combat System

#### Magic Spell System
- **Spell Casting**: Gesture-based or hotkey spell activation
- **Mana Management**: Finite magical energy with regeneration
- **Spell Types**: Offensive (fireball, lightning), Defensive (shield, heal), Utility (light, teleport)

#### Medieval Weapons
- **Melee Combat**: Sword, dagger with swing mechanics
- **Ranged Combat**: Crossbow with bolt physics
- **Magic Staff**: Channel for enhanced spell casting

```mermaid
sequenceDiagram
    participant P as Player
    participant M as Magic System
    participant C as Collision System
    participant E as Dark Creature
    
    P->>M: Cast Spell Input
    M->>M: Check Mana Cost
    alt Sufficient Mana
        M->>C: Create Spell Effect
        C->>C: Check Target Area
        C->>E: Apply Magical Damage
        E->>E: Update Health
        M->>M: Consume Mana
    else Insufficient Mana
        M->>P: Display Error
    end
```

### Dark Creature AI System

#### Fantasy Creature Behavior
- **Creature Types**: Skeletons, ghouls, shadow wraiths, undead knights
- **Advanced AI States**: Lurking, Stalking, Aggressive, Retreating, Summoning
- **Special Abilities**: Teleportation, magic resistance, pack behavior
- **Environmental Awareness**: Use darkness, ambush from shadows

```mermaid
stateDiagram-v2
    [*] --> Lurking
    Lurking --> Stalking : Player nearby
    Stalking --> Aggressive : Player in range
    Aggressive --> Retreating : Low health
    Aggressive --> Summoning : Boss creature
    Retreating --> Lurking : Healed/Safe
    Summoning --> Aggressive : Summon complete
    Stalking --> Lurking : Player lost
```

### Dark Fantasy Level Design (2.5D)

#### Gothic Environment Structure
- **Dungeon Layout**: Interconnected chambers, crypts, and corridors
- **Atmospheric Heights**: Multi-level dungeons with staircases and balconies
- **Gothic Architecture**: Stone walls, arched doorways, crumbling structures

| Element | Description | Implementation |
|---------|-------------|----------------|
| Stone Walls | Ancient dungeon barriers | Weathered stone textures with collision |
| Crypt Floors | Dark stone surfaces | Textured ground with ambient shadows |
| Stairs & Platforms | Multi-level access | Stone steps with medieval styling |
| Iron Doors | Heavy medieval barriers | Animated doors with creaking sounds |
| Altar Rooms | Ritual chambers | Special lighting and particle effects |
| Torch Holders | Dynamic lighting sources | Flickering flame animations |

### Collision Detection

#### Collision Layers
- **Player Layer**: Player character collision
- **Enemy Layer**: AI character collision  
- **Environment Layer**: Static world geometry
- **Projectile Layer**: Bullet and weapon effects

```mermaid
graph LR
    A[Player] -->|Can Collide| B[Environment]
    A -->|Can Collide| C[Enemy]
    D[Projectile] -->|Can Collide| B
    D -->|Can Collide| C
    E[Enemy] -->|Can Collide| B
```

## User Interface Architecture

### Gothic HUD Elements
- **Health Orb**: Red crystal showing life force
- **Mana Orb**: Blue crystal showing magical energy
- **Spell Indicators**: Active spell icons with cooldown timers
- **Weapon Status**: Current weapon and condition
- **Minimap**: Parchment-style dungeon map

### Menu System
- **Main Menu**: Gothic-styled with stone textures
- **Spell Book**: Magic system interface
- **Inventory**: Equipment and item management
- **Death Screen**: Dark atmospheric game over

| UI Element | Position | Visibility |
|------------|----------|------------|
| Health Orb | Bottom Left | Always visible |
| Mana Orb | Bottom Left | Always visible |
| Spell Icons | Bottom Center | When spells equipped |
| Weapon Info | Bottom Right | Always visible |
| Spell Book | Screen Center | On hotkey press |

## Technical Implementation

### File Structure
```
dark_fantasy_game/
├── main.py              # Application entry point
├── game/
│   ├── __init__.py
│   ├── application.py   # Main game application
│   ├── player/
│   │   ├── __init__.py
│   │   ├── controller.py
│   │   └── camera.py
│   ├── creatures/
│   │   ├── __init__.py
│   │   ├── ai.py
│   │   └── types.py     # Skeleton, ghoul, wraith classes
│   ├── magic/
│   │   ├── __init__.py
│   │   ├── spells.py
│   │   └── effects.py
│   ├── combat/
│   │   ├── __init__.py
│   │   ├── weapons.py
│   │   └── damage.py
│   ├── level/
│   │   ├── __init__.py
│   │   ├── dungeon.py
│   │   └── atmosphere.py
│   └── ui/
│       ├── __init__.py
│       ├── gothic_hud.py
│       └── spellbook.py
├── assets/
│   ├── models/
│   │   ├── creatures/
│   │   ├── weapons/
│   │   └── environment/
│   ├── textures/
│   │   ├── gothic/
│   │   └── particles/
│   ├── sounds/
│   │   ├── ambient/
│   │   ├── creatures/
│   │   └── magic/
│   └── dungeons/
└── requirements.txt
```

### Core Classes

| Class | Purpose | Key Methods |
|-------|---------|-------------|
| GameApplication | Main application loop | `run()`, `update()`, `cleanup()` |
| PlayerController | Player input and movement | `handleInput()`, `move()`, `castSpell()` |
| FirstPersonCamera | Camera management | `updateRotation()`, `attachToPlayer()` |
| CreatureAI | Dark fantasy AI behavior | `update()`, `stalk()`, `ambush()`, `retreat()` |
| MagicSystem | Spell casting mechanics | `castSpell()`, `manageMana()`, `createEffect()` |
| CombatSystem | Melee and magical combat | `meleeAttack()`, `applyDamage()`, `checkResistance()` |
| DungeonManager | Gothic level management | `loadDungeon()`, `setupAtmosphere()`, `manageLighting()` |
| AtmosphereSystem | Mood and lighting | `updateFog()`, `flickerTorches()`, `playAmbient()` |

### Physics Integration
- **Character Controller**: Capsule-based player collision
- **Rigid Bodies**: For projectiles and physics objects
- **Static Meshes**: For level geometry collision
- **Trigger Volumes**: For interactive elements

## Audio System

### Sound Categories
- **Magic Sounds**: Spell casting, magical impacts, mana regeneration
- **Combat Audio**: Sword clashes, crossbow shots, creature roars
- **Footsteps**: Echoing steps on stone floors
- **Creature Sounds**: Growls, howls, supernatural whispers
- **Ambient Audio**: Wind through ruins, dripping water, distant thunder
- **Interactive Audio**: Door creaks, torch ignition, chest opening

### Audio Implementation
- **3D Spatial Audio**: Positioned sounds create immersive dungeon atmosphere
- **Audio Mixing**: Separate volume controls for magic, combat, ambient
- **Dynamic Range**: Distance-based attenuation with echo effects
- **Atmospheric Layering**: Multiple ambient tracks for depth

## Testing Strategy

### Unit Testing
- **Player Movement**: Verify movement calculations
- **Collision Detection**: Test magic ray casting and melee range
- **Creature AI**: Validate dark fantasy behavior states
- **Magic System**: Check spell effects and mana costs
- **Combat Mechanics**: Verify damage calculations and resistances

### Integration Testing
- **Game Loop**: Full dark fantasy gameplay cycle
- **Asset Loading**: Verify all gothic assets load correctly
- **Atmosphere System**: Test lighting and particle effects
- **Audio Integration**: Verify 3D spatial audio works correctly
- **Performance**: Frame rate with complex particle effects

### Testing Framework
```python
# Example test structure
class TestPlayerMovement(unittest.TestCase):
    def test_dungeon_navigation(self):
        # Test player moves through dungeon correctly
        
    def test_stair_climbing(self):
        # Test multi-level movement
        
class TestMagicSystem(unittest.TestCase):
    def test_spell_casting(self):
        # Test spell effect creation
        
    def test_mana_management(self):
        # Test mana consumption and regeneration
        
class TestCreatureAI(unittest.TestCase):
    def test_stalking_behavior(self):
        # Test creature stealth mechanics
```

## Performance Considerations

### Optimization Strategies
- **LOD System**: Level of detail for distant objects
- **Frustum Culling**: Only render visible objects
- **Simple Shaders**: Basic lighting for performance
- **Asset Optimization**: Compressed textures and models

### Target Performance
- **Frame Rate**: 60 FPS minimum on target hardware
- **Memory Usage**: < 512 MB RAM
- **Load Times**: < 5 seconds for level loading