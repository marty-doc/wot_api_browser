# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/lobby/store/browser/sound_constants.pyc
- Source type: loose
- Package: 
- SHA-1: b3969592894f41405fde4859e610a3178c87185f
- Status: **BYTECODE_DECOMPILED**
- Module: sound_constants

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- SOUNDS — class (line 6)
  - Bases: CONST_CONTAINER
- SOUNDS.COMMON_SOUND_SPACE — assignment (line 7)
- SOUNDS.VEHICLE_PREVIEW_SOUND_SPACE — assignment (line 8)
- SOUNDS.STATE_PLACE — assignment (line 9)
- SOUNDS.STATE_PLACE_SHOP — assignment (line 10)
- SOUNDS.STATE_PLACE_VEHICLE_PREVIEW — assignment (line 11)
- SOUNDS.ENTER — assignment (line 12)
- SOUNDS.EXIT — assignment (line 13)
- SHOP_SOUND_SPACE — assignment (line 16)
- SHOP_PREVIEW_SOUND_SPACE — assignment (line 17)

## Imports and inheritance

- sound_constants -> __future__ (IMPORTS, line 2)
- sound_constants -> sound_gui_manager (IMPORTS, line 3)
- sound_constants -> shared_utils (IMPORTS, line 4)
- sound_constants.SOUNDS -> CONST_CONTAINER (INHERITS, line 6)

## Function and method calls

- sound_constants -> CommonSoundSpaceSettings (line 16)
- sound_constants -> CommonSoundSpaceSettings (line 17)

## Attribute access

- SOUNDS.COMMON_SOUND_SPACE [LOAD] (line 16)
- SOUNDS.STATE_PLACE [LOAD] (line 16)
- SOUNDS.STATE_PLACE_SHOP [LOAD] (line 16)
- SOUNDS.ENTER [LOAD] (line 16)
- SOUNDS.EXIT [LOAD] (line 16)
- SOUNDS.VEHICLE_PREVIEW_SOUND_SPACE [LOAD] (line 17)
- SOUNDS.STATE_PLACE [LOAD] (line 17)
- SOUNDS.STATE_PLACE_VEHICLE_PREVIEW [LOAD] (line 17)
- SOUNDS.COMMON_SOUND_SPACE [LOAD] (line 17)

## Control flow and exception handling


## Name references

- CommonSoundSpaceSettings in sound_constants (line 16)
- SOUNDS in sound_constants (line 16)
- SOUNDS in sound_constants (line 16)
- SOUNDS in sound_constants (line 16)
- True in sound_constants (line 16)
- SOUNDS in sound_constants (line 16)
- SOUNDS in sound_constants (line 16)
- CommonSoundSpaceSettings in sound_constants (line 17)
- SOUNDS in sound_constants (line 17)
- SOUNDS in sound_constants (line 17)
- SOUNDS in sound_constants (line 17)
- True in sound_constants (line 17)
- SOUNDS in sound_constants (line 17)
