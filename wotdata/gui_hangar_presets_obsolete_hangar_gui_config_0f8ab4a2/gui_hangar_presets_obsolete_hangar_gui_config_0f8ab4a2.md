# gui.hangar_presets.obsolete.hangar_gui_config runtime API

- Module: gui.hangar_presets.obsolete.hangar_gui_config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:42Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### gui.hangar_presets.obsolete.hangar_gui_config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "HangarGuiPreset", 
    "HangarGuiSettings", 
    "PresetSettings", 
    "_HANGAR_GUI_CONFIG", 
    "_updateConfig", 
    "getHangarGuiConfig", 
    "namedtuple", 
    "typing"
  ]
}

### gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiPreset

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

### gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiPreset._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiPreset", 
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

### gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiPreset._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new HangarGuiPreset object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiPreset", 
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

### gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiPreset._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new HangarGuiPreset object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiPreset", 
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

### gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiPreset.hiddenComponents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiPreset"
}

### gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiPreset.visibleComponents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiPreset"
}

### gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiSettings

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

### gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiSettings", 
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

### gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new HangarGuiSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiSettings", 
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

### gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new HangarGuiSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiSettings", 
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

### gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiSettings.modes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiSettings"
}

### gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiSettings.presets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiSettings"
}

### gui.hangar_presets.obsolete.hangar_gui_config.PresetSettings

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

### gui.hangar_presets.obsolete.hangar_gui_config.PresetSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_config.PresetSettings", 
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

### gui.hangar_presets.obsolete.hangar_gui_config.PresetSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PresetSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_config.PresetSettings", 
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

### gui.hangar_presets.obsolete.hangar_gui_config.PresetSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PresetSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_config.PresetSettings", 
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

### gui.hangar_presets.obsolete.hangar_gui_config.PresetSettings.isChangeable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_config.PresetSettings"
}

### gui.hangar_presets.obsolete.hangar_gui_config.PresetSettings.layout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_config.PresetSettings"
}

### gui.hangar_presets.obsolete.hangar_gui_config.PresetSettings.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_config.PresetSettings"
}

### gui.hangar_presets.obsolete.hangar_gui_config._HANGAR_GUI_CONFIG

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "presets", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "modes", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiSettings"
}

### gui.hangar_presets.obsolete.hangar_gui_config._updateConfig

- Kind: function
- Signature: (fullConfig, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "fullConfig", 
      "config"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_gui_config.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_gui_config.getHangarGuiConfig

- Kind: function
- Signature: (readers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "readers"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_gui_config.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_gui_config.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiPreset — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiPreset._asdict (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiPreset — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiPreset._make (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiPreset — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiPreset._replace (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiPreset — DECLARES_PROPERTY → gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiPreset.hiddenComponents (Runtime property descriptor)
- gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiPreset — DECLARES_PROPERTY → gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiPreset.visibleComponents (Runtime property descriptor)
- gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiPreset — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiSettings — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiSettings._asdict (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiSettings — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiSettings._make (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiSettings — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiSettings._replace (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiSettings — DECLARES_PROPERTY → gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiSettings.modes (Runtime property descriptor)
- gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiSettings — DECLARES_PROPERTY → gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiSettings.presets (Runtime property descriptor)
- gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_gui_config.PresetSettings — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_gui_config.PresetSettings._asdict (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_gui_config.PresetSettings — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_gui_config.PresetSettings._make (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_gui_config.PresetSettings — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_gui_config.PresetSettings._replace (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_gui_config.PresetSettings — DECLARES_PROPERTY → gui.hangar_presets.obsolete.hangar_gui_config.PresetSettings.isChangeable (Runtime property descriptor)
- gui.hangar_presets.obsolete.hangar_gui_config.PresetSettings — DECLARES_PROPERTY → gui.hangar_presets.obsolete.hangar_gui_config.PresetSettings.layout (Runtime property descriptor)
- gui.hangar_presets.obsolete.hangar_gui_config.PresetSettings — DECLARES_PROPERTY → gui.hangar_presets.obsolete.hangar_gui_config.PresetSettings.type (Runtime property descriptor)
- gui.hangar_presets.obsolete.hangar_gui_config.PresetSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_gui_config — EXPOSES_RUNTIME_INSTANCE → gui.hangar_presets.obsolete.hangar_gui_config.HangarGuiSettings (Instance found in module global namespace)
- gui.hangar_presets.obsolete.hangar_gui_config — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:42Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 21 relationships.
