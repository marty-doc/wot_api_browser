# gui.battle_pass.battle_pass_decorators runtime API

- Module: gui.battle_pass.battle_pass_decorators
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:57Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### gui.battle_pass.battle_pass_decorators

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BattlePassCoinTooltipView", 
    "BattlePassGoldMissionTooltipView", 
    "BattlePassLockIconTooltipView", 
    "BattlePassPointsTooltip", 
    "BattlePassQuestsChainTooltipView", 
    "BattlePassTalerTooltip", 
    "BattlePassUpgradeStyleTooltipView", 
    "BoxTooltip", 
    "CrewMemberSkillTooltip", 
    "R", 
    "RandomQuestTooltip", 
    "RewardCompensationTooltip", 
    "absolute_import", 
    "backport", 
    "createBackportTooltipDecorator", 
    "createTooltipContentDecorator", 
    "typing"
  ]
}

### gui.battle_pass.battle_pass_decorators.BattlePassCoinTooltipView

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

### gui.battle_pass.battle_pass_decorators.BattlePassCoinTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_decorators.BattlePassCoinTooltipView"
}

### gui.battle_pass.battle_pass_decorators.BattlePassGoldMissionTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_BattlePassGoldMissionTooltipView__eventsCache", 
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

### gui.battle_pass.battle_pass_decorators.BattlePassGoldMissionTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_decorators.BattlePassGoldMissionTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16399, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_gold_mission_tooltip_view.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_pass.battle_pass_decorators.BattlePassGoldMissionTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_decorators.BattlePassGoldMissionTooltipView"
}

### gui.battle_pass.battle_pass_decorators.BattlePassLockIconTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_BattlePassLockIconTooltipView__battlePass", 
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

### gui.battle_pass.battle_pass_decorators.BattlePassLockIconTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_decorators.BattlePassLockIconTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_lock_icon_tooltip_view.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_pass.battle_pass_decorators.BattlePassLockIconTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_decorators.BattlePassLockIconTooltipView"
}

### gui.battle_pass.battle_pass_decorators.BattlePassPointsTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BattlePassPointsTooltip__battlePassController", 
    "_BattlePassPointsTooltip__itemsCache", 
    "_BattlePassPointsTooltip__setPointsInfo", 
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

### gui.battle_pass.battle_pass_decorators.BattlePassPointsTooltip._BattlePassPointsTooltip__setPointsInfo

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_decorators.BattlePassPointsTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_points_view.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_decorators.BattlePassPointsTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_decorators.BattlePassPointsTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_points_view.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_pass.battle_pass_decorators.BattlePassPointsTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_decorators.BattlePassPointsTooltip"
}

### gui.battle_pass.battle_pass_decorators.BattlePassQuestsChainTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_BattlePassQuestsChainTooltipView__eventsCache", 
    "_BattlePassQuestsChainTooltipView__getBonuses", 
    "_BattlePassQuestsChainTooltipView__setRewards", 
    "_BattlePassQuestsChainTooltipView__token", 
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

### gui.battle_pass.battle_pass_decorators.BattlePassQuestsChainTooltipView._BattlePassQuestsChainTooltipView__getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_decorators.BattlePassQuestsChainTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_quests_chain_tooltip_view.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_decorators.BattlePassQuestsChainTooltipView._BattlePassQuestsChainTooltipView__setRewards

- Kind: method
- Signature: (self, rewardsVM)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_decorators.BattlePassQuestsChainTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardsVM"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_quests_chain_tooltip_view.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_decorators.BattlePassQuestsChainTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_decorators.BattlePassQuestsChainTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_quests_chain_tooltip_view.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_pass.battle_pass_decorators.BattlePassQuestsChainTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_decorators.BattlePassQuestsChainTooltipView"
}

### gui.battle_pass.battle_pass_decorators.BattlePassTalerTooltip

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

### gui.battle_pass.battle_pass_decorators.BattlePassTalerTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_decorators.BattlePassTalerTooltip"
}

### gui.battle_pass.battle_pass_decorators.BattlePassUpgradeStyleTooltipView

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

### gui.battle_pass.battle_pass_decorators.BattlePassUpgradeStyleTooltipView._onLoading

