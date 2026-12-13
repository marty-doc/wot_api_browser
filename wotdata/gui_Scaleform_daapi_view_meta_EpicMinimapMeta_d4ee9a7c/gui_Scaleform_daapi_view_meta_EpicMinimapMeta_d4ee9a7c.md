# gui.Scaleform.daapi.view.meta.EpicMinimapMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.EpicMinimapMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:45Z
- Symbols: 39
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "EpicMinimapMeta", 
    "MinimapComponent"
  ]
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "as_setMapDimensionsS", 
    "as_setMapShortcutKeyCodeS", 
    "as_setZoomModeS", 
    "as_updateSectorStateStatsS", 
    "onZoomModeChanged"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
  ]
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta.as_setMapDimensionsS

- Kind: method
- Signature: (self, widthPx, heightPx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta.as_setMapShortcutKeyCodeS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta.as_setZoomModeS

- Kind: method
- Signature: (self, mode, modeText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta.as_updateSectorStateStatsS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta.onZoomModeChanged

- Kind: method
- Signature: (self, change)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent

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

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._MinimapComponent__createComponent

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._MinimapComponent__destroyComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._MinimapComponent__logEntryError

- Kind: method
- Signature: (self, entryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._createFlashComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._getFlashName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._getMinimapSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._getMinimapTexture

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._processMinimapSize

- Kind: method
- Signature: (self, minSize, maxSize)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._setupPlugins

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.addEntry

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.applyNewSize

- Kind: method
- Signature: (self, sizeIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.canChangeAlpha

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.delEntry

- Kind: method
- Signature: (self, entryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.getBoundingBox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.getCellIdFromPosition

- Kind: method
- Signature: (self, position, boundingBox)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.getCellName

- Kind: method
- Signature: (self, cellId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.getComponent

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.getImagePath

- Kind: method
- Signature: (cls, minimapTexture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.getMinimapDimensions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.getPlugin

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.getPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.hasMinimapGrid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.invoke

- Kind: method
- Signature: (self, entryID, *signature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.isModalViewShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.move

- Kind: method
- Signature: (self, entryID, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.onMinimapClicked

- Kind: method
- Signature: (self, x, y, buttonIdx, mapScaleIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.playSound2D

- Kind: method
- Signature: (self, soundID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.setActive

- Kind: method
- Signature: (self, entryID, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

### gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.setMatrix

- Kind: method
- Signature: (self, entryID, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta.as_setMapDimensionsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta.as_setMapShortcutKeyCodeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta.as_setZoomModeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta.as_updateSectorStateStatsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta.onZoomModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._MinimapComponent__createComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._MinimapComponent__destroyComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._MinimapComponent__logEntryError (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._createFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._getFlashName (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._getMinimapSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._getMinimapTexture (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._processMinimapSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent._setupPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.addEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.applyNewSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.canChangeAlpha (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.delEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.getBoundingBox (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.getCellIdFromPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.getCellName (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.getComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.getImagePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.getMinimapDimensions (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.getPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.getPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.hasMinimapGrid (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.invoke (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.isModalViewShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.move (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.onMinimapClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.playSound2D (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent.setMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.EpicMinimapMeta.MinimapComponent — INHERITS → gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:45Z | runtime_introspection | Read-only REPL inventory: 39 symbols and 39 relationships.
