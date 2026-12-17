# gui.impl.lobby.reward_window runtime API

- Module: gui.impl.lobby.reward_window
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:10Z
- Symbols: 194
- Resources: 0

## Runtime symbols

### gui.impl.lobby.reward_window

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "AnniversaryAwardComposer", 
    "BASE_EVENT_NAME", 
    "BackportTooltipWindow", 
    "BaseRewardWindowContent", 
    "Currency", 
    "CurtailingAwardsComposer", 
    "DynamicRewardWindow", 
    "DynamicRewardWindowContent", 
    "GiveAwayRewardWindow", 
    "GiveAwayRewardWindowContent", 
    "IAppLoader", 
    "LobbyNotificationWindow", 
    "PackRentVehiclesAwardComposer", 
    "PlayerSubscriptionRewardWindowView", 
    "QuestRewardWindowContent", 
    "R", 
    "RewardRendererModel", 
    "RewardWindow", 
    "RewardWindowBase", 
    "RewardWindowContentModel", 
    "SubscriptionRewardViewModel", 
    "TooltipData", 
    "TwitchRewardWindow", 
    "VIEW_ALIAS", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewKey", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "WindowLayer", 
    "WindowView", 
    "_ADDITIONAL_AWARDS_COUNT", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getAnniversaryPacker", 
    "getDefaultAwardFormatter", 
    "getMissionInfoData", 
    "getNonQuestBonuses", 
    "getPackRentVehiclesAwardPacker", 
    "getTutorialBonuses", 
    "logging", 
    "showClanSupplyView"
  ]
}

### gui.impl.lobby.reward_window.AnniversaryAwardComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_doCustomSort", 
    "getFormattedBonuses"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer"
  ]
}

### gui.impl.lobby.reward_window.AnniversaryAwardComposer._doCustomSort

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.AnniversaryAwardComposer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/awards_formatters.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.AnniversaryAwardComposer.getFormattedBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.AnniversaryAwardComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonuses", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/awards_formatters.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.BASE_EVENT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.reward_window.BackportTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.reward_window.BaseRewardWindowContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_BONUSES_ORDER", 
    "_BaseRewardWindowContent__items", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_eventName", 
    "_getAwardComposer", 
    "_getBonuses", 
    "_getRewardRendererModelCls", 
    "_getRewardsModel", 
    "_initRewardsList", 
    "_initTooltip", 
    "_initialize", 
    "_keySortOrder", 
    "_setBonusModel", 
    "_setShowRewards", 
    "_setTitles", 
    "createToolTip", 
    "handleGoToButton", 
    "handleNextButton", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.reward_window.BaseRewardWindowContent._getAwardComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.BaseRewardWindowContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/reward_window.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.BaseRewardWindowContent._getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.BaseRewardWindowContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/reward_window.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.BaseRewardWindowContent._getRewardRendererModelCls

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.BaseRewardWindowContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/reward_window.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.BaseRewardWindowContent._getRewardsModel

- Kind: method
- Signature: (self, tx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.BaseRewardWindowContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/reward_window.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.BaseRewardWindowContent._initRewardsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.BaseRewardWindowContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/reward_window.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.BaseRewardWindowContent._initTooltip

- Kind: method
- Signature: (self, bonus, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.BaseRewardWindowContent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonus", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/reward_window.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.BaseRewardWindowContent._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.BaseRewardWindowContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/reward_window.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.reward_window.BaseRewardWindowContent._keySortOrder

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.BaseRewardWindowContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/reward_window.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.BaseRewardWindowContent._setBonusModel

- Kind: method
- Signature: (self, rewardTx, bonus, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.BaseRewardWindowContent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "rewardTx", 
      "bonus", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/reward_window.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.BaseRewardWindowContent._setShowRewards

- Kind: method
- Signature: (self, tx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.BaseRewardWindowContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/reward_window.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.BaseRewardWindowContent._setTitles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.BaseRewardWindowContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/reward_window.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.BaseRewardWindowContent.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.BaseRewardWindowContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/reward_window.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.BaseRewardWindowContent.handleGoToButton

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.BaseRewardWindowContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/reward_window.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.BaseRewardWindowContent.handleNextButton

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.BaseRewardWindowContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/reward_window.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.BaseRewardWindowContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.reward_window.BaseRewardWindowContent"
}

### gui.impl.lobby.reward_window.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.reward_window.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.Currency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.reward_window.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.CurtailingAwardsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getShortBonusesData", 
    "_isMergeAllow", 
    "_packBonus", 
    "_packBonuses", 
    "_packMergedBonuses", 
    "getShortBonusesData"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.QuestsBonusComposer"
  ]
}

### gui.impl.lobby.reward_window.CurtailingAwardsComposer._getShortBonusesData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.CurtailingAwardsComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "preformattedBonuses", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/awards_formatters.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.CurtailingAwardsComposer._isMergeAllow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.CurtailingAwardsComposer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/awards_formatters.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.CurtailingAwardsComposer._packBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.CurtailingAwardsComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonus", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/awards_formatters.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.CurtailingAwardsComposer._packBonuses

- Kind: method
- Signature: (self, preformattedBonuses, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.CurtailingAwardsComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "preformattedBonuses", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/awards_formatters.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.CurtailingAwardsComposer._packMergedBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.CurtailingAwardsComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mergedBonuses", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/awards_formatters.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.CurtailingAwardsComposer.getShortBonusesData

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.CurtailingAwardsComposer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/awards_formatters.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.DynamicRewardWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_eventName", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.lobby.reward_window.RewardWindowBase"
  ]
}

