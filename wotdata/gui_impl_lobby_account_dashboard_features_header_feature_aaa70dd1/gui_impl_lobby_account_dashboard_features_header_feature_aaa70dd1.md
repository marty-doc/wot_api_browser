# gui.impl.lobby.account_dashboard.features.header_feature runtime API

- Module: gui.impl.lobby.account_dashboard.features.header_feature
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:18:11Z
- Symbols: 147
- Resources: 0

## Runtime symbols

### gui.impl.lobby.account_dashboard.features.header_feature

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "BigWorld", 
    "ClanShortInfoTooltipContent", 
    "DialogButtons", 
    "EmblemSize", 
    "FeatureItem", 
    "HangarTooltipView", 
    "HeaderFeature", 
    "IBadgesController", 
    "IItemsCache", 
    "IPlatoonController", 
    "ISteamCompletionController", 
    "IWGNPSteamAccRequestController", 
    "IWebController", 
    "R", 
    "StatusTypes", 
    "WeakMethodProxy", 
    "_logger", 
    "backport", 
    "dependency", 
    "event_dispatcher", 
    "g_clientUpdateManager", 
    "getClanEmblemURL", 
    "getClanRoleName", 
    "logging", 
    "replaceNoneKwargsModel", 
    "showSteamAddEmailOverlay", 
    "showSteamConfirmEmailOverlay", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.lobby.account_dashboard.features.header_feature.ClanShortInfoTooltipContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ClanShortInfoTooltipContent__webCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "onClanEmblem32x32Received", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "gui.shared.view_helpers.emblems.ClanEmblemsHelper"
  ]
}

### gui.impl.lobby.account_dashboard.features.header_feature.ClanShortInfoTooltipContent.onClanEmblem32x32Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.ClanShortInfoTooltipContent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clanDbID", 
      "emblem"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/clans.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.ClanShortInfoTooltipContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.ClanShortInfoTooltipContent"
}

### gui.impl.lobby.account_dashboard.features.header_feature.DialogButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.account_dashboard.features.header_feature.EmblemSize

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "SIZE_128", 
    "SIZE_16", 
    "SIZE_256", 
    "SIZE_32", 
    "SIZE_64", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_fillModel", 
    "createPopOverContent", 
    "createToolTipContent", 
    "fill", 
    "finalize", 
    "getViewModel", 
    "initialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem._fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/base.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/base.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/base.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem.fill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/base.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/base.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/base.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/base.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.HangarTooltipView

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
    "_fillModel", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.account_dashboard.features.header_feature.HangarTooltipView._fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HangarTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_completion/tooltips/hangar_tooltip_view.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.HangarTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HangarTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_completion/tooltips/hangar_tooltip_view.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_HeaderFeature__askEmailStatus", 
    "_HeaderFeature__badgesController", 
    "_HeaderFeature__createHangarTooltipView", 
    "_HeaderFeature__itemsCache", 
    "_HeaderFeature__onAccountInfoButtonClick", 
    "_HeaderFeature__onBadgesChanged", 
    "_HeaderFeature__onClanInfoChanged", 
    "_HeaderFeature__onEmailButtonClicked", 
    "_HeaderFeature__onShowBadges", 
    "_HeaderFeature__platoonCtrl", 
    "_HeaderFeature__setBadge", 
    "_HeaderFeature__steamRegistrationCtrl", 
    "_HeaderFeature__webCtrl", 
    "_HeaderFeature__wgnpSteamAccCtrl", 
    "_fillModel", 
    "_setEmailActionNeeded", 
    "_setEmailConfirmed", 
    "_updateBadges", 
    "_updateClanInfo", 
    "createToolTipContent", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
  ]
}

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._HeaderFeature__askEmailStatus

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._HeaderFeature__createHangarTooltipView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/header_feature.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._HeaderFeature__onAccountInfoButtonClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/header_feature.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._HeaderFeature__onBadgesChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/header_feature.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._HeaderFeature__onClanInfoChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/header_feature.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._HeaderFeature__onEmailButtonClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/header_feature.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._HeaderFeature__onShowBadges

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/header_feature.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._HeaderFeature__setBadge

- Kind: method
- Signature: (setter, badge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "setter", 
      "badge"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/header_feature.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/header_feature.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._setEmailActionNeeded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._setEmailConfirmed

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._updateBadges

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._updateClanInfo

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/header_feature.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/header_feature.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/header_feature.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IBadgesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getPrefix", 
    "getSuffix", 
    "onUpdated", 
    "select"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.account_dashboard.features.header_feature.IBadgesController.getPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IBadgesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IBadgesController.getSuffix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IBadgesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IBadgesController.select

- Kind: method
- Signature: (self, badges)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IBadgesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "badges"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache"
}

### gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache"
}

### gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache"
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "startAutoSearchOnUnitJoin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hideOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "toggleUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "player", 
      "role"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tierLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isExit", 
      "ignoreConfirmation", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slots"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "mapID", 
      "entity", 
      "currentVehicle", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "platoonTank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xPopoverOffset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skipAmmocheck", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "isAddEmailOverlayShown", 
    "isConfirmEmailOverlayAllowed", 
    "isLockNotificationManagerNeeded", 
    "isSteamAccount", 
    "setAddEmailOverlayShown", 
    "setConfirmEmailOverlayAllowed"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController.isAddEmailOverlayShown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController"
}

### gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController.isConfirmEmailOverlayAllowed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController"
}

### gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController.isLockNotificationManagerNeeded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController"
}

### gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController.isSteamAccount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController"
}

### gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController.setAddEmailOverlayShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController.setConfirmEmailOverlayAllowed

- Kind: method
- Signature: (self, isAllowed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isAllowed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addEmail", 
    "confirmEmail", 
    "emailAddedTime", 
    "getEmailStatus", 
    "statusEvents"
  ], 
  "bases": [
    "skeletons.gui.platform.wgnp_controllers.IWGNPRequestController"
  ]
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController.addEmail

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController.confirmEmail

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController.emailAddedTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController"
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController.getEmailStatus

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController.statusEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController"
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "force", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController"
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbIDs", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceLogin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.StatusTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ADDED", 
    "ADD_NEEDED", 
    "CONFIRMATION_SENT", 
    "CONFIRMED", 
    "PROCESSING", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.account_dashboard.features.header_feature.WeakMethodProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.account_dashboard.features.header_feature._logger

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

### gui.impl.lobby.account_dashboard.features.header_feature.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.impl.lobby.account_dashboard.features.header_feature.getClanEmblemURL

- Kind: function
- Signature: (clanDbID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "clanDbID", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/emblems.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.getClanRoleName

- Kind: function
- Signature: (role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "role"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/settings.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.replaceNoneKwargsModel

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.showSteamAddEmailOverlay

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.showSteamConfirmEmailOverlay

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.header_feature.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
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

- gui.impl.lobby.account_dashboard.features.header_feature.ClanShortInfoTooltipContent — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.ClanShortInfoTooltipContent.onClanEmblem32x32Received (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.ClanShortInfoTooltipContent — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.header_feature.ClanShortInfoTooltipContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.header_feature.ClanShortInfoTooltipContent — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.header_feature.ClanShortInfoTooltipContent — INHERITS → gui.shared.view_helpers.emblems.ClanEmblemsHelper (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.header_feature.DialogButtons — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.header_feature.EmblemSize — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem.fill (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem.getViewModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.header_feature.HangarTooltipView — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.HangarTooltipView._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HangarTooltipView — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.HangarTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HangarTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._HeaderFeature__askEmailStatus (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._HeaderFeature__createHangarTooltipView (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._HeaderFeature__onAccountInfoButtonClick (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._HeaderFeature__onBadgesChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._HeaderFeature__onClanInfoChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._HeaderFeature__onEmailButtonClicked (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._HeaderFeature__onShowBadges (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._HeaderFeature__setBadge (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._setEmailActionNeeded (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._setEmailConfirmed (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._updateBadges (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._updateClanInfo (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature — INHERITS → gui.impl.lobby.account_dashboard.features.base.FeatureItem (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.header_feature.IBadgesController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IBadgesController.getPrefix (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IBadgesController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IBadgesController.getSuffix (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IBadgesController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IBadgesController.select (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IBadgesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController.setAddEmailOverlayShown (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController.setConfirmEmailOverlayAllowed (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController.isAddEmailOverlayShown (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController.isConfirmEmailOverlayAllowed (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController.isLockNotificationManagerNeeded (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController.isSteamAccount (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController.addEmail (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController.confirmEmail (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController.getEmailStatus (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController.emailAddedTime (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController.statusEvents (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController — INHERITS → skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IWebController.addListener (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IWebController.changeState (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IWebController.fini (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IWebController.getAccountProfile (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IWebController.getClanCommonData (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IWebController.getClanDbID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IWebController.getClanDossier (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IWebController.getLimits (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IWebController.getStateID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IWebController.getWebRequester (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IWebController.init (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IWebController.invalidate (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IWebController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IWebController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IWebController.isLoggedOn (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IWebController.login (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IWebController.onStateUpdated (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IWebController.removeListener (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IWebController.requestUsers (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IWebController.resyncLogin (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IWebController.sendRequest (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IWebController.start (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IWebController.stop (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.header_feature.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.header_feature.IWebController.isStarted (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.header_feature.StatusTypes — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.header_feature.WeakMethodProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.header_feature — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.account_dashboard.features.header_feature — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.impl.lobby.account_dashboard.features.header_feature — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.features.header_feature — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.features.header_feature — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.features.header_feature — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.features.header_feature — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.features.header_feature — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:18:11Z | runtime_introspection | Read-only REPL inventory: 147 symbols and 146 relationships.
