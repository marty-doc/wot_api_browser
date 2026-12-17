# grinch.gui.hangar_presets.grinch_hangar_presets_reader runtime API

- Module: grinch.gui.hangar_presets.grinch_hangar_presets_reader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:11Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### grinch.gui.hangar_presets.grinch_hangar_presets_reader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DefaultPresetReader", 
    "GrinchPresetsReader", 
    "absolute_import"
  ]
}

### grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader._DefaultPresetReader__readComponents

- Kind: method
- Signature: (cls, config, presetName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "config", 
      "presetName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_reader.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader._DefaultPresetReader__readGuiHangarConfig

- Kind: method
- Signature: (cls, configPath, fullConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "configPath", 
      "fullConfig"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_reader.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader._DefaultPresetReader__readPresets

- Kind: method
- Signature: (cls, config, fullConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "config", 
      "fullConfig"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_reader.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader._DefaultPresetReader__readPresetsForQueueTypes

- Kind: method
- Signature: (cls, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "config"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_reader.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader._DefaultPresetReader__updateComponents

- Kind: method
- Signature: (baseComponents, override)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "baseComponents", 
      "override"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_reader.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader._getPreset

- Kind: method
- Signature: (cls, presetName, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "presetName", 
      "config"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_reader.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader._updateItems

- Kind: method
- Signature: (cls, items, queueType, preset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "items", 
      "queueType", 
      "preset"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_reader.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader.isDefault

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_reader.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader.readConfig

- Kind: method
- Signature: (cls, fullConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "fullConfig"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_reader.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.hangar_presets.grinch_hangar_presets_reader.GrinchPresetsReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_CONFIG_PATH"
  ], 
  "bases": [
    "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader — DECLARES_METHOD → grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader._DefaultPresetReader__readComponents (Runtime class dictionary)
- grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader — DECLARES_METHOD → grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader._DefaultPresetReader__readGuiHangarConfig (Runtime class dictionary)
- grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader — DECLARES_METHOD → grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader._DefaultPresetReader__readPresets (Runtime class dictionary)
- grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader — DECLARES_METHOD → grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader._DefaultPresetReader__readPresetsForQueueTypes (Runtime class dictionary)
- grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader — DECLARES_METHOD → grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader._DefaultPresetReader__updateComponents (Runtime class dictionary)
- grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader — DECLARES_METHOD → grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader._getPreset (Runtime class dictionary)
- grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader — DECLARES_METHOD → grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader._updateItems (Runtime class dictionary)
- grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader — DECLARES_METHOD → grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader.isDefault (Runtime class dictionary)
- grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader — DECLARES_METHOD → grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader.readConfig (Runtime class dictionary)
- grinch.gui.hangar_presets.grinch_hangar_presets_reader.DefaultPresetReader — INHERITS → gui.hangar_presets.obsolete.hangar_presets_reader.IPresetReader (Runtime class __bases__)
- grinch.gui.hangar_presets.grinch_hangar_presets_reader.GrinchPresetsReader — INHERITS → gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:11Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 11 relationships.