### gui.impl.lobby.reward_window.DynamicRewardWindow._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.DynamicRewardWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/reward_window.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.DynamicRewardWindowContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_BONUSES_ORDER", 
    "_DynamicRewardWindowContent__bonuses", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getBonuses", 
    "handleGoToButton", 
    "handleNextButton"
  ], 
  "bases": [
    "gui.impl.lobby.reward_window.BaseRewardWindowContent"
  ]
}

### gui.impl.lobby.reward_window.DynamicRewardWindowContent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.DynamicRewardWindowContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/reward_window.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.DynamicRewardWindowContent._getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.DynamicRewardWindowContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/reward_window.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.DynamicRewardWindowContent.handleGoToButton

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.DynamicRewardWindowContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/reward_window.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.DynamicRewardWindowContent.handleNextButton

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.DynamicRewardWindowContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/reward_window.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.GiveAwayRewardWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_initialize"
  ], 
  "bases": [
    "gui.impl.lobby.reward_window.RewardWindowBase"
  ]
}

### gui.impl.lobby.reward_window.GiveAwayRewardWindow._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.GiveAwayRewardWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/reward_window.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.GiveAwayRewardWindowContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_BONUSES_ORDER", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getAwardComposer", 
    "handleNextButton"
  ], 
  "bases": [
    "gui.impl.lobby.reward_window.QuestRewardWindowContent"
  ]
}

### gui.impl.lobby.reward_window.GiveAwayRewardWindowContent._getAwardComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.GiveAwayRewardWindowContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/reward_window.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.GiveAwayRewardWindowContent.handleNextButton

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.GiveAwayRewardWindowContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/reward_window.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.reward_window.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "space"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "appNS", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.LobbyNotificationWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_LobbyNotificationWindow__appLoader", 
    "_LobbyNotificationWindow__initialParent", 
    "_getParent", 
    "load"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### gui.impl.lobby.reward_window.LobbyNotificationWindow._getParent

- Kind: method
- Signature: (self, parent, content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.LobbyNotificationWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "parent", 
      "content"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/lobby_window.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.LobbyNotificationWindow.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.LobbyNotificationWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/lobby_window.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.PackRentVehiclesAwardComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_packBonuses"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer"
  ]
}

### gui.impl.lobby.reward_window.PackRentVehiclesAwardComposer._packBonuses

- Kind: method
- Signature: (self, preformattedBonuses, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.PackRentVehiclesAwardComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "preformattedBonuses", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/awards_formatters.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_BONUSES_ORDER", 
    "_PlayerSubscriptionRewardWindowView__getOffer", 
    "_PlayerSubscriptionRewardWindowView__getPackerMap", 
    "_PlayerSubscriptionRewardWindowView__keySortOrder", 
    "_PlayerSubscriptionRewardWindowView__onChoseButtonClick", 
    "_PlayerSubscriptionRewardWindowView__onCloseButtonClick", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getBonuses", 
    "_getEvents", 
    "_initRewardsList", 
    "_initialize", 
    "_offersProvider", 
    "_setMainRewards", 
    "_setTitles", 
    "createToolTip", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__getOffer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/player_subscriptions/player_subscriptions_reward_window_view.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__getPackerMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/player_subscriptions/player_subscriptions_reward_window_view.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__keySortOrder

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/player_subscriptions/player_subscriptions_reward_window_view.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__onChoseButtonClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/player_subscriptions/player_subscriptions_reward_window_view.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__onCloseButtonClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/player_subscriptions/player_subscriptions_reward_window_view.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/player_subscriptions/player_subscriptions_reward_window_view.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/player_subscriptions/player_subscriptions_reward_window_view.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._initRewardsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/player_subscriptions/player_subscriptions_reward_window_view.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/player_subscriptions/player_subscriptions_reward_window_view.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._setMainRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/player_subscriptions/player_subscriptions_reward_window_view.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._setTitles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/player_subscriptions/player_subscriptions_reward_window_view.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/player_subscriptions/player_subscriptions_reward_window_view.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.reward_window.QuestRewardWindowContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getAwardComposer", 
    "_getBonuses", 
    "_quest", 
    "_vehicles"
  ], 
  "bases": [
    "gui.impl.lobby.reward_window.BaseRewardWindowContent"
  ]
}

