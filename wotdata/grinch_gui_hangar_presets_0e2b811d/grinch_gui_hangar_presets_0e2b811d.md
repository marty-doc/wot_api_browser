# grinch.gui.hangar_presets runtime API

- Module: grinch.gui.hangar_presets
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:11Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### grinch.gui.hangar_presets

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "GrinchPresetsGetter", 
    "GrinchPresetsReader", 
    "QUEUE_TYPE", 
    "absolute_import", 
    "grinch_hangar_presets_getter", 
    "grinch_hangar_presets_reader", 
    "registerGrinchHangarPresets", 
    "registerHangarDynamicGuiProvider", 
    "registerHangarPresetsReader"
  ]
}

### grinch.gui.hangar_presets.GrinchPresetsGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_LOBBY_HEADER_HELPER", 
    "_QUEUE_TYPE"
  ], 
  "bases": [
    "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
  ]
}

### grinch.gui.hangar_presets.GrinchPresetsReader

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

### grinch.gui.hangar_presets.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.QUEUE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.hangar_presets.registerGrinchHangarPresets

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/hangar_presets/__init__.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.hangar_presets.registerHangarDynamicGuiProvider

- Kind: function
- Signature: (queueType, processor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "queueType", 
      "processor"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 802, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.hangar_presets.registerHangarPresetsReader

- Kind: function
- Signature: (reader)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "reader"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 815, 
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

- grinch.gui.hangar_presets.GrinchPresetsGetter — INHERITS → gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider (Runtime class __bases__)
- grinch.gui.hangar_presets.GrinchPresetsReader — INHERITS → gui.hangar_presets.obsolete.hangar_presets_reader.DefaultPresetReader (Runtime class __bases__)
- grinch.gui.hangar_presets.QUEUE_TYPE — INHERITS → constants.QUEUE_TYPE (Runtime class __bases__)
- grinch.gui.hangar_presets.QUEUE_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.hangar_presets — IMPORTS → grinch.gui.hangar_presets.grinch_hangar_presets_getter (Runtime module namespace reference)
- grinch.gui.hangar_presets — IMPORTS → grinch.gui.hangar_presets.grinch_hangar_presets_reader (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:11Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
