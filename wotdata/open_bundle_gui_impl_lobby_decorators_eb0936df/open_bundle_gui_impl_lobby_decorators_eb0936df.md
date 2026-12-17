# open_bundle.gui.impl.lobby.decorators runtime API

- Module: open_bundle.gui.impl.lobby.decorators
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:10:25Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### open_bundle.gui.impl.lobby.decorators

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BattlePassCoinTooltipView", 
    "BattlePassTalerTooltip", 
    "BoxTooltip", 
    "R", 
    "absolute_import", 
    "createTooltipContentDecorator", 
    "typing"
  ]
}

### open_bundle.gui.impl.lobby.decorators.BattlePassCoinTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### open_bundle.gui.impl.lobby.decorators.BattlePassCoinTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.decorators.BattlePassCoinTooltipView"
}

### open_bundle.gui.impl.lobby.decorators.BattlePassTalerTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### open_bundle.gui.impl.lobby.decorators.BattlePassTalerTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.decorators.BattlePassTalerTooltip"
}

### open_bundle.gui.impl.lobby.decorators.BoxTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase"
  ]
}

### open_bundle.gui.impl.lobby.decorators.createTooltipContentDecorator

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
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/decorators.py", 
    "first_line": 14, 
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

- open_bundle.gui.impl.lobby.decorators.BattlePassCoinTooltipView — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.decorators.BattlePassCoinTooltipView.viewModel (Runtime property descriptor)
- open_bundle.gui.impl.lobby.decorators.BattlePassCoinTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- open_bundle.gui.impl.lobby.decorators.BattlePassTalerTooltip — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.decorators.BattlePassTalerTooltip.viewModel (Runtime property descriptor)
- open_bundle.gui.impl.lobby.decorators.BattlePassTalerTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- open_bundle.gui.impl.lobby.decorators.BoxTooltip — INHERITS → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase (Runtime class __bases__)
- open_bundle.gui.impl.lobby.decorators — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:10:25Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