- Kind: method
- Signature: (self, chapter, level, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_decorators.BattlePassUpgradeStyleTooltipView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapter", 
      "level"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_upgrade_style_tooltip_view.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_pass.battle_pass_decorators.BattlePassUpgradeStyleTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_decorators.BattlePassUpgradeStyleTooltipView"
}

### gui.battle_pass.battle_pass_decorators.BoxTooltip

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

### gui.battle_pass.battle_pass_decorators.CrewMemberSkillTooltip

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

### gui.battle_pass.battle_pass_decorators.CrewMemberSkillTooltip._onLoading

- Kind: method
- Signature: (self, name, isZero, hasZeroPerk)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_decorators.CrewMemberSkillTooltip", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "isZero", 
      "hasZeroPerk"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/crew_member_skill_tooltip.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_decorators.CrewMemberSkillTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_decorators.CrewMemberSkillTooltip"
}

### gui.battle_pass.battle_pass_decorators.RandomQuestTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_RandomQuestTooltip__eventsCache", 
    "_RandomQuestTooltip__quest", 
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

### gui.battle_pass.battle_pass_decorators.RandomQuestTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_decorators.RandomQuestTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/random_quest_tooltip.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_pass.battle_pass_decorators.RandomQuestTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_decorators.RandomQuestTooltip"
}

### gui.battle_pass.battle_pass_decorators.RewardCompensationTooltip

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

### gui.battle_pass.battle_pass_decorators.RewardCompensationTooltip._onLoading

- Kind: method
- Signature: (self, initialBonus, compensationBonus, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_decorators.RewardCompensationTooltip", 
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

### gui.battle_pass.battle_pass_decorators.RewardCompensationTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_decorators.RewardCompensationTooltip"
}

### gui.battle_pass.battle_pass_decorators.createBackportTooltipDecorator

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
    "filename": "scripts/client/gui/battle_pass/battle_pass_decorators.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_decorators.createTooltipContentDecorator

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
    "filename": "scripts/client/gui/battle_pass/battle_pass_decorators.py", 
    "first_line": 47, 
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

