# frontline.gui.hangar_presets.frontline_presets_reader runtime API

- Module: frontline.gui.hangar_presets.frontline_presets_reader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:36Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### frontline.gui.hangar_presets.frontline_presets_reader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DefaultPresetReader", 
    "FrontlinePresetsReader", 
    "absolute_import"
  ]
}

### frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader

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

### frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader._DefaultPresetReader__readComponents

- Kind: method
- Signature: (cls, config, presetName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader"
}

### frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader._DefaultPresetReader__readGuiHangarConfig

- Kind: method
- Signature: (cls, configPath, fullConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader"
}

### frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader._DefaultPresetReader__readPresets

- Kind: method
- Signature: (cls, config, fullConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader"
}

### frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader._DefaultPresetReader__readPresetsForQueueTypes

- Kind: method
- Signature: (cls, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader"
}

### frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader._DefaultPresetReader__updateComponents

- Kind: method
- Signature: (baseComponents, override)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader"
}

### frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader._getPreset

- Kind: method
- Signature: (cls, presetName, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader"
}

### frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader._updateItems

- Kind: method
- Signature: (cls, items, queueType, preset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader"
}

### frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader.isDefault

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader"
}

### frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader.readConfig

- Kind: method
- Signature: (cls, fullConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader"
}

### frontline.gui.hangar_presets.frontline_presets_reader.FrontlinePresetsReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_CONFIG_PATH", 
    "isDefault"
  ], 
  "bases": [
    "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader"
  ]
}

### frontline.gui.hangar_presets.frontline_presets_reader.FrontlinePresetsReader.isDefault

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.hangar_presets.frontline_presets_reader.FrontlinePresetsReader"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader._DefaultPresetReader__readComponents (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader._DefaultPresetReader__readGuiHangarConfig (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader._DefaultPresetReader__readPresets (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader._DefaultPresetReader__readPresetsForQueueTypes (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader._DefaultPresetReader__updateComponents (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader._getPreset (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader._updateItems (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader.isDefault (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader.readConfig (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_presets_reader.DefaultPresetReader — INHERITS → gui.hangar_presets.obsolete.hangar_presets_reader.IPresetReader (Runtime class __bases__)
- frontline.gui.hangar_presets.frontline_presets_reader.FrontlinePresetsReader — DECLARES_METHOD → frontline.gui.hangar_presets.frontline_presets_reader.FrontlinePresetsReader.isDefault (Runtime class dictionary)
- frontline.gui.hangar_presets.frontline_presets_reader.FrontlinePresetsReader — INHERITS → gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:36Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 12 relationships.