### gui.impl.lobby.reward_window.QuestRewardWindowContent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.QuestRewardWindowContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/reward_window.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.QuestRewardWindowContent._getAwardComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.QuestRewardWindowContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/reward_window.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.QuestRewardWindowContent._getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.QuestRewardWindowContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/reward_window.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.RewardRendererModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getHasCompensation", 
    "getHighlightType", 
    "getIcon", 
    "getIconSize", 
    "getLabelAlign", 
    "getLabelStr", 
    "getOverlayType", 
    "getTooltipId", 
    "setHasCompensation", 
    "setHighlightType", 
    "setIcon", 
    "setIconSize", 
    "setLabelAlign", 
    "setLabelStr", 
    "setOverlayType", 
    "setTooltipId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.reward_window.RewardRendererModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/reward_renderer_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.RewardRendererModel.getHasCompensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/reward_renderer_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.RewardRendererModel.getHighlightType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/reward_renderer_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.RewardRendererModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/reward_renderer_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.RewardRendererModel.getIconSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/reward_renderer_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.RewardRendererModel.getLabelAlign

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/reward_renderer_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.RewardRendererModel.getLabelStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/reward_renderer_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.RewardRendererModel.getOverlayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/reward_renderer_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.RewardRendererModel.getTooltipId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/reward_renderer_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.RewardRendererModel.setHasCompensation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/reward_renderer_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.RewardRendererModel.setHighlightType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/reward_renderer_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.RewardRendererModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/reward_renderer_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.RewardRendererModel.setIconSize

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/reward_renderer_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.RewardRendererModel.setLabelAlign

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/reward_renderer_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.RewardRendererModel.setLabelStr

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/reward_renderer_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.RewardRendererModel.setOverlayType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/reward_renderer_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.RewardRendererModel.setTooltipId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/reward_renderer_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.RewardWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.lobby.reward_window.RewardWindowBase"
  ]
}

### gui.impl.lobby.reward_window.RewardWindowBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_finalize", 
    "_initialize", 
    "_onConfirmBtnClicked", 
    "_onDecoratorReady", 
    "_onSecondBtnClicked", 
    "appLoader"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.reward_window.RewardWindowBase._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.RewardWindowBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/reward_window.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.RewardWindowBase._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.RewardWindowBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/reward_window.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.RewardWindowBase._onConfirmBtnClicked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.RewardWindowBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/reward_window.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.RewardWindowBase._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.RewardWindowBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/reward_window.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.RewardWindowBase._onSecondBtnClicked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.RewardWindowBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/reward_window.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.RewardWindowContentModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getEventName", 
    "getRewardsListType", 
    "getShowRewards", 
    "onConfirmBtnClicked", 
    "onHyperLinkClicked", 
    "onSecondBtnClicked", 
    "rewardsList", 
    "setEventName", 
    "setShowRewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.reward_window.RewardWindowContentModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.RewardWindowContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/reward_window_content_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.RewardWindowContentModel.getEventName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.RewardWindowContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/reward_window_content_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.RewardWindowContentModel.getRewardsListType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.RewardWindowContentModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/reward_window_content_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.RewardWindowContentModel.getShowRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.RewardWindowContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/reward_window_content_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.RewardWindowContentModel.rewardsList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.reward_window.RewardWindowContentModel"
}

### gui.impl.lobby.reward_window.RewardWindowContentModel.setEventName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.RewardWindowContentModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/reward_window_content_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.RewardWindowContentModel.setShowRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.RewardWindowContentModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/reward_window_content_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.SubscriptionRewardViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getDescText", 
    "getHasSelectiveRewards", 
    "getMainRewards", 
    "getMainRewardsType", 
    "getRewards", 
    "getRewardsType", 
    "getSubscriptionTitle", 
    "onChooseButtonClick", 
    "onCloseButtonClick", 
    "setDescText", 
    "setHasSelectiveRewards", 
    "setMainRewards", 
    "setRewards", 
    "setSubscriptionTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.reward_window.SubscriptionRewardViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.SubscriptionRewardViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/player_subscriptions/subscription_reward_view_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.SubscriptionRewardViewModel.getDescText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.SubscriptionRewardViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/player_subscriptions/subscription_reward_view_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.SubscriptionRewardViewModel.getHasSelectiveRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.SubscriptionRewardViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/player_subscriptions/subscription_reward_view_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.SubscriptionRewardViewModel.getMainRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.SubscriptionRewardViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/player_subscriptions/subscription_reward_view_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.SubscriptionRewardViewModel.getMainRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.SubscriptionRewardViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/player_subscriptions/subscription_reward_view_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.SubscriptionRewardViewModel.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.SubscriptionRewardViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/player_subscriptions/subscription_reward_view_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.SubscriptionRewardViewModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.SubscriptionRewardViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/player_subscriptions/subscription_reward_view_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.SubscriptionRewardViewModel.getSubscriptionTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.SubscriptionRewardViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/player_subscriptions/subscription_reward_view_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.SubscriptionRewardViewModel.setDescText

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.SubscriptionRewardViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/player_subscriptions/subscription_reward_view_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.SubscriptionRewardViewModel.setHasSelectiveRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.SubscriptionRewardViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/player_subscriptions/subscription_reward_view_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.SubscriptionRewardViewModel.setMainRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.SubscriptionRewardViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/player_subscriptions/subscription_reward_view_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.SubscriptionRewardViewModel.setRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.SubscriptionRewardViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/player_subscriptions/subscription_reward_view_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.SubscriptionRewardViewModel.setSubscriptionTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.SubscriptionRewardViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/player_subscriptions/subscription_reward_view_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.TooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.reward_window.TooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.TooltipData", 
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