- gui.battle_pass.battle_pass_decorators.BattlePassCoinTooltipView — DECLARES_PROPERTY → gui.battle_pass.battle_pass_decorators.BattlePassCoinTooltipView.viewModel (Runtime property descriptor)
- gui.battle_pass.battle_pass_decorators.BattlePassCoinTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.battle_pass.battle_pass_decorators.BattlePassGoldMissionTooltipView — DECLARES_METHOD → gui.battle_pass.battle_pass_decorators.BattlePassGoldMissionTooltipView._onLoading (Runtime class dictionary)
- gui.battle_pass.battle_pass_decorators.BattlePassGoldMissionTooltipView — DECLARES_PROPERTY → gui.battle_pass.battle_pass_decorators.BattlePassGoldMissionTooltipView.viewModel (Runtime property descriptor)
- gui.battle_pass.battle_pass_decorators.BattlePassGoldMissionTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.battle_pass.battle_pass_decorators.BattlePassLockIconTooltipView — DECLARES_METHOD → gui.battle_pass.battle_pass_decorators.BattlePassLockIconTooltipView._onLoading (Runtime class dictionary)
- gui.battle_pass.battle_pass_decorators.BattlePassLockIconTooltipView — DECLARES_PROPERTY → gui.battle_pass.battle_pass_decorators.BattlePassLockIconTooltipView.viewModel (Runtime property descriptor)
- gui.battle_pass.battle_pass_decorators.BattlePassLockIconTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.battle_pass.battle_pass_decorators.BattlePassPointsTooltip — DECLARES_METHOD → gui.battle_pass.battle_pass_decorators.BattlePassPointsTooltip._BattlePassPointsTooltip__setPointsInfo (Runtime class dictionary)
- gui.battle_pass.battle_pass_decorators.BattlePassPointsTooltip — DECLARES_METHOD → gui.battle_pass.battle_pass_decorators.BattlePassPointsTooltip._onLoading (Runtime class dictionary)
- gui.battle_pass.battle_pass_decorators.BattlePassPointsTooltip — DECLARES_PROPERTY → gui.battle_pass.battle_pass_decorators.BattlePassPointsTooltip.viewModel (Runtime property descriptor)
- gui.battle_pass.battle_pass_decorators.BattlePassPointsTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.battle_pass.battle_pass_decorators.BattlePassQuestsChainTooltipView — DECLARES_METHOD → gui.battle_pass.battle_pass_decorators.BattlePassQuestsChainTooltipView._BattlePassQuestsChainTooltipView__getBonuses (Runtime class dictionary)
- gui.battle_pass.battle_pass_decorators.BattlePassQuestsChainTooltipView — DECLARES_METHOD → gui.battle_pass.battle_pass_decorators.BattlePassQuestsChainTooltipView._BattlePassQuestsChainTooltipView__setRewards (Runtime class dictionary)
- gui.battle_pass.battle_pass_decorators.BattlePassQuestsChainTooltipView — DECLARES_METHOD → gui.battle_pass.battle_pass_decorators.BattlePassQuestsChainTooltipView._onLoading (Runtime class dictionary)
- gui.battle_pass.battle_pass_decorators.BattlePassQuestsChainTooltipView — DECLARES_PROPERTY → gui.battle_pass.battle_pass_decorators.BattlePassQuestsChainTooltipView.viewModel (Runtime property descriptor)
- gui.battle_pass.battle_pass_decorators.BattlePassQuestsChainTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.battle_pass.battle_pass_decorators.BattlePassTalerTooltip — DECLARES_PROPERTY → gui.battle_pass.battle_pass_decorators.BattlePassTalerTooltip.viewModel (Runtime property descriptor)
- gui.battle_pass.battle_pass_decorators.BattlePassTalerTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.battle_pass.battle_pass_decorators.BattlePassUpgradeStyleTooltipView — DECLARES_METHOD → gui.battle_pass.battle_pass_decorators.BattlePassUpgradeStyleTooltipView._onLoading (Runtime class dictionary)
- gui.battle_pass.battle_pass_decorators.BattlePassUpgradeStyleTooltipView — DECLARES_PROPERTY → gui.battle_pass.battle_pass_decorators.BattlePassUpgradeStyleTooltipView.viewModel (Runtime property descriptor)
- gui.battle_pass.battle_pass_decorators.BattlePassUpgradeStyleTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.battle_pass.battle_pass_decorators.BoxTooltip — INHERITS → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase (Runtime class __bases__)
- gui.battle_pass.battle_pass_decorators.CrewMemberSkillTooltip — DECLARES_METHOD → gui.battle_pass.battle_pass_decorators.CrewMemberSkillTooltip._onLoading (Runtime class dictionary)
- gui.battle_pass.battle_pass_decorators.CrewMemberSkillTooltip — DECLARES_PROPERTY → gui.battle_pass.battle_pass_decorators.CrewMemberSkillTooltip.viewModel (Runtime property descriptor)
- gui.battle_pass.battle_pass_decorators.CrewMemberSkillTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.battle_pass.battle_pass_decorators.RandomQuestTooltip — DECLARES_METHOD → gui.battle_pass.battle_pass_decorators.RandomQuestTooltip._onLoading (Runtime class dictionary)
- gui.battle_pass.battle_pass_decorators.RandomQuestTooltip — DECLARES_PROPERTY → gui.battle_pass.battle_pass_decorators.RandomQuestTooltip.viewModel (Runtime property descriptor)
- gui.battle_pass.battle_pass_decorators.RandomQuestTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.battle_pass.battle_pass_decorators.RewardCompensationTooltip — DECLARES_METHOD → gui.battle_pass.battle_pass_decorators.RewardCompensationTooltip._onLoading (Runtime class dictionary)
- gui.battle_pass.battle_pass_decorators.RewardCompensationTooltip — DECLARES_PROPERTY → gui.battle_pass.battle_pass_decorators.RewardCompensationTooltip.viewModel (Runtime property descriptor)
- gui.battle_pass.battle_pass_decorators.RewardCompensationTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.battle_pass.battle_pass_decorators — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.battle_pass.battle_pass_decorators — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:57Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 34 relationships.
