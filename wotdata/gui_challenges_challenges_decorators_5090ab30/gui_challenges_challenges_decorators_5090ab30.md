# gui.challenges.challenges_decorators runtime API

- Module: gui.challenges.challenges_decorators
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:37Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### gui.challenges.challenges_decorators

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BattlePassCoinTooltipView", 
    "BattlePassTalerTooltip", 
    "BoxTooltip", 
    "ChallengesShieldsTooltip", 
    "R", 
    "RewardCompensationTooltip", 
    "absolute_import", 
    "checkIsEnabled", 
    "createTooltipContentDecorator", 
    "functools"
  ]
}

### gui.challenges.challenges_decorators.BattlePassCoinTooltipView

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

### gui.challenges.challenges_decorators.BattlePassCoinTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_decorators.BattlePassCoinTooltipView"
}

### gui.challenges.challenges_decorators.BattlePassTalerTooltip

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

### gui.challenges.challenges_decorators.BattlePassTalerTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_decorators.BattlePassTalerTooltip"
}

### gui.challenges.challenges_decorators.BoxTooltip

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

### gui.challenges.challenges_decorators.ChallengesShieldsTooltip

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

### gui.challenges.challenges_decorators.ChallengesShieldsTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_decorators.ChallengesShieldsTooltip"
}

### gui.challenges.challenges_decorators.RewardCompensationTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.challenges.challenges_decorators.RewardCompensationTooltip._onLoading

- Kind: method
- Signature: (self, initialBonus, compensationBonus, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_decorators.RewardCompensationTooltip", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "initialBonus", 
      "compensationBonus"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/reward_compensation_tooltip.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.challenges.challenges_decorators.RewardCompensationTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_decorators.RewardCompensationTooltip"
}

### gui.challenges.challenges_decorators.checkIsEnabled

- Kind: function
- Signature: (default=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "default"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/challenges/challenges_decorators.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_decorators.createTooltipContentDecorator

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
    "filename": "scripts/client/gui/challenges/challenges_decorators.py", 
    "first_line": 25, 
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

- gui.challenges.challenges_decorators.BattlePassCoinTooltipView — DECLARES_PROPERTY → gui.challenges.challenges_decorators.BattlePassCoinTooltipView.viewModel (Runtime property descriptor)
- gui.challenges.challenges_decorators.BattlePassCoinTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.challenges.challenges_decorators.BattlePassTalerTooltip — DECLARES_PROPERTY → gui.challenges.challenges_decorators.BattlePassTalerTooltip.viewModel (Runtime property descriptor)
- gui.challenges.challenges_decorators.BattlePassTalerTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.challenges.challenges_decorators.BoxTooltip — INHERITS → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase (Runtime class __bases__)
- gui.challenges.challenges_decorators.ChallengesShieldsTooltip — DECLARES_PROPERTY → gui.challenges.challenges_decorators.ChallengesShieldsTooltip.viewModel (Runtime property descriptor)
- gui.challenges.challenges_decorators.ChallengesShieldsTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.challenges.challenges_decorators.RewardCompensationTooltip — DECLARES_METHOD → gui.challenges.challenges_decorators.RewardCompensationTooltip._onLoading (Runtime class dictionary)
- gui.challenges.challenges_decorators.RewardCompensationTooltip — DECLARES_PROPERTY → gui.challenges.challenges_decorators.RewardCompensationTooltip.viewModel (Runtime property descriptor)
- gui.challenges.challenges_decorators.RewardCompensationTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.challenges.challenges_decorators — IMPORTS → functools (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:37Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 11 relationships.
