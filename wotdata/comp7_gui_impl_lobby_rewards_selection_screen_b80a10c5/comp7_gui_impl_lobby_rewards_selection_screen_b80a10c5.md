# comp7.gui.impl.lobby.rewards_selection_screen runtime API

- Module: comp7.gui.impl.lobby.rewards_selection_screen
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:57:40Z
- Symbols: 90
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.rewards_selection_screen

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "COMP7_OFFER_YEARLY_REWARD_TOKEN_PREFIX", 
    "Comp7RewardsSelectionView", 
    "Comp7RewardsSelectionWindow", 
    "Comp7SelectableRewardManager", 
    "Comp7SelectableRewardType", 
    "Enum", 
    "IGuiLoader", 
    "LobbyWindow", 
    "MetaRootViews", 
    "R", 
    "RES_SUCCESS", 
    "RewardsSelectionScreenModel", 
    "SelectableRewardBase", 
    "SystemMessages", 
    "TABS_PRIORITY", 
    "WEEKLY_TAB_PARTIAL", 
    "WindowFlags", 
    "YEARLY_TAB_PARTIAL", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getComp7OfferWeeklyQuestsRewardTokenPrefix", 
    "offerRewardCategoryToken", 
    "showComp7SelectedRewardsScreen", 
    "typing"
  ]
}

### comp7.gui.impl.lobby.rewards_selection_screen.COMP7_OFFER_YEARLY_REWARD_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_Comp7RewardsSelectionView__getSelectedMetaTabId", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getDefaultTab", 
    "_getRewardType", 
    "_getTypesSortKey", 
    "_helper", 
    "_processReceivedRewards"
  ], 
  "bases": [
    "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
  ]
}

### comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView._Comp7RewardsSelectionView__getSelectedMetaTabId

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView._getDefaultTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_selection_screen.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView._getRewardType

- Kind: method
- Signature: (self, reward)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reward"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_selection_screen.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView._getTypesSortKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_selection_screen.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView._processReceivedRewards

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_selection_screen.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_Comp7RewardsSelectionWindow__rewardTokens", 
    "tokenCondition"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionWindow.tokenCondition

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_selection_screen.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_Comp7SelectableRewardManager__getTokenGiftCount", 
    "_FEATURE", 
    "_offersDataProvider", 
    "getBonusOfferToken", 
    "getGiftCount", 
    "getGiftCountPerToken", 
    "getTabTooltipData"
  ], 
  "bases": [
    "gui.selectable_reward.common.SelectableRewardManager"
  ]
}

### comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager._Comp7SelectableRewardManager__getTokenGiftCount

- Kind: method
- Signature: (cls, token, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "token", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/selectable_reward/common.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager.getBonusOfferToken

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/selectable_reward/common.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager.getGiftCount

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/selectable_reward/common.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager.getGiftCountPerToken

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/selectable_reward/common.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager.getTabTooltipData

- Kind: method
- Signature: (cls, selectableBonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "selectableBonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/selectable_reward/common.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "NONE", 
    "WEEKLY_QUESTS", 
    "YEARLY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.rewards_selection_screen.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.rewards_selection_screen.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader"
}

### comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader"
}

### comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader"
}

### comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader"
}

### comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader"
}

### comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader"
}

### comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader"
}

### comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader"
}

### comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader"
}

### comp7.gui.impl.lobby.rewards_selection_screen.LobbyWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_LobbyWindow__appLoader", 
    "_LobbyWindow__gui", 
    "_LobbyWindow__loadedWindowPredicate", 
    "_getParent", 
    "getInstances"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### comp7.gui.impl.lobby.rewards_selection_screen.LobbyWindow._LobbyWindow__loadedWindowPredicate

- Kind: method
- Signature: (cls, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.LobbyWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/lobby_window.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.LobbyWindow._getParent

- Kind: method
- Signature: (self, parent, content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.LobbyWindow", 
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
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.LobbyWindow.getInstances

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.LobbyWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/lobby_window.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.MetaRootViews

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "LEADERBOARD", 
    "PROGRESSION", 
    "RANKREWARDS", 
    "SHOP", 
    "WEEKLYQUESTS", 
    "YEARLYREWARDS", 
    "YEARLYSTATISTICS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.rewards_selection_screen.RES_SUCCESS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### comp7.gui.impl.lobby.rewards_selection_screen.RewardsSelectionScreenModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_initialize"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.selectable_reward_base_model.SelectableRewardBaseModel"
  ]
}

