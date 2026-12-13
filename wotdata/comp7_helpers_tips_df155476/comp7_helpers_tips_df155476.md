# comp7.helpers.tips runtime API

- Module: comp7.helpers.tips
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:10Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### comp7.helpers.tips

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "Comp7BaseTipsCriteria", 
    "Comp7TipsCriteria", 
    "_COMP7_TIPS_PATTERN", 
    "_comp7Tips", 
    "absolute_import", 
    "readTips", 
    "typing"
  ]
}

### comp7.helpers.tips.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "COMP7", 
    "COMP7_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING_COMP7", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### comp7.helpers.tips.Comp7BaseTipsCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### comp7.helpers.tips.Comp7BaseTipsCriteria._getRegularTips

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.tips.Comp7BaseTipsCriteria"
}

### comp7.helpers.tips.Comp7BaseTipsCriteria._getSubModeTips

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.tips.Comp7BaseTipsCriteria"
}

### comp7.helpers.tips.Comp7BaseTipsCriteria._getTargetList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.tips.Comp7BaseTipsCriteria"
}

### comp7.helpers.tips.Comp7TipsCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getArenaGuiType", 
    "_getRegularTips"
  ], 
  "bases": [
    "comp7_core.helpers.tips.Comp7BaseTipsCriteria"
  ]
}

### comp7.helpers.tips.Comp7TipsCriteria._getArenaGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.tips.Comp7TipsCriteria"
}

### comp7.helpers.tips.Comp7TipsCriteria._getRegularTips

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.tips.Comp7TipsCriteria"
}

### comp7.helpers.tips._COMP7_TIPS_PATTERN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.helpers.tips.readTips

- Kind: function
- Signature: (pattern)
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

- comp7.helpers.tips.ARENA_GUI_TYPE — INHERITS → constants.ARENA_GUI_TYPE (Runtime class __bases__)
- comp7.helpers.tips.ARENA_GUI_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7.helpers.tips.Comp7BaseTipsCriteria — DECLARES_METHOD → comp7.helpers.tips.Comp7BaseTipsCriteria._getRegularTips (Runtime class dictionary)
- comp7.helpers.tips.Comp7BaseTipsCriteria — DECLARES_METHOD → comp7.helpers.tips.Comp7BaseTipsCriteria._getSubModeTips (Runtime class dictionary)
- comp7.helpers.tips.Comp7BaseTipsCriteria — DECLARES_METHOD → comp7.helpers.tips.Comp7BaseTipsCriteria._getTargetList (Runtime class dictionary)
- comp7.helpers.tips.Comp7BaseTipsCriteria — INHERITS → helpers.tips.TipsCriteria (Runtime class __bases__)
- comp7.helpers.tips.Comp7TipsCriteria — DECLARES_METHOD → comp7.helpers.tips.Comp7TipsCriteria._getArenaGuiType (Runtime class dictionary)
- comp7.helpers.tips.Comp7TipsCriteria — DECLARES_METHOD → comp7.helpers.tips.Comp7TipsCriteria._getRegularTips (Runtime class dictionary)
- comp7.helpers.tips.Comp7TipsCriteria — INHERITS → comp7_core.helpers.tips.Comp7BaseTipsCriteria (Runtime class __bases__)
- comp7.helpers.tips — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:17Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
