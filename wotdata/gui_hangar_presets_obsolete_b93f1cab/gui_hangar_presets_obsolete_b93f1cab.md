# gui.hangar_presets.obsolete runtime API

- Module: gui.hangar_presets.obsolete
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:27Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### gui.hangar_presets.obsolete

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "DefaultPresetReader", 
    "SpecBattlePresetReader", 
    "hangar_gui_config", 
    "hangar_gui_helpers", 
    "hangar_gui_sf_controller", 
    "hangar_presets_getters", 
    "hangar_presets_reader", 
    "registerHangarPresetsReader"
  ]
}

### gui.hangar_presets.obsolete.DefaultPresetReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_CONFIG_PATH", 
    "_DefaultPresetReader__readComponents", 
    "_DefaultPresetReader__readGuiHangarConfig", 
    "_DefaultPresetReader__readPresets", 
    "_DefaultPresetReader__readPresetsForQueueTypes", 
    "_DefaultPresetReader__updateComponents", 
    "_getPreset", 
    "_updateItems", 
    "isDefault", 
    "readConfig"
  ], 
  "bases": [
    "gui.hangar_presets.obsolete.hangar_presets_reader.IPresetReader"
  ]
}

### gui.hangar_presets.obsolete.DefaultPresetReader._DefaultPresetReader__readComponents

- Kind: method
- Signature: (cls, config, presetName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.DefaultPresetReader"
}

### gui.hangar_presets.obsolete.DefaultPresetReader._DefaultPresetReader__readGuiHangarConfig

- Kind: method
- Signature: (cls, configPath, fullConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.DefaultPresetReader"
}

### gui.hangar_presets.obsolete.DefaultPresetReader._DefaultPresetReader__readPresets

- Kind: method
- Signature: (cls, config, fullConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.DefaultPresetReader"
}

### gui.hangar_presets.obsolete.DefaultPresetReader._DefaultPresetReader__readPresetsForQueueTypes

- Kind: method
- Signature: (cls, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.DefaultPresetReader"
}

### gui.hangar_presets.obsolete.DefaultPresetReader._DefaultPresetReader__updateComponents

- Kind: method
- Signature: (baseComponents, override)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.DefaultPresetReader"
}

### gui.hangar_presets.obsolete.DefaultPresetReader._getPreset

- Kind: method
- Signature: (cls, presetName, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.DefaultPresetReader"
}

### gui.hangar_presets.obsolete.DefaultPresetReader._updateItems

- Kind: method
- Signature: (cls, items, queueType, preset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.DefaultPresetReader"
}

### gui.hangar_presets.obsolete.DefaultPresetReader.isDefault

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.DefaultPresetReader"
}

### gui.hangar_presets.obsolete.DefaultPresetReader.readConfig

- Kind: method
- Signature: (cls, fullConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.DefaultPresetReader"
}

### gui.hangar_presets.obsolete.SpecBattlePresetReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_CONFIG_PATH", 
    "_SUB_TYPES_KEY"
  ], 
  "bases": [
    "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader"
  ]
}

### gui.hangar_presets.obsolete.registerHangarPresetsReader

- Kind: function
- Signature: (reader)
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

- gui.hangar_presets.obsolete.DefaultPresetReader — DECLARES_METHOD → gui.hangar_presets.obsolete.DefaultPresetReader._DefaultPresetReader__readComponents (Runtime class dictionary)
- gui.hangar_presets.obsolete.DefaultPresetReader — DECLARES_METHOD → gui.hangar_presets.obsolete.DefaultPresetReader._DefaultPresetReader__readGuiHangarConfig (Runtime class dictionary)
- gui.hangar_presets.obsolete.DefaultPresetReader — DECLARES_METHOD → gui.hangar_presets.obsolete.DefaultPresetReader._DefaultPresetReader__readPresets (Runtime class dictionary)
- gui.hangar_presets.obsolete.DefaultPresetReader — DECLARES_METHOD → gui.hangar_presets.obsolete.DefaultPresetReader._DefaultPresetReader__readPresetsForQueueTypes (Runtime class dictionary)
- gui.hangar_presets.obsolete.DefaultPresetReader — DECLARES_METHOD → gui.hangar_presets.obsolete.DefaultPresetReader._DefaultPresetReader__updateComponents (Runtime class dictionary)
- gui.hangar_presets.obsolete.DefaultPresetReader — DECLARES_METHOD → gui.hangar_presets.obsolete.DefaultPresetReader._getPreset (Runtime class dictionary)
- gui.hangar_presets.obsolete.DefaultPresetReader — DECLARES_METHOD → gui.hangar_presets.obsolete.DefaultPresetReader._updateItems (Runtime class dictionary)
- gui.hangar_presets.obsolete.DefaultPresetReader — DECLARES_METHOD → gui.hangar_presets.obsolete.DefaultPresetReader.isDefault (Runtime class dictionary)
- gui.hangar_presets.obsolete.DefaultPresetReader — DECLARES_METHOD → gui.hangar_presets.obsolete.DefaultPresetReader.readConfig (Runtime class dictionary)
- gui.hangar_presets.obsolete.DefaultPresetReader — INHERITS → gui.hangar_presets.obsolete.hangar_presets_reader.IPresetReader (Runtime class __bases__)
- gui.hangar_presets.obsolete.SpecBattlePresetReader — INHERITS → gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader (Runtime class __bases__)
- gui.hangar_presets.obsolete — IMPORTS → gui.hangar_presets.obsolete.hangar_gui_config (Runtime module namespace reference)
- gui.hangar_presets.obsolete — IMPORTS → gui.hangar_presets.obsolete.hangar_gui_helpers (Runtime module namespace reference)
- gui.hangar_presets.obsolete — IMPORTS → gui.hangar_presets.obsolete.hangar_gui_sf_controller (Runtime module namespace reference)
- gui.hangar_presets.obsolete — IMPORTS → gui.hangar_presets.obsolete.hangar_presets_getters (Runtime module namespace reference)
- gui.hangar_presets.obsolete — IMPORTS → gui.hangar_presets.obsolete.hangar_presets_reader (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:15Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 16 relationships.