### comp7.gui.impl.lobby.rewards_selection_screen.RewardsSelectionScreenModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.RewardsSelectionScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_selection_screen_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 54, 
  "attribute_names": [
    "_SelectableRewardBase__addItemToOrder", 
    "_SelectableRewardBase__cart", 
    "_SelectableRewardBase__checkTabLimit", 
    "_SelectableRewardBase__createReward", 
    "_SelectableRewardBase__fillRewards", 
    "_SelectableRewardBase__fillTabs", 
    "_SelectableRewardBase__getName", 
    "_SelectableRewardBase__getTotalCount", 
    "_SelectableRewardBase__getTotalTabCount", 
    "_SelectableRewardBase__prepareRewardsData", 
    "_SelectableRewardBase__processRewards", 
    "_SelectableRewardBase__processTabs", 
    "_SelectableRewardBase__selectTab", 
    "_SelectableRewardBase__selectableRewards", 
    "_SelectableRewardBase__selectedTab", 
    "_SelectableRewardBase__tabs", 
    "_SelectableRewardBase__updateReward", 
    "_SelectableRewardBase__updateRewardViewModel", 
    "_SelectableRewardBase__updateRewardsState", 
    "_SelectableRewardBase__updateTabViewModel", 
    "_SelectableRewardBase__updateTotalCount", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCart", 
    "_getDefaultTab", 
    "_getItemsSortKey", 
    "_getReceivedRewards", 
    "_getRewardType", 
    "_getRewardsInCartCount", 
    "_getTabs", 
    "_getTypesSortKey", 
    "_helper", 
    "_initialize", 
    "_iterSelectableBonus", 
    "_makeOrder", 
    "_onCloseClick", 
    "_onLoading", 
    "_onOkClick", 
    "_onRewardAdd", 
    "_onRewardReduce", 
    "_onTabClick", 
    "_packer", 
    "_processReceivedRewards", 
    "_setCart", 
    "_setTabs", 
    "_sortCart", 
    "_sortContent", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__addItemToOrder

- Kind: method
- Signature: (cls, order, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "order", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__checkTabLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__createReward

- Kind: method
- Signature: (self, rewards, rewardName, gift, giftID, selectableReward)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "rewards", 
      "rewardName", 
      "gift", 
      "giftID", 
      "selectableReward"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__fillRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tabName", 
      "initial"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__fillTabs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__getName

- Kind: method
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__getTotalCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__getTotalTabCount

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__prepareRewardsData

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__processRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__processTabs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__selectTab

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tabName", 
      "initial"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__updateReward

- Kind: method
- Signature: (rewards, rewardName, gift, giftID, selectableReward)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "rewards", 
      "rewardName", 
      "gift", 
      "giftID", 
      "selectableReward"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__updateRewardViewModel

- Kind: method
- Signature: (self, rewardName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__updateRewardsState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__updateTabViewModel

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__updateTotalCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._getCart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._getDefaultTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._getItemsSortKey

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._getReceivedRewards

- Kind: method
- Signature: (self, rewardName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._getRewardType

- Kind: method
- Signature: (self, reward)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reward"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._getRewardsInCartCount

- Kind: method
- Signature: (self, rewardName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._getTabs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._getTypesSortKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._iterSelectableBonus

- Kind: method
- Signature: (self, cart)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cart"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._makeOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._onCloseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._onOkClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._onRewardAdd

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._onRewardReduce

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._onTabClick

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._processReceivedRewards

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._setCart

- Kind: method
- Signature: (self, cart)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cart"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._setTabs

- Kind: method
- Signature: (self, tabs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._sortCart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._sortContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/selectable_reward_base.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

### comp7.gui.impl.lobby.rewards_selection_screen.WEEKLY_TAB_PARTIAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.impl.lobby.rewards_selection_screen.WindowFlags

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

### comp7.gui.impl.lobby.rewards_selection_screen.YEARLY_TAB_PARTIAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.impl.lobby.rewards_selection_screen.getComp7OfferWeeklyQuestsRewardTokenPrefix

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.offerRewardCategoryToken

- Kind: function
- Signature: (token, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "token", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/common/comp7_common_const.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.rewards_selection_screen.showComp7SelectedRewardsScreen

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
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

- comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView._Comp7RewardsSelectionView__getSelectedMetaTabId (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView._getDefaultTab (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView._getRewardType (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView._getTypesSortKey (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView._processReceivedRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView — INHERITS → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionWindow — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionWindow.tokenCondition (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionWindow — INHERITS → gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager._Comp7SelectableRewardManager__getTokenGiftCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager.getBonusOfferToken (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager.getGiftCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager.getGiftCountPerToken (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager.getTabTooltipData (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager — INHERITS → gui.selectable_reward.common.SelectableRewardManager (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardType — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_selection_screen.Enum — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.Enum._convert (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.init (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.entitiesFactory (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.formatters (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.layoutManager (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.resourceManager (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.scale (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.systemLocale (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.tutorial (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.uiLogger (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.windowsManager (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_selection_screen.LobbyWindow — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.LobbyWindow._LobbyWindow__loadedWindowPredicate (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.LobbyWindow — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.LobbyWindow._getParent (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.LobbyWindow — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.LobbyWindow.getInstances (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.LobbyWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_selection_screen.MetaRootViews — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_selection_screen.RewardsSelectionScreenModel — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.RewardsSelectionScreenModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.RewardsSelectionScreenModel — INHERITS → gui.impl.gen.view_models.views.lobby.common.selectable_reward_base_model.SelectableRewardBaseModel (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__addItemToOrder (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__checkTabLimit (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__createReward (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__fillRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__fillTabs (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__getName (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__getTotalCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__getTotalTabCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__prepareRewardsData (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__processRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__processTabs (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__selectTab (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__updateReward (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__updateRewardViewModel (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__updateRewardsState (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__updateTabViewModel (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__updateTotalCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._getCart (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._getDefaultTab (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._getItemsSortKey (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._getReceivedRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._getRewardType (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._getRewardsInCartCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._getTabs (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._getTypesSortKey (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._iterSelectableBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._makeOrder (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._onCloseClick (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._onOkClick (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._onRewardAdd (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._onRewardReduce (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._onTabClick (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._processReceivedRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._setCart (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._setTabs (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._sortCart (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._sortContent (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_METHOD → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase.getTooltipData (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — DECLARES_PROPERTY → comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_selection_screen.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_selection_screen — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- comp7.gui.impl.lobby.rewards_selection_screen — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- comp7.gui.impl.lobby.rewards_selection_screen — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.rewards_selection_screen — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:57:40Z | runtime_introspection | Read-only REPL inventory: 90 symbols and 86 relationships.
