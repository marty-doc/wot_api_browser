# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/sound_constants.py
- Source type: loose
- Package: 
- SHA-1: e25737ee69f218148346ce980f6f999bb08c2e2a
- Status: **SOURCE_PARSED**
- Module: sound_constants

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- SOUNDS — class (line 6)
  - Bases: CONST_CONTAINER
- SOUNDS.COMMON_SOUND_SPACE — assignment (line 7)
- SOUNDS.STATE_PLACE — assignment (line 8)
- SOUNDS.STATE_PLACE_TASKS — assignment (line 9)
- SOUNDS.ENTER — assignment (line 10)
- SOUNDS.EXIT — assignment (line 11)
- TASKS_SOUND_SPACE — assignment (line 14)

## Imports and inheritance

- sound_constants -> __future__ (IMPORTS, line 2)
- sound_constants -> sound_gui_manager (IMPORTS, line 3)
- sound_constants -> shared_utils (IMPORTS, line 4)
- sound_constants.SOUNDS -> CONST_CONTAINER (INHERITS, line 6)

## Function and method calls

- sound_constants -> CommonSoundSpaceSettings (line 14)

## Attribute access

- SOUNDS.COMMON_SOUND_SPACE [LOAD] (line 14)
- SOUNDS.STATE_PLACE [LOAD] (line 14)
- SOUNDS.STATE_PLACE_TASKS [LOAD] (line 14)
- SOUNDS.ENTER [LOAD] (line 14)
- SOUNDS.EXIT [LOAD] (line 14)

## Control flow and exception handling


## Name references

- CommonSoundSpaceSettings in sound_constants (line 14)
- SOUNDS in sound_constants (line 14)
- SOUNDS in sound_constants (line 14)
- SOUNDS in sound_constants (line 14)
- SOUNDS in sound_constants (line 14)
- SOUNDS in sound_constants (line 14)
- True in sound_constants (line 14)
