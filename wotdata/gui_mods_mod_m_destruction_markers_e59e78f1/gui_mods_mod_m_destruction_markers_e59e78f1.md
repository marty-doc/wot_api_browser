# gui.mods.mod_m_destruction_markers runtime API

- Module: gui.mods.mod_m_destruction_markers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:29Z
- Symbols: 70
- Resources: 0

## Runtime symbols

### gui.mods.mod_m_destruction_markers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "AreaDestructibles", 
    "BigWorld", 
    "MARKER_BIT_MASK", 
    "MARKER_DURATION", 
    "MARKER_HEIGHT_OFFSET", 
    "MARKER_STYLE", 
    "MINIMAP_MARKER_CONTAINER", 
    "MINIMAP_MARKER_ENABLED", 
    "MINIMAP_MARKER_SCALE", 
    "MINIMAP_MARKER_TYPE", 
    "Math", 
    "MinimapComponent", 
    "MinimapSettings", 
    "SOUND_ENABLED", 
    "SOUND_EVENT", 
    "SoundGroups", 
    "UPDATE_INTERVAL", 
    "WORLD_MARKER_ENABLED", 
    "_SETTERS", 
    "_as_position", 
    "_cached_minimap_component", 
    "_clear_battle_state", 
    "_create_minimap_marker", 
    "_delete_minimap_marker", 
    "_enabled", 
    "_find_ground_position", 
    "_get_area_marker_controller", 
    "_get_minimap_component", 
    "_inside_minimap_bounds", 
    "_install", 
    "_loop_callback", 
    "_make_setter_wrapper", 
    "_markers", 
    "_next_marker_key", 
    "_on_new_destruction", 
    "_patch_area_destructibles", 
    "_patch_battle_lifecycle", 
    "_play_marker_sound", 
    "_seen_destructions", 
    "_show_chunk_marker", 
    "_start_loop", 
    "_stop_loop", 
    "_tick", 
    "create_world_marker", 
    "delete_all_world_markers", 
    "delete_world_marker", 
    "minimap_utils"
  ]
}

### gui.mods.mod_m_destruction_markers.MARKER_BIT_MASK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.mods.mod_m_destruction_markers.MARKER_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_m_destruction_markers.MARKER_HEIGHT_OFFSET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_m_destruction_markers.MARKER_STYLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.mods.mod_m_destruction_markers.MINIMAP_MARKER_CONTAINER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.mods.mod_m_destruction_markers.MINIMAP_MARKER_ENABLED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.mods.mod_m_destruction_markers.MINIMAP_MARKER_SCALE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_m_destruction_markers.MINIMAP_MARKER_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.mods.mod_m_destruction_markers.MinimapComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_MinimapComponent__createComponent", 
    "_MinimapComponent__destroyComponent", 
    "_MinimapComponent__logEntryError", 
    "_createFlashComponent", 
    "_dispose", 
    "_getFlashName", 
    "_getMinimapSize", 
    "_getMinimapTexture", 
    "_populate", 
    "_processMinimapSize", 
    "_setupPlugins", 
    "addEntry", 
    "applyNewSize", 
    "canChangeAlpha", 
    "delEntry", 
    "getBoundingBox", 
    "getCellIdFromPosition", 
    "getCellName", 
    "getComponent", 
    "getImagePath", 
    "getMinimapDimensions", 
    "getPlugin", 
    "getPlugins", 
    "hasMinimapGrid", 
    "invoke", 
    "isModalViewShown", 
    "move", 
    "onMinimapClicked", 
    "playSound2D", 
    "sessionProvider", 
    "setActive", 
    "setMatrix"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta", 
    "gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent"
  ]
}

### gui.mods.mod_m_destruction_markers.MinimapComponent._MinimapComponent__createComponent

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

### gui.mods.mod_m_destruction_markers.MinimapComponent._MinimapComponent__destroyComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

### gui.mods.mod_m_destruction_markers.MinimapComponent._MinimapComponent__logEntryError

