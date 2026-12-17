# last_stand.gui.hangar_presets.ls_presets_reader runtime API

- Module: last_stand.gui.hangar_presets.ls_presets_reader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:59:38Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### last_stand.gui.hangar_presets.ls_presets_reader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DefaultPresetReader", 
    "LSPresetsReader", 
    "absolute_import"
  ]
}

### last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader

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

### last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader._DefaultPresetReader__readComponents

- Kind: method
- Signature: (cls, config, presetName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader", 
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

### last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader._DefaultPresetReader__readGuiHangarConfig

- Kind: method
- Signature: (cls, configPath, fullConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader", 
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

### last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader._DefaultPresetReader__readPresets

- Kind: method
- Signature: (cls, config, fullConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader", 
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

### last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader._DefaultPresetReader__readPresetsForQueueTypes

- Kind: method
- Signature: (cls, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader", 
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

### last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader._DefaultPresetReader__updateComponents

- Kind: method
- Signature: (baseComponents, override)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader", 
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

### last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader._getPreset

- Kind: method
- Signature: (cls, presetName, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader", 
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

### last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader._updateItems

- Kind: method
- Signature: (cls, items, queueType, preset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader", 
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

### last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader.isDefault

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader", 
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

### last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader.readConfig

- Kind: method
- Signature: (cls, fullConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader", 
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

### last_stand.gui.hangar_presets.ls_presets_reader.LSPresetsReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CONFIG_PATH", 
    "isDefault"
  ], 
  "bases": [
    "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader"
  ]
}

### last_stand.gui.hangar_presets.ls_presets_reader.LSPresetsReader.isDefault

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.hangar_presets.ls_presets_reader.LSPresetsReader", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/hangar_presets/ls_presets_reader.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader — DECLARES_METHOD → last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader._DefaultPresetReader__readComponents (Runtime class dictionary)
- last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader — DECLARES_METHOD → last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader._DefaultPresetReader__readGuiHangarConfig (Runtime class dictionary)
- last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader — DECLARES_METHOD → last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader._DefaultPresetReader__readPresets (Runtime class dictionary)
- last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader — DECLARES_METHOD → last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader._DefaultPresetReader__readPresetsForQueueTypes (Runtime class dictionary)
- last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader — DECLARES_METHOD → last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader._DefaultPresetReader__updateComponents (Runtime class dictionary)
- last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader — DECLARES_METHOD → last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader._getPreset (Runtime class dictionary)
- last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader — DECLARES_METHOD → last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader._updateItems (Runtime class dictionary)
- last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader — DECLARES_METHOD → last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader.isDefault (Runtime class dictionary)
- last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader — DECLARES_METHOD → last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader.readConfig (Runtime class dictionary)
- last_stand.gui.hangar_presets.ls_presets_reader.DefaultPresetReader — INHERITS → gui.hangar_presets.obsolete.hangar_presets_reader.IPresetReader (Runtime class __bases__)
- last_stand.gui.hangar_presets.ls_presets_reader.LSPresetsReader — DECLARES_METHOD → last_stand.gui.hangar_presets.ls_presets_reader.LSPresetsReader.isDefault (Runtime class dictionary)
- last_stand.gui.hangar_presets.ls_presets_reader.LSPresetsReader — INHERITS → gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:59:38Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 12 relationships.
