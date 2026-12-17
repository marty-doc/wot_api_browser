# gui.hangar_presets.obsolete.hangar_gui_helpers runtime API

- Module: gui.hangar_presets.obsolete.hangar_gui_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:43Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.hangar_presets.obsolete.hangar_gui_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IHangarGuiController", 
    "dependency", 
    "hasCurrentPreset", 
    "ifComponentAvailable", 
    "ifComponentInPreset", 
    "operator", 
    "wraps"
  ]
}

### gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IHangarGuiDynamicEconomics", 
    "IHangarGuiProvidersHolder", 
    "IHangarGuiScaleformController", 
    "IHangarGuiSubSystem", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController.currentGuiProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController"
}

### gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController.dynamicEconomics

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController"
}

### gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController.sfController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController"
}

### gui.hangar_presets.obsolete.hangar_gui_helpers.hasCurrentPreset

- Kind: function
- Signature: (defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "defReturn", 
      "abortAction"
    ], 
    "code_flags": 3, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_gui_helpers.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_gui_helpers.ifComponentAvailable

- Kind: function
- Signature: (componentType=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "componentType"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_gui_helpers.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_gui_helpers.ifComponentInPreset

- Kind: function
- Signature: (componentType=, defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "componentType", 
      "defReturn", 
      "abortAction"
    ], 
    "code_flags": 3, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_gui_helpers.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_gui_helpers.wraps

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "wrapped", 
      "assigned", 
      "updated"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/Lib/functools.py", 
    "first_line": 39, 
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

- gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController — DECLARES_PROPERTY → gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController — DECLARES_PROPERTY → gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController — DECLARES_PROPERTY → gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController.sfController (Runtime property descriptor)
- gui.hangar_presets.obsolete.hangar_gui_helpers.IHangarGuiController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_gui_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.hangar_presets.obsolete.hangar_gui_helpers — IMPORTS → operator (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:43Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 6 relationships.