- Kind: method
- Signature: (self, entryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

### gui.mods.mod_m_destruction_markers.MinimapComponent._createFlashComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

### gui.mods.mod_m_destruction_markers.MinimapComponent._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

### gui.mods.mod_m_destruction_markers.MinimapComponent._getFlashName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

### gui.mods.mod_m_destruction_markers.MinimapComponent._getMinimapSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

### gui.mods.mod_m_destruction_markers.MinimapComponent._getMinimapTexture

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

### gui.mods.mod_m_destruction_markers.MinimapComponent._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

### gui.mods.mod_m_destruction_markers.MinimapComponent._processMinimapSize

- Kind: method
- Signature: (self, minSize, maxSize)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

### gui.mods.mod_m_destruction_markers.MinimapComponent._setupPlugins

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

### gui.mods.mod_m_destruction_markers.MinimapComponent.addEntry

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

### gui.mods.mod_m_destruction_markers.MinimapComponent.applyNewSize

- Kind: method
- Signature: (self, sizeIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

### gui.mods.mod_m_destruction_markers.MinimapComponent.canChangeAlpha

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

### gui.mods.mod_m_destruction_markers.MinimapComponent.delEntry

- Kind: method
- Signature: (self, entryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

### gui.mods.mod_m_destruction_markers.MinimapComponent.getBoundingBox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

### gui.mods.mod_m_destruction_markers.MinimapComponent.getCellIdFromPosition

- Kind: method
- Signature: (self, position, boundingBox)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

### gui.mods.mod_m_destruction_markers.MinimapComponent.getCellName

- Kind: method
- Signature: (self, cellId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

### gui.mods.mod_m_destruction_markers.MinimapComponent.getComponent

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

### gui.mods.mod_m_destruction_markers.MinimapComponent.getImagePath

- Kind: method
- Signature: (cls, minimapTexture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

### gui.mods.mod_m_destruction_markers.MinimapComponent.getMinimapDimensions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

### gui.mods.mod_m_destruction_markers.MinimapComponent.getPlugin

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

### gui.mods.mod_m_destruction_markers.MinimapComponent.getPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

### gui.mods.mod_m_destruction_markers.MinimapComponent.hasMinimapGrid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

### gui.mods.mod_m_destruction_markers.MinimapComponent.invoke

- Kind: method
- Signature: (self, entryID, *signature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

### gui.mods.mod_m_destruction_markers.MinimapComponent.isModalViewShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

### gui.mods.mod_m_destruction_markers.MinimapComponent.move

- Kind: method
- Signature: (self, entryID, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

### gui.mods.mod_m_destruction_markers.MinimapComponent.onMinimapClicked

- Kind: method
- Signature: (self, x, y, buttonIdx, mapScaleIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

### gui.mods.mod_m_destruction_markers.MinimapComponent.playSound2D

- Kind: method
- Signature: (self, soundID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

### gui.mods.mod_m_destruction_markers.MinimapComponent.setActive

- Kind: method
- Signature: (self, entryID, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

### gui.mods.mod_m_destruction_markers.MinimapComponent.setMatrix

- Kind: method
- Signature: (self, entryID, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

### gui.mods.mod_m_destruction_markers.SOUND_ENABLED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.mods.mod_m_destruction_markers.SOUND_EVENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.mods.mod_m_destruction_markers.UPDATE_INTERVAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_m_destruction_markers.WORLD_MARKER_ENABLED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.mods.mod_m_destruction_markers._as_position

- Kind: function
- Signature: (position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_destruction_markers._cached_minimap_component

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.mods.mod_m_destruction_markers._clear_battle_state

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_destruction_markers._create_minimap_marker

- Kind: function
- Signature: (position, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_destruction_markers._delete_minimap_marker

- Kind: function
- Signature: (minimap, handle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_destruction_markers._enabled

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.mods.mod_m_destruction_markers._find_ground_position

- Kind: function
- Signature: (space_id, world_position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_destruction_markers._get_area_marker_controller

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_destruction_markers._get_minimap_component

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_destruction_markers._inside_minimap_bounds

- Kind: function
- Signature: (minimap, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_destruction_markers._install

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_destruction_markers._loop_callback

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.mods.mod_m_destruction_markers._make_setter_wrapper

- Kind: function
- Signature: (original, previous_attr, method_name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_destruction_markers._next_marker_key

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.mods.mod_m_destruction_markers._on_new_destruction

- Kind: function
- Signature: (entity, previous_attr, method_name, original, args, kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_destruction_markers._patch_area_destructibles

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_destruction_markers._patch_battle_lifecycle

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_destruction_markers._play_marker_sound

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_destruction_markers._show_chunk_marker

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_destruction_markers._start_loop

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_destruction_markers._stop_loop

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_destruction_markers._tick

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_destruction_markers.create_world_marker

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_destruction_markers.delete_all_world_markers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_destruction_markers.delete_world_marker

- Kind: function
- Signature: (marker_key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.mods.mod_m_destruction_markers.MinimapComponent — DECLARES_METHOD → gui.mods.mod_m_destruction_markers.MinimapComponent._MinimapComponent__createComponent (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent — DECLARES_METHOD → gui.mods.mod_m_destruction_markers.MinimapComponent._MinimapComponent__destroyComponent (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent — DECLARES_METHOD → gui.mods.mod_m_destruction_markers.MinimapComponent._MinimapComponent__logEntryError (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent — DECLARES_METHOD → gui.mods.mod_m_destruction_markers.MinimapComponent._createFlashComponent (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent — DECLARES_METHOD → gui.mods.mod_m_destruction_markers.MinimapComponent._dispose (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent — DECLARES_METHOD → gui.mods.mod_m_destruction_markers.MinimapComponent._getFlashName (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent — DECLARES_METHOD → gui.mods.mod_m_destruction_markers.MinimapComponent._getMinimapSize (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent — DECLARES_METHOD → gui.mods.mod_m_destruction_markers.MinimapComponent._getMinimapTexture (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent — DECLARES_METHOD → gui.mods.mod_m_destruction_markers.MinimapComponent._populate (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent — DECLARES_METHOD → gui.mods.mod_m_destruction_markers.MinimapComponent._processMinimapSize (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent — DECLARES_METHOD → gui.mods.mod_m_destruction_markers.MinimapComponent._setupPlugins (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent — DECLARES_METHOD → gui.mods.mod_m_destruction_markers.MinimapComponent.addEntry (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent — DECLARES_METHOD → gui.mods.mod_m_destruction_markers.MinimapComponent.applyNewSize (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent — DECLARES_METHOD → gui.mods.mod_m_destruction_markers.MinimapComponent.canChangeAlpha (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent — DECLARES_METHOD → gui.mods.mod_m_destruction_markers.MinimapComponent.delEntry (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent — DECLARES_METHOD → gui.mods.mod_m_destruction_markers.MinimapComponent.getBoundingBox (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent — DECLARES_METHOD → gui.mods.mod_m_destruction_markers.MinimapComponent.getCellIdFromPosition (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent — DECLARES_METHOD → gui.mods.mod_m_destruction_markers.MinimapComponent.getCellName (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent — DECLARES_METHOD → gui.mods.mod_m_destruction_markers.MinimapComponent.getComponent (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent — DECLARES_METHOD → gui.mods.mod_m_destruction_markers.MinimapComponent.getImagePath (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent — DECLARES_METHOD → gui.mods.mod_m_destruction_markers.MinimapComponent.getMinimapDimensions (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent — DECLARES_METHOD → gui.mods.mod_m_destruction_markers.MinimapComponent.getPlugin (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent — DECLARES_METHOD → gui.mods.mod_m_destruction_markers.MinimapComponent.getPlugins (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent — DECLARES_METHOD → gui.mods.mod_m_destruction_markers.MinimapComponent.hasMinimapGrid (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent — DECLARES_METHOD → gui.mods.mod_m_destruction_markers.MinimapComponent.invoke (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent — DECLARES_METHOD → gui.mods.mod_m_destruction_markers.MinimapComponent.isModalViewShown (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent — DECLARES_METHOD → gui.mods.mod_m_destruction_markers.MinimapComponent.move (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent — DECLARES_METHOD → gui.mods.mod_m_destruction_markers.MinimapComponent.onMinimapClicked (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent — DECLARES_METHOD → gui.mods.mod_m_destruction_markers.MinimapComponent.playSound2D (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent — DECLARES_METHOD → gui.mods.mod_m_destruction_markers.MinimapComponent.setActive (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent — DECLARES_METHOD → gui.mods.mod_m_destruction_markers.MinimapComponent.setMatrix (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent (Runtime class __bases__)
- gui.mods.mod_m_destruction_markers.MinimapComponent — INHERITS → gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta (Runtime class __bases__)
- gui.mods.mod_m_destruction_markers — IMPORTS → AreaDestructibles (Runtime module namespace reference)
- gui.mods.mod_m_destruction_markers — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.mods.mod_m_destruction_markers — IMPORTS → Math (Runtime module namespace reference)
- gui.mods.mod_m_destruction_markers — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.mods.mod_m_destruction_markers — IMPORTS → gui.Scaleform.daapi.view.battle.shared.minimap.settings (Runtime module namespace reference)
- gui.mods.mod_m_destruction_markers — IMPORTS → gui.battle_control.minimap_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:29Z | runtime_introspection | Read-only REPL inventory: 70 symbols and 39 relationships.
