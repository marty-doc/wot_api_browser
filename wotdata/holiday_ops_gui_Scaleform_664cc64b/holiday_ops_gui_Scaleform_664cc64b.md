# holiday_ops.gui.Scaleform runtime API

- Module: holiday_ops.gui.Scaleform
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:15Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### holiday_ops.gui.Scaleform

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "HO_TOOLTIPS", 
    "VIEW_ALIAS", 
    "absolute_import", 
    "daapi", 
    "genConsts", 
    "registerHolidayOpsScaleform", 
    "registerLifecycleHandledSubViews", 
    "registerLobbyTooltipsBuilders", 
    "registerScaleformLobbyPackages"
  ]
}

### holiday_ops.gui.Scaleform.HO_TOOLTIPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "COLLAPSE_CUSTOMIZATION_ITEM_AWARD", 
    "HO_COIN_TOKEN", 
    "HO_COMMON_SET", 
    "HO_RANDOM_RESOURCE", 
    "HO_RESOURCE", 
    "HO_RESOURCE_FOR_SHOP", 
    "HO_RESOURCE_LIST", 
    "HO_REWARD_KIT_RESTRICTION", 
    "HO_SACK_RANDOM_REWARD", 
    "HO_TANKMAN_NOT_RECRUITED", 
    "SHORT_COLLAPSE_CUSTOMIZATION_ITEM_AWARD", 
    "TANKMAN_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.Scaleform.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "HOLIDAY_OPS", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.settings.views.VIEW_ALIAS", 
    "constants_utils.ConstInjector"
  ]
}

### holiday_ops.gui.Scaleform.registerHolidayOpsScaleform

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.Scaleform.registerLifecycleHandledSubViews

- Kind: function
- Signature: (subViews)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.Scaleform.registerLobbyTooltipsBuilders

- Kind: function
- Signature: (builders)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.Scaleform.registerScaleformLobbyPackages

- Kind: function
- Signature: (packages)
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

- holiday_ops.gui.Scaleform.HO_TOOLTIPS — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.Scaleform.VIEW_ALIAS — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- holiday_ops.gui.Scaleform.VIEW_ALIAS — INHERITS → gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- holiday_ops.gui.Scaleform — IMPORTS → holiday_ops.gui.Scaleform.daapi (Runtime module namespace reference)
- holiday_ops.gui.Scaleform — IMPORTS → holiday_ops.gui.Scaleform.genConsts (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:15Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 5 relationships.
