# gui.impl.lobby.mode_selector.items.random_mode_selector_item runtime API

- Module: gui.impl.lobby.mode_selector.items.random_mode_selector_item
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:18Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### gui.impl.lobby.mode_selector.items.random_mode_selector_item

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ModeSelectorCardTypes", 
    "ModeSelectorLegacyItem", 
    "ModeSelectorRandomBattleModel", 
    "ModeSelectorRewardID", 
    "RandomModeSelectorItem", 
    "setBattlePassState"
  ]
}

### gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorCardTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "DEFAULT", 
    "EPIC_BATTLE", 
    "FUN_RANDOM", 
    "MAPBOX", 
    "RANDOM", 
    "RANKED", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorCardTypes._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorCardTypes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_card_types.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorLegacyItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_getIsNew", 
    "_legacySelectorItem", 
    "_onInitializing", 
    "getFactory", 
    "isSelectable", 
    "isVisible", 
    "modeName"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
  ]
}

### gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorLegacyItem._getIsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorLegacyItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorLegacyItem.getFactory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorLegacyItem.isSelectable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorLegacyItem"
}

### gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorLegacyItem.isVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorLegacyItem"
}

### gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorLegacyItem.modeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorLegacyItem"
}

### gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorRandomBattleModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIsSettingsActive", 
    "getSettingsPopoverID", 
    "getWithSettingsNotification", 
    "setIsSettingsActive", 
    "setSettingsPopoverID", 
    "setWithSettingsNotification"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_normal_card_model.ModeSelectorNormalCardModel"
  ]
}

### gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorRandomBattleModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorRandomBattleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_random_battle_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorRandomBattleModel.getIsSettingsActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorRandomBattleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_random_battle_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorRandomBattleModel.getSettingsPopoverID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorRandomBattleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_random_battle_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorRandomBattleModel.getWithSettingsNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorRandomBattleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_random_battle_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorRandomBattleModel.setIsSettingsActive

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorRandomBattleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_random_battle_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorRandomBattleModel.setSettingsPopoverID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorRandomBattleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_random_battle_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorRandomBattleModel.setWithSettingsNotification

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorRandomBattleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_random_battle_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorRewardID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ATTACHMENT", 
    "BONES", 
    "BOUNTY_EQUIPMENT", 
    "CREDITS", 
    "CREW", 
    "EXPERIENCE", 
    "EXPERIMENTAL_EQUIPMENT", 
    "IMPROVED_EQUIPMENT", 
    "LOOT_BOXES", 
    "OTHER", 
    "PROGRESSION_STYLE", 
    "RANDOM", 
    "STYLE", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.mode_selector.items.random_mode_selector_item.RandomModeSelectorItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_CARD_VISUAL_TYPE", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onInitializing", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

### gui.impl.lobby.mode_selector.items.random_mode_selector_item.RandomModeSelectorItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.random_mode_selector_item.RandomModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/random_mode_selector_item.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.random_mode_selector_item.RandomModeSelectorItem.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.random_mode_selector_item.RandomModeSelectorItem"
}

### gui.impl.lobby.mode_selector.items.random_mode_selector_item.setBattlePassState

- Kind: function
- Signature: (itemVM)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemVM"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/__init__.py", 
    "first_line": 26, 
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

- gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorCardTypes — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorCardTypes._initialize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorCardTypes — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorLegacyItem._getIsNew (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorLegacyItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorLegacyItem.getFactory (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorLegacyItem.isSelectable (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorLegacyItem.isVisible (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorLegacyItem.modeName (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorLegacyItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorRandomBattleModel — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorRandomBattleModel._initialize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorRandomBattleModel — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorRandomBattleModel.getIsSettingsActive (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorRandomBattleModel — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorRandomBattleModel.getSettingsPopoverID (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorRandomBattleModel — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorRandomBattleModel.getWithSettingsNotification (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorRandomBattleModel — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorRandomBattleModel.setIsSettingsActive (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorRandomBattleModel — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorRandomBattleModel.setSettingsPopoverID (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorRandomBattleModel — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorRandomBattleModel.setWithSettingsNotification (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorRandomBattleModel — INHERITS → gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_normal_card_model.ModeSelectorNormalCardModel (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.random_mode_selector_item.ModeSelectorRewardID — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.random_mode_selector_item.RandomModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.random_mode_selector_item.RandomModeSelectorItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.random_mode_selector_item.RandomModeSelectorItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.random_mode_selector_item.RandomModeSelectorItem.viewModel (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.random_mode_selector_item.RandomModeSelectorItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:18Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 22 relationships.