### gui.impl.lobby.reward_window.TooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.TooltipData", 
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

### gui.impl.lobby.reward_window.TooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.TooltipData", 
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

### gui.impl.lobby.reward_window.TooltipData.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.reward_window.TooltipData"
}

### gui.impl.lobby.reward_window.TooltipData.isWulfTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.reward_window.TooltipData"
}

### gui.impl.lobby.reward_window.TooltipData.specialAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.reward_window.TooltipData"
}

### gui.impl.lobby.reward_window.TooltipData.specialArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.reward_window.TooltipData"
}

### gui.impl.lobby.reward_window.TooltipData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.reward_window.TooltipData"
}

### gui.impl.lobby.reward_window.TwitchRewardWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyNotificationWindow"
  ]
}

### gui.impl.lobby.reward_window.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 232, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.impl.lobby.reward_window.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.reward_window.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.reward_window.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.reward_window.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.ViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### gui.impl.lobby.reward_window.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.reward_window.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.reward_window.ViewSettings"
}

### gui.impl.lobby.reward_window.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.reward_window.ViewSettings"
}

### gui.impl.lobby.reward_window.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.reward_window.ViewSettings"
}

### gui.impl.lobby.reward_window.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.reward_window.ViewSettings"
}

### gui.impl.lobby.reward_window.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.reward_window.ViewSettings"
}

### gui.impl.lobby.reward_window.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.reward_window.WindowImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.reward_window.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.reward_window.WindowImpl"
}

### gui.impl.lobby.reward_window.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.reward_window.WindowImpl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "xAnchor", 
      "yAnchor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "2"
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.reward_window.WindowImpl"
}

### gui.impl.lobby.reward_window.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.reward_window.WindowView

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
    "frameworks.wulf.view.view.View"
  ]
}

### gui.impl.lobby.reward_window.WindowView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.reward_window.WindowView"
}

### gui.impl.lobby.reward_window._ADDITIONAL_AWARDS_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.reward_window._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.lobby.reward_window.getAnniversaryPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.getDefaultAwardFormatter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.getMissionInfoData

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/missions_helper.py", 
    "first_line": 2061, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.getNonQuestBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "name", 
      "value", 
      "bonusesDict", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.getPackRentVehiclesAwardPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.getTutorialBonuses

- Kind: function
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3964, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.reward_window.showClanSupplyView

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tabId"
    ], 
    "code_flags": 79, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/clan_supply_helpers.py", 
    "first_line": 8, 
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

