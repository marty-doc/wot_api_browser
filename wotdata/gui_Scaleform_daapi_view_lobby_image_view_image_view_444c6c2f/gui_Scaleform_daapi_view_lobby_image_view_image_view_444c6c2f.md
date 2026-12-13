# gui.Scaleform.daapi.view.lobby.image_view.image_view runtime API

- Module: gui.Scaleform.daapi.view.lobby.image_view.image_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:16Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.image_view.image_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "HANGAR_FILTERED_SOUND_SPACE", 
    "ImageView", 
    "ImageViewMeta", 
    "_IMAGE_ROOT_PATH", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.lobby.image_view.image_view.HANGAR_FILTERED_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_populate", 
    "onClose", 
    "setBgPath"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ImageViewMeta.ImageViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageView"
}

### gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageView.onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageView"
}

### gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageView.setBgPath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageView"
}

### gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setBgPathS", 
    "onClose"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageViewMeta.as_setBgPathS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageViewMeta"
}

### gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageViewMeta.onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageViewMeta"
}

### gui.Scaleform.daapi.view.lobby.image_view.image_view._IMAGE_ROOT_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageViewMeta.as_setBgPathS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageViewMeta.onClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageViewMeta — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageView.onClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageView.setBgPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageView — INHERITS → gui.Scaleform.daapi.view.meta.ImageViewMeta.ImageViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.image_view.image_view — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:16Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 8 relationships.
