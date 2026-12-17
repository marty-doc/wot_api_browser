# comp7_light.helpers.tips runtime API

- Module: comp7_light.helpers.tips
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:33Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### comp7_light.helpers.tips

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "Comp7BaseTipsCriteria", 
    "Comp7LightTipsCriteria", 
    "_COMP7_LIGHT_TIPS_PATTERN", 
    "_comp7LightTips", 
    "absolute_import", 
    "readTips", 
    "typing"
  ]
}

### comp7_light.helpers.tips.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_light.helpers.tips.Comp7BaseTipsCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getRegularTips", 
    "_getSubModeTips", 
    "_getTargetList", 
    "_sessionProvider"
  ], 
  "bases": [
    "helpers.tips.TipsCriteria"
  ]
}

### comp7_light.helpers.tips.Comp7BaseTipsCriteria._getRegularTips

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.tips.Comp7BaseTipsCriteria", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/helpers/tips.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.helpers.tips.Comp7BaseTipsCriteria._getSubModeTips

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.tips.Comp7BaseTipsCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/helpers/tips.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.helpers.tips.Comp7BaseTipsCriteria._getTargetList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.tips.Comp7BaseTipsCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/helpers/tips.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.helpers.tips.Comp7LightTipsCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getArenaGuiType", 
    "_getRegularTips"
  ], 
  "bases": [
    "comp7_core.helpers.tips.Comp7BaseTipsCriteria"
  ]
}

### comp7_light.helpers.tips.Comp7LightTipsCriteria._getArenaGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.tips.Comp7LightTipsCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/helpers/tips.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.helpers.tips.Comp7LightTipsCriteria._getRegularTips

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.tips.Comp7LightTipsCriteria", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/helpers/tips.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.helpers.tips._COMP7_LIGHT_TIPS_PATTERN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_light.helpers.tips.readTips

- Kind: function
- Signature: (pattern)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "pattern"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/tips.py", 
    "first_line": 278, 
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

- comp7_light.helpers.tips.ARENA_GUI_TYPE — INHERITS → constants.ARENA_GUI_TYPE (Runtime class __bases__)
- comp7_light.helpers.tips.ARENA_GUI_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.helpers.tips.Comp7BaseTipsCriteria — DECLARES_METHOD → comp7_light.helpers.tips.Comp7BaseTipsCriteria._getRegularTips (Runtime class dictionary)
- comp7_light.helpers.tips.Comp7BaseTipsCriteria — DECLARES_METHOD → comp7_light.helpers.tips.Comp7BaseTipsCriteria._getSubModeTips (Runtime class dictionary)
- comp7_light.helpers.tips.Comp7BaseTipsCriteria — DECLARES_METHOD → comp7_light.helpers.tips.Comp7BaseTipsCriteria._getTargetList (Runtime class dictionary)
- comp7_light.helpers.tips.Comp7BaseTipsCriteria — INHERITS → helpers.tips.TipsCriteria (Runtime class __bases__)
- comp7_light.helpers.tips.Comp7LightTipsCriteria — DECLARES_METHOD → comp7_light.helpers.tips.Comp7LightTipsCriteria._getArenaGuiType (Runtime class dictionary)
- comp7_light.helpers.tips.Comp7LightTipsCriteria — DECLARES_METHOD → comp7_light.helpers.tips.Comp7LightTipsCriteria._getRegularTips (Runtime class dictionary)
- comp7_light.helpers.tips.Comp7LightTipsCriteria — INHERITS → comp7_core.helpers.tips.Comp7BaseTipsCriteria (Runtime class __bases__)
- comp7_light.helpers.tips — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:33Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