- gui.impl.lobby.reward_window.AnniversaryAwardComposer — DECLARES_METHOD → gui.impl.lobby.reward_window.AnniversaryAwardComposer._doCustomSort (Runtime class dictionary)
- gui.impl.lobby.reward_window.AnniversaryAwardComposer — DECLARES_METHOD → gui.impl.lobby.reward_window.AnniversaryAwardComposer.getFormattedBonuses (Runtime class dictionary)
- gui.impl.lobby.reward_window.AnniversaryAwardComposer — INHERITS → gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer (Runtime class __bases__)
- gui.impl.lobby.reward_window.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.reward_window.BaseRewardWindowContent — DECLARES_METHOD → gui.impl.lobby.reward_window.BaseRewardWindowContent._getAwardComposer (Runtime class dictionary)
- gui.impl.lobby.reward_window.BaseRewardWindowContent — DECLARES_METHOD → gui.impl.lobby.reward_window.BaseRewardWindowContent._getBonuses (Runtime class dictionary)
- gui.impl.lobby.reward_window.BaseRewardWindowContent — DECLARES_METHOD → gui.impl.lobby.reward_window.BaseRewardWindowContent._getRewardRendererModelCls (Runtime class dictionary)
- gui.impl.lobby.reward_window.BaseRewardWindowContent — DECLARES_METHOD → gui.impl.lobby.reward_window.BaseRewardWindowContent._getRewardsModel (Runtime class dictionary)
- gui.impl.lobby.reward_window.BaseRewardWindowContent — DECLARES_METHOD → gui.impl.lobby.reward_window.BaseRewardWindowContent._initRewardsList (Runtime class dictionary)
- gui.impl.lobby.reward_window.BaseRewardWindowContent — DECLARES_METHOD → gui.impl.lobby.reward_window.BaseRewardWindowContent._initTooltip (Runtime class dictionary)
- gui.impl.lobby.reward_window.BaseRewardWindowContent — DECLARES_METHOD → gui.impl.lobby.reward_window.BaseRewardWindowContent._initialize (Runtime class dictionary)
- gui.impl.lobby.reward_window.BaseRewardWindowContent — DECLARES_METHOD → gui.impl.lobby.reward_window.BaseRewardWindowContent._keySortOrder (Runtime class dictionary)
- gui.impl.lobby.reward_window.BaseRewardWindowContent — DECLARES_METHOD → gui.impl.lobby.reward_window.BaseRewardWindowContent._setBonusModel (Runtime class dictionary)
- gui.impl.lobby.reward_window.BaseRewardWindowContent — DECLARES_METHOD → gui.impl.lobby.reward_window.BaseRewardWindowContent._setShowRewards (Runtime class dictionary)
- gui.impl.lobby.reward_window.BaseRewardWindowContent — DECLARES_METHOD → gui.impl.lobby.reward_window.BaseRewardWindowContent._setTitles (Runtime class dictionary)
- gui.impl.lobby.reward_window.BaseRewardWindowContent — DECLARES_METHOD → gui.impl.lobby.reward_window.BaseRewardWindowContent.createToolTip (Runtime class dictionary)
- gui.impl.lobby.reward_window.BaseRewardWindowContent — DECLARES_METHOD → gui.impl.lobby.reward_window.BaseRewardWindowContent.handleGoToButton (Runtime class dictionary)
- gui.impl.lobby.reward_window.BaseRewardWindowContent — DECLARES_METHOD → gui.impl.lobby.reward_window.BaseRewardWindowContent.handleNextButton (Runtime class dictionary)
- gui.impl.lobby.reward_window.BaseRewardWindowContent — DECLARES_PROPERTY → gui.impl.lobby.reward_window.BaseRewardWindowContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.reward_window.BaseRewardWindowContent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.reward_window.Currency — DECLARES_METHOD → gui.impl.lobby.reward_window.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.reward_window.Currency — DECLARES_METHOD → gui.impl.lobby.reward_window.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.reward_window.Currency — DECLARES_METHOD → gui.impl.lobby.reward_window.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.reward_window.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.reward_window.CurtailingAwardsComposer — DECLARES_METHOD → gui.impl.lobby.reward_window.CurtailingAwardsComposer._getShortBonusesData (Runtime class dictionary)
- gui.impl.lobby.reward_window.CurtailingAwardsComposer — DECLARES_METHOD → gui.impl.lobby.reward_window.CurtailingAwardsComposer._isMergeAllow (Runtime class dictionary)
- gui.impl.lobby.reward_window.CurtailingAwardsComposer — DECLARES_METHOD → gui.impl.lobby.reward_window.CurtailingAwardsComposer._packBonus (Runtime class dictionary)
- gui.impl.lobby.reward_window.CurtailingAwardsComposer — DECLARES_METHOD → gui.impl.lobby.reward_window.CurtailingAwardsComposer._packBonuses (Runtime class dictionary)
- gui.impl.lobby.reward_window.CurtailingAwardsComposer — DECLARES_METHOD → gui.impl.lobby.reward_window.CurtailingAwardsComposer._packMergedBonuses (Runtime class dictionary)
- gui.impl.lobby.reward_window.CurtailingAwardsComposer — DECLARES_METHOD → gui.impl.lobby.reward_window.CurtailingAwardsComposer.getShortBonusesData (Runtime class dictionary)
- gui.impl.lobby.reward_window.CurtailingAwardsComposer — INHERITS → gui.server_events.awards_formatters.QuestsBonusComposer (Runtime class __bases__)
- gui.impl.lobby.reward_window.DynamicRewardWindowContent — DECLARES_METHOD → gui.impl.lobby.reward_window.DynamicRewardWindowContent._finalize (Runtime class dictionary)
- gui.impl.lobby.reward_window.DynamicRewardWindowContent — DECLARES_METHOD → gui.impl.lobby.reward_window.DynamicRewardWindowContent._getBonuses (Runtime class dictionary)
- gui.impl.lobby.reward_window.DynamicRewardWindowContent — DECLARES_METHOD → gui.impl.lobby.reward_window.DynamicRewardWindowContent.handleGoToButton (Runtime class dictionary)
- gui.impl.lobby.reward_window.DynamicRewardWindowContent — DECLARES_METHOD → gui.impl.lobby.reward_window.DynamicRewardWindowContent.handleNextButton (Runtime class dictionary)
- gui.impl.lobby.reward_window.DynamicRewardWindowContent — INHERITS → gui.impl.lobby.reward_window.BaseRewardWindowContent (Runtime class __bases__)
- gui.impl.lobby.reward_window.DynamicRewardWindow — DECLARES_METHOD → gui.impl.lobby.reward_window.DynamicRewardWindow._initialize (Runtime class dictionary)
- gui.impl.lobby.reward_window.DynamicRewardWindow — INHERITS → gui.impl.lobby.reward_window.RewardWindowBase (Runtime class __bases__)
- gui.impl.lobby.reward_window.GiveAwayRewardWindowContent — DECLARES_METHOD → gui.impl.lobby.reward_window.GiveAwayRewardWindowContent._getAwardComposer (Runtime class dictionary)
- gui.impl.lobby.reward_window.GiveAwayRewardWindowContent — DECLARES_METHOD → gui.impl.lobby.reward_window.GiveAwayRewardWindowContent.handleNextButton (Runtime class dictionary)
- gui.impl.lobby.reward_window.GiveAwayRewardWindowContent — INHERITS → gui.impl.lobby.reward_window.QuestRewardWindowContent (Runtime class __bases__)
- gui.impl.lobby.reward_window.GiveAwayRewardWindow — DECLARES_METHOD → gui.impl.lobby.reward_window.GiveAwayRewardWindow._initialize (Runtime class dictionary)
- gui.impl.lobby.reward_window.GiveAwayRewardWindow — INHERITS → gui.impl.lobby.reward_window.RewardWindowBase (Runtime class __bases__)
- gui.impl.lobby.reward_window.IAppLoader — DECLARES_METHOD → gui.impl.lobby.reward_window.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader — DECLARES_METHOD → gui.impl.lobby.reward_window.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader — DECLARES_METHOD → gui.impl.lobby.reward_window.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader — DECLARES_METHOD → gui.impl.lobby.reward_window.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader — DECLARES_METHOD → gui.impl.lobby.reward_window.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader — DECLARES_METHOD → gui.impl.lobby.reward_window.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader — DECLARES_METHOD → gui.impl.lobby.reward_window.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader — DECLARES_METHOD → gui.impl.lobby.reward_window.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader — DECLARES_METHOD → gui.impl.lobby.reward_window.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader — DECLARES_METHOD → gui.impl.lobby.reward_window.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader — DECLARES_METHOD → gui.impl.lobby.reward_window.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader — DECLARES_METHOD → gui.impl.lobby.reward_window.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader — DECLARES_METHOD → gui.impl.lobby.reward_window.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader — DECLARES_METHOD → gui.impl.lobby.reward_window.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader — DECLARES_METHOD → gui.impl.lobby.reward_window.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader — DECLARES_METHOD → gui.impl.lobby.reward_window.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader — DECLARES_METHOD → gui.impl.lobby.reward_window.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader — DECLARES_METHOD → gui.impl.lobby.reward_window.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader — DECLARES_METHOD → gui.impl.lobby.reward_window.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.reward_window.LobbyNotificationWindow — DECLARES_METHOD → gui.impl.lobby.reward_window.LobbyNotificationWindow._getParent (Runtime class dictionary)
- gui.impl.lobby.reward_window.LobbyNotificationWindow — DECLARES_METHOD → gui.impl.lobby.reward_window.LobbyNotificationWindow.load (Runtime class dictionary)
- gui.impl.lobby.reward_window.LobbyNotificationWindow — INHERITS → gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- gui.impl.lobby.reward_window.PackRentVehiclesAwardComposer — DECLARES_METHOD → gui.impl.lobby.reward_window.PackRentVehiclesAwardComposer._packBonuses (Runtime class dictionary)
- gui.impl.lobby.reward_window.PackRentVehiclesAwardComposer — INHERITS → gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer (Runtime class __bases__)
- gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView — DECLARES_METHOD → gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__getOffer (Runtime class dictionary)
- gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView — DECLARES_METHOD → gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__getPackerMap (Runtime class dictionary)
- gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView — DECLARES_METHOD → gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__keySortOrder (Runtime class dictionary)
- gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView — DECLARES_METHOD → gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__onChoseButtonClick (Runtime class dictionary)
- gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView — DECLARES_METHOD → gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__onCloseButtonClick (Runtime class dictionary)
- gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView — DECLARES_METHOD → gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._getBonuses (Runtime class dictionary)
- gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView — DECLARES_METHOD → gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._getEvents (Runtime class dictionary)
- gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView — DECLARES_METHOD → gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._initRewardsList (Runtime class dictionary)
- gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView — DECLARES_METHOD → gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._initialize (Runtime class dictionary)
- gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView — DECLARES_METHOD → gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._setMainRewards (Runtime class dictionary)
- gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView — DECLARES_METHOD → gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._setTitles (Runtime class dictionary)
- gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView — DECLARES_METHOD → gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView — DECLARES_PROPERTY → gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView.viewModel (Runtime property descriptor)
- gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.reward_window.QuestRewardWindowContent — DECLARES_METHOD → gui.impl.lobby.reward_window.QuestRewardWindowContent._finalize (Runtime class dictionary)
- gui.impl.lobby.reward_window.QuestRewardWindowContent — DECLARES_METHOD → gui.impl.lobby.reward_window.QuestRewardWindowContent._getAwardComposer (Runtime class dictionary)
- gui.impl.lobby.reward_window.QuestRewardWindowContent — DECLARES_METHOD → gui.impl.lobby.reward_window.QuestRewardWindowContent._getBonuses (Runtime class dictionary)
- gui.impl.lobby.reward_window.QuestRewardWindowContent — INHERITS → gui.impl.lobby.reward_window.BaseRewardWindowContent (Runtime class __bases__)
- gui.impl.lobby.reward_window.RewardRendererModel — DECLARES_METHOD → gui.impl.lobby.reward_window.RewardRendererModel._initialize (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel — DECLARES_METHOD → gui.impl.lobby.reward_window.RewardRendererModel.getHasCompensation (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel — DECLARES_METHOD → gui.impl.lobby.reward_window.RewardRendererModel.getHighlightType (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel — DECLARES_METHOD → gui.impl.lobby.reward_window.RewardRendererModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel — DECLARES_METHOD → gui.impl.lobby.reward_window.RewardRendererModel.getIconSize (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel — DECLARES_METHOD → gui.impl.lobby.reward_window.RewardRendererModel.getLabelAlign (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel — DECLARES_METHOD → gui.impl.lobby.reward_window.RewardRendererModel.getLabelStr (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel — DECLARES_METHOD → gui.impl.lobby.reward_window.RewardRendererModel.getOverlayType (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel — DECLARES_METHOD → gui.impl.lobby.reward_window.RewardRendererModel.getTooltipId (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel — DECLARES_METHOD → gui.impl.lobby.reward_window.RewardRendererModel.setHasCompensation (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel — DECLARES_METHOD → gui.impl.lobby.reward_window.RewardRendererModel.setHighlightType (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel — DECLARES_METHOD → gui.impl.lobby.reward_window.RewardRendererModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel — DECLARES_METHOD → gui.impl.lobby.reward_window.RewardRendererModel.setIconSize (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel — DECLARES_METHOD → gui.impl.lobby.reward_window.RewardRendererModel.setLabelAlign (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel — DECLARES_METHOD → gui.impl.lobby.reward_window.RewardRendererModel.setLabelStr (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel — DECLARES_METHOD → gui.impl.lobby.reward_window.RewardRendererModel.setOverlayType (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel — DECLARES_METHOD → gui.impl.lobby.reward_window.RewardRendererModel.setTooltipId (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.reward_window.RewardWindowBase — DECLARES_METHOD → gui.impl.lobby.reward_window.RewardWindowBase._finalize (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardWindowBase — DECLARES_METHOD → gui.impl.lobby.reward_window.RewardWindowBase._initialize (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardWindowBase — DECLARES_METHOD → gui.impl.lobby.reward_window.RewardWindowBase._onConfirmBtnClicked (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardWindowBase — DECLARES_METHOD → gui.impl.lobby.reward_window.RewardWindowBase._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardWindowBase — DECLARES_METHOD → gui.impl.lobby.reward_window.RewardWindowBase._onSecondBtnClicked (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardWindowBase — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.reward_window.RewardWindowContentModel — DECLARES_METHOD → gui.impl.lobby.reward_window.RewardWindowContentModel._initialize (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardWindowContentModel — DECLARES_METHOD → gui.impl.lobby.reward_window.RewardWindowContentModel.getEventName (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardWindowContentModel — DECLARES_METHOD → gui.impl.lobby.reward_window.RewardWindowContentModel.getRewardsListType (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardWindowContentModel — DECLARES_METHOD → gui.impl.lobby.reward_window.RewardWindowContentModel.getShowRewards (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardWindowContentModel — DECLARES_METHOD → gui.impl.lobby.reward_window.RewardWindowContentModel.setEventName (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardWindowContentModel — DECLARES_METHOD → gui.impl.lobby.reward_window.RewardWindowContentModel.setShowRewards (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardWindowContentModel — DECLARES_PROPERTY → gui.impl.lobby.reward_window.RewardWindowContentModel.rewardsList (Runtime property descriptor)
- gui.impl.lobby.reward_window.RewardWindowContentModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.reward_window.RewardWindow — INHERITS → gui.impl.lobby.reward_window.RewardWindowBase (Runtime class __bases__)
- gui.impl.lobby.reward_window.SubscriptionRewardViewModel — DECLARES_METHOD → gui.impl.lobby.reward_window.SubscriptionRewardViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.reward_window.SubscriptionRewardViewModel — DECLARES_METHOD → gui.impl.lobby.reward_window.SubscriptionRewardViewModel.getDescText (Runtime class dictionary)
- gui.impl.lobby.reward_window.SubscriptionRewardViewModel — DECLARES_METHOD → gui.impl.lobby.reward_window.SubscriptionRewardViewModel.getHasSelectiveRewards (Runtime class dictionary)
- gui.impl.lobby.reward_window.SubscriptionRewardViewModel — DECLARES_METHOD → gui.impl.lobby.reward_window.SubscriptionRewardViewModel.getMainRewards (Runtime class dictionary)
- gui.impl.lobby.reward_window.SubscriptionRewardViewModel — DECLARES_METHOD → gui.impl.lobby.reward_window.SubscriptionRewardViewModel.getMainRewardsType (Runtime class dictionary)
- gui.impl.lobby.reward_window.SubscriptionRewardViewModel — DECLARES_METHOD → gui.impl.lobby.reward_window.SubscriptionRewardViewModel.getRewards (Runtime class dictionary)
- gui.impl.lobby.reward_window.SubscriptionRewardViewModel — DECLARES_METHOD → gui.impl.lobby.reward_window.SubscriptionRewardViewModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.reward_window.SubscriptionRewardViewModel — DECLARES_METHOD → gui.impl.lobby.reward_window.SubscriptionRewardViewModel.getSubscriptionTitle (Runtime class dictionary)
- gui.impl.lobby.reward_window.SubscriptionRewardViewModel — DECLARES_METHOD → gui.impl.lobby.reward_window.SubscriptionRewardViewModel.setDescText (Runtime class dictionary)
- gui.impl.lobby.reward_window.SubscriptionRewardViewModel — DECLARES_METHOD → gui.impl.lobby.reward_window.SubscriptionRewardViewModel.setHasSelectiveRewards (Runtime class dictionary)
- gui.impl.lobby.reward_window.SubscriptionRewardViewModel — DECLARES_METHOD → gui.impl.lobby.reward_window.SubscriptionRewardViewModel.setMainRewards (Runtime class dictionary)
- gui.impl.lobby.reward_window.SubscriptionRewardViewModel — DECLARES_METHOD → gui.impl.lobby.reward_window.SubscriptionRewardViewModel.setRewards (Runtime class dictionary)
- gui.impl.lobby.reward_window.SubscriptionRewardViewModel — DECLARES_METHOD → gui.impl.lobby.reward_window.SubscriptionRewardViewModel.setSubscriptionTitle (Runtime class dictionary)
- gui.impl.lobby.reward_window.SubscriptionRewardViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.reward_window.TooltipData — DECLARES_METHOD → gui.impl.lobby.reward_window.TooltipData._asdict (Runtime class dictionary)
- gui.impl.lobby.reward_window.TooltipData — DECLARES_METHOD → gui.impl.lobby.reward_window.TooltipData._make (Runtime class dictionary)
- gui.impl.lobby.reward_window.TooltipData — DECLARES_METHOD → gui.impl.lobby.reward_window.TooltipData._replace (Runtime class dictionary)
- gui.impl.lobby.reward_window.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.reward_window.TooltipData.isSpecial (Runtime property descriptor)
- gui.impl.lobby.reward_window.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.reward_window.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.impl.lobby.reward_window.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.reward_window.TooltipData.specialAlias (Runtime property descriptor)
- gui.impl.lobby.reward_window.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.reward_window.TooltipData.specialArgs (Runtime property descriptor)
- gui.impl.lobby.reward_window.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.reward_window.TooltipData.tooltip (Runtime property descriptor)
- gui.impl.lobby.reward_window.TooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.reward_window.TwitchRewardWindow — INHERITS → gui.impl.pub.lobby_window.LobbyNotificationWindow (Runtime class __bases__)
- gui.impl.lobby.reward_window.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.reward_window.ViewFlags — DECLARES_METHOD → gui.impl.lobby.reward_window.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.reward_window.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.reward_window.ViewImpl — DECLARES_METHOD → gui.impl.lobby.reward_window.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.reward_window.ViewImpl — DECLARES_METHOD → gui.impl.lobby.reward_window.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.reward_window.ViewImpl — DECLARES_METHOD → gui.impl.lobby.reward_window.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.reward_window.ViewImpl — DECLARES_METHOD → gui.impl.lobby.reward_window.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.reward_window.ViewImpl — DECLARES_METHOD → gui.impl.lobby.reward_window.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.reward_window.ViewImpl — DECLARES_METHOD → gui.impl.lobby.reward_window.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.reward_window.ViewImpl — DECLARES_METHOD → gui.impl.lobby.reward_window.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.reward_window.ViewImpl — DECLARES_METHOD → gui.impl.lobby.reward_window.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.reward_window.ViewImpl — DECLARES_METHOD → gui.impl.lobby.reward_window.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.reward_window.ViewImpl — DECLARES_METHOD → gui.impl.lobby.reward_window.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.reward_window.ViewImpl — DECLARES_METHOD → gui.impl.lobby.reward_window.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.reward_window.ViewImpl — DECLARES_METHOD → gui.impl.lobby.reward_window.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.reward_window.ViewImpl — DECLARES_METHOD → gui.impl.lobby.reward_window.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.reward_window.ViewImpl — DECLARES_METHOD → gui.impl.lobby.reward_window.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.reward_window.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.reward_window.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.reward_window.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.reward_window.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.impl.lobby.reward_window.ViewSettings — DECLARES_METHOD → gui.impl.lobby.reward_window.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.reward_window.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.reward_window.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.reward_window.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.reward_window.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.reward_window.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.reward_window.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.reward_window.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.reward_window.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.reward_window.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.reward_window.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.reward_window.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.reward_window.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.reward_window.WindowImpl — DECLARES_METHOD → gui.impl.lobby.reward_window.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.reward_window.WindowImpl — DECLARES_METHOD → gui.impl.lobby.reward_window.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.reward_window.WindowImpl — DECLARES_METHOD → gui.impl.lobby.reward_window.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.reward_window.WindowImpl — DECLARES_METHOD → gui.impl.lobby.reward_window.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.reward_window.WindowImpl — DECLARES_METHOD → gui.impl.lobby.reward_window.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.reward_window.WindowImpl — DECLARES_METHOD → gui.impl.lobby.reward_window.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.reward_window.WindowImpl — DECLARES_METHOD → gui.impl.lobby.reward_window.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.reward_window.WindowImpl — DECLARES_PROPERTY → gui.impl.lobby.reward_window.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.reward_window.WindowImpl — DECLARES_PROPERTY → gui.impl.lobby.reward_window.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.reward_window.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.reward_window.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.reward_window.WindowView — DECLARES_PROPERTY → gui.impl.lobby.reward_window.WindowView.viewModel (Runtime property descriptor)
- gui.impl.lobby.reward_window.WindowView — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.reward_window — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.reward_window — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.reward_window — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:10Z | runtime_introspection | Read-only REPL inventory: 194 symbols and 188 relationships.
