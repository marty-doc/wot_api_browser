# gui.hangar_presets.obsolete.hangar_presets_reader runtime API

- Module: gui.hangar_presets.obsolete.hangar_presets_reader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:44Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### gui.hangar_presets.obsolete.hangar_presets_reader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DefaultPresetReader", 
    "DefaultSubPresetReader", 
    "HangarGuiPreset", 
    "HangarGuiSettings", 
    "IPresetReader", 
    "PresetSettings", 
    "ResMgr", 
    "SoftException", 
    "SpecBattlePresetReader", 
    "_ERR_TEMPLATE"
  ]
}

### gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader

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

### gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader._DefaultPresetReader__readComponents

- Kind: method
- Signature: (cls, config, presetName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader", 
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

### gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader._DefaultPresetReader__readGuiHangarConfig

- Kind: method
- Signature: (cls, configPath, fullConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader", 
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

### gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader._DefaultPresetReader__readPresets

- Kind: method
- Signature: (cls, config, fullConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader", 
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

### gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader._DefaultPresetReader__readPresetsForQueueTypes

- Kind: method
- Signature: (cls, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader", 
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

### gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader._DefaultPresetReader__updateComponents

- Kind: method
- Signature: (baseComponents, override)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader", 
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

### gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader._getPreset

- Kind: method
- Signature: (cls, presetName, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader", 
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

### gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader._updateItems

- Kind: method
- Signature: (cls, items, queueType, preset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader", 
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

### gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader.isDefault

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader", 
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

### gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader.readConfig

- Kind: method
- Signature: (cls, fullConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader", 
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

### gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SUB_TYPES_KEY", 
    "_getPreset", 
    "_updateItems", 
    "isDefault"
  ], 
  "bases": [
    "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader"
  ]
}

### gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader._getPreset

- Kind: method
- Signature: (cls, presetName, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "presetName", 
      "config"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_reader.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader._updateItems

- Kind: method
- Signature: (cls, items, queueType, preset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader", 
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
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader.isDefault

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_reader.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

HangarGuiPreset(visibleComponents, hiddenComponents)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "hiddenComponents", 
    "visibleComponents"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new HangarGuiPreset object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new HangarGuiPreset object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset.hiddenComponents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset"
}

### gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset.visibleComponents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset"
}

### gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

HangarGuiSettings(presets, modes)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "modes", 
    "presets"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new HangarGuiSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new HangarGuiSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings.modes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings"
}

### gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings.presets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings"
}

### gui.hangar_presets.obsolete.hangar_presets_reader.IPresetReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "isDefault", 
    "readConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_presets.obsolete.hangar_presets_reader.IPresetReader.isDefault

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.IPresetReader", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_reader.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_reader.IPresetReader.readConfig

- Kind: method
- Signature: (cls, fullConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.IPresetReader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "fullConfig"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_reader.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PresetSettings(type, layout, isChangeable)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isChangeable", 
    "layout", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PresetSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PresetSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings.isChangeable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings"
}

### gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings.layout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings"
}

### gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings"
}

### gui.hangar_presets.obsolete.hangar_presets_reader.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.hangar_presets.obsolete.hangar_presets_reader.SpecBattlePresetReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CONFIG_PATH", 
    "_SUB_TYPES_KEY"
  ], 
  "bases": [
    "gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader"
  ]
}

### gui.hangar_presets.obsolete.hangar_presets_reader._ERR_TEMPLATE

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

- gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader._DefaultPresetReader__readComponents (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader._DefaultPresetReader__readGuiHangarConfig (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader._DefaultPresetReader__readPresets (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader._DefaultPresetReader__readPresetsForQueueTypes (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader._DefaultPresetReader__updateComponents (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader._getPreset (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader._updateItems (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader.isDefault (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader.readConfig (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader — INHERITS → gui.hangar_presets.obsolete.hangar_presets_reader.IPresetReader (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader._getPreset (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader._updateItems (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader.isDefault (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader — INHERITS → gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset._asdict (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset._make (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset._replace (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset — DECLARES_PROPERTY → gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset.hiddenComponents (Runtime property descriptor)
- gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset — DECLARES_PROPERTY → gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset.visibleComponents (Runtime property descriptor)
- gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiPreset — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings._asdict (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings._make (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings._replace (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings — DECLARES_PROPERTY → gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings.modes (Runtime property descriptor)
- gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings — DECLARES_PROPERTY → gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings.presets (Runtime property descriptor)
- gui.hangar_presets.obsolete.hangar_presets_reader.HangarGuiSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_reader.IPresetReader — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_reader.IPresetReader.isDefault (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.IPresetReader — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_reader.IPresetReader.readConfig (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.IPresetReader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings._asdict (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings._make (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings._replace (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings — DECLARES_PROPERTY → gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings.isChangeable (Runtime property descriptor)
- gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings — DECLARES_PROPERTY → gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings.layout (Runtime property descriptor)
- gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings — DECLARES_PROPERTY → gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings.type (Runtime property descriptor)
- gui.hangar_presets.obsolete.hangar_presets_reader.PresetSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_reader.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_reader.SpecBattlePresetReader — INHERITS → gui.hangar_presets.obsolete.hangar_presets_reader.DefaultSubPresetReader (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_reader — IMPORTS → ResMgr (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:44Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 39 relationships.
