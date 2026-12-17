# gui.impl.lobby.account_dashboard.account_dashboard_view runtime API

- Module: gui.impl.lobby.account_dashboard.account_dashboard_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:18:08Z
- Symbols: 225
- Resources: 0

## Runtime symbols

### gui.impl.lobby.account_dashboard.account_dashboard_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ACC_DASHBOARD_SOUND_SPACE", 
    "AccountDashboardModel", 
    "AccountDashboardView", 
    "BonusXPFeature", 
    "CONST_CONTAINER", 
    "DogTagsFeature", 
    "ExcludedMapsFeature", 
    "Feature", 
    "HeaderFeature", 
    "ILobbyContext", 
    "ParentalControlFeature", 
    "PremiumAccountFeature", 
    "PremiumQuestsFeature", 
    "ReserveStockFeature", 
    "SubscriptionsFeature", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "Waiting", 
    "WotPlusAccountDashboardLogger", 
    "_logger", 
    "dependency", 
    "getLobbyStateMachine", 
    "logging"
  ]
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ACC_DASHBOARD_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_initialize", 
    "bonusXp", 
    "dogTags", 
    "excludedMaps", 
    "getBonusXpType", 
    "getDogTagsType", 
    "getExcludedMapsType", 
    "getHeaderType", 
    "getIsParentalControlEnabled", 
    "getIsPlayerSubscriptionsEntrypointHidden", 
    "getParentalControlType", 
    "getPremiumAccountType", 
    "getPremiumQuestsType", 
    "getReserveStockType", 
    "getSubscriptionsType", 
    "header", 
    "onClose", 
    "parentalControl", 
    "premiumAccount", 
    "premiumQuests", 
    "reserveStock", 
    "setIsParentalControlEnabled", 
    "setIsPlayerSubscriptionsEntrypointHidden", 
    "subscriptions"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/account_dashboard/account_dashboard_model.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.bonusXp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel"
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.dogTags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel"
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.excludedMaps

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel"
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getBonusXpType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/account_dashboard/account_dashboard_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getDogTagsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/account_dashboard/account_dashboard_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getExcludedMapsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/account_dashboard/account_dashboard_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getHeaderType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/account_dashboard/account_dashboard_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getIsParentalControlEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/account_dashboard/account_dashboard_model.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getIsPlayerSubscriptionsEntrypointHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/account_dashboard/account_dashboard_model.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getParentalControlType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/account_dashboard/account_dashboard_model.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getPremiumAccountType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/account_dashboard/account_dashboard_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getPremiumQuestsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/account_dashboard/account_dashboard_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getReserveStockType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/account_dashboard/account_dashboard_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getSubscriptionsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/account_dashboard/account_dashboard_model.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.header

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel"
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.parentalControl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel"
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.premiumAccount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel"
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.premiumQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel"
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.reserveStock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel"
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.setIsParentalControlEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/account_dashboard/account_dashboard_model.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.setIsPlayerSubscriptionsEntrypointHidden

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/account_dashboard/account_dashboard_model.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.subscriptions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel"
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_AccountDashboardView__lobbyContext", 
    "_AccountDashboardView__onClose", 
    "_COMMON_SOUND_SPACE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_features", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "_wotPlusUILogger", 
    "createPopOverContent", 
    "createToolTipContent", 
    "modelDataControllers", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView._AccountDashboardView__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/account_dashboard_view.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/account_dashboard_view.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/account_dashboard_view.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/account_dashboard_view.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/account_dashboard_view.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/account_dashboard_view.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView"
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_BonusXPFeature__gameSession", 
    "_BonusXPFeature__itemsCache", 
    "_BonusXPFeature__lobbyContext", 
    "_BonusXPFeature__onClick", 
    "_BonusXPFeature__onUpdate", 
    "_BonusXPFeature__startListening", 
    "_BonusXPFeature__stopListening", 
    "_BonusXPFeature__updateModel", 
    "_BonusXPFeature__wotPlusController", 
    "_fillModel", 
    "_onConfigModelUpdated", 
    "_onServerSettingsChange", 
    "_onWotPlusChange", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
  ]
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._BonusXPFeature__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/bonus_xp_feature.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._BonusXPFeature__onUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/bonus_xp_feature.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._BonusXPFeature__startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/bonus_xp_feature.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._BonusXPFeature__stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/bonus_xp_feature.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._BonusXPFeature__updateModel

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/bonus_xp_feature.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gpKey"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/bonus_xp_feature.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/bonus_xp_feature.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._onWotPlusChange

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/bonus_xp_feature.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/bonus_xp_feature.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/bonus_xp_feature.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_DogTagsFeature__gameSession", 
    "_DogTagsFeature__limitedUIController", 
    "_DogTagsFeature__lobbyContext", 
    "_DogTagsFeature__onAccountSettingsChanging", 
    "_DogTagsFeature__onAnimatedDogTagClick", 
    "_DogTagsFeature__onCountersUpdated", 
    "_DogTagsFeature__onCustomizableDogTagClick", 
    "_DogTagsFeature__onDogTagDataChanged", 
    "_DogTagsFeature__onLuiRuleDogTagCompleted", 
    "_DogTagsFeature__onServerSettingsChanged", 
    "_DogTagsFeature__updateModel", 
    "_DogTagsFeature__updatePrem", 
    "_animatedComposer", 
    "_customizableComposer", 
    "_dtHelper", 
    "_fillModel", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
  ]
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__onAccountSettingsChanging

- Kind: method
- Signature: (self, key, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/dog_tags_feature.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__onAnimatedDogTagClick

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/dog_tags_feature.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__onCountersUpdated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/dog_tags_feature.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__onCustomizableDogTagClick

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/dog_tags_feature.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__onDogTagDataChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/dog_tags_feature.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__onLuiRuleDogTagCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/dog_tags_feature.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/dog_tags_feature.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__updateModel

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__updatePrem

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/dog_tags_feature.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/dog_tags_feature.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/dog_tags_feature.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/dog_tags_feature.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_ExcludedMapsFeature__gameSession", 
    "_ExcludedMapsFeature__itemsCache", 
    "_ExcludedMapsFeature__lobbyContext", 
    "_ExcludedMapsFeature__onClick", 
    "_ExcludedMapsFeature__onPreferredMapsChanged", 
    "_ExcludedMapsFeature__onPremiumNotify", 
    "_ExcludedMapsFeature__onServerSettingsChanged", 
    "_ExcludedMapsFeature__onWotPlusChanged", 
    "_ExcludedMapsFeature__update", 
    "_ExcludedMapsFeature__wotPlus", 
    "_fillModel", 
    "_onConfigModelUpdated", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
  ]
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature._ExcludedMapsFeature__onClick

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/excluded_maps_feature.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature._ExcludedMapsFeature__onPreferredMapsChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/excluded_maps_feature.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature._ExcludedMapsFeature__onPremiumNotify

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/excluded_maps_feature.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature._ExcludedMapsFeature__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/excluded_maps_feature.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature._ExcludedMapsFeature__onWotPlusChanged

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/excluded_maps_feature.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature._ExcludedMapsFeature__update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature._fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/excluded_maps_feature.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature._onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gpKey"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/excluded_maps_feature.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/excluded_maps_feature.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/excluded_maps_feature.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.Feature

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BONUS_XP", 
    "DOG_TAGS", 
    "EXCLUDED_MAPS", 
    "HEADER", 
    "PARENTAL_CONTROL", 
    "PREMIUM_ACCOUNT", 
    "PREMIUM_QUESTS", 
    "RESERVER_STOCK", 
    "SUBSCRIPTIONS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature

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

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._HeaderFeature__askEmailStatus

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._HeaderFeature__createHangarTooltipView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._HeaderFeature__onAccountInfoButtonClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._HeaderFeature__onBadgesChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._HeaderFeature__onClanInfoChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._HeaderFeature__onEmailButtonClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._HeaderFeature__onShowBadges

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._HeaderFeature__setBadge

- Kind: method
- Signature: (setter, badge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._setEmailActionNeeded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._setEmailConfirmed

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._updateBadges

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._updateClanInfo

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ParentalControlFeature__gameSession", 
    "_ParentalControlFeature__itemsCache", 
    "_ParentalControlFeature__onParentControlNotify", 
    "_ParentalControlFeature__update", 
    "_fillModel", 
    "createPopOverContent", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
  ]
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature._ParentalControlFeature__onParentControlNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/parental_control_feature.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature._ParentalControlFeature__update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature._fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/parental_control_feature.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/parental_control_feature.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/parental_control_feature.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/parental_control_feature.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_PremiumAccountFeature__gameSession", 
    "_PremiumAccountFeature__getStatsRequester", 
    "_PremiumAccountFeature__getTimeLeft", 
    "_PremiumAccountFeature__itemsCache", 
    "_PremiumAccountFeature__lobbyContext", 
    "_PremiumAccountFeature__onClick", 
    "_PremiumAccountFeature__onPremiumStatusChanged", 
    "_PremiumAccountFeature__onSettingsChange", 
    "_PremiumAccountFeature__onStatsChanged", 
    "_PremiumAccountFeature__setPremBonusValues", 
    "_PremiumAccountFeature__startListening", 
    "_PremiumAccountFeature__stopListening", 
    "_PremiumAccountFeature__toPercents", 
    "_PremiumAccountFeature__updatePremState", 
    "_fillModel", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
  ]
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__getStatsRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/premium_account_feature.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__getTimeLeft

- Kind: method
- Signature: (self, premType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "premType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/premium_account_feature.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__onClick

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/premium_account_feature.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__onPremiumStatusChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/premium_account_feature.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__onSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/premium_account_feature.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__onStatsChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/premium_account_feature.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__setPremBonusValues

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/premium_account_feature.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/premium_account_feature.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__toPercents

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/premium_account_feature.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__updatePremState

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/premium_account_feature.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/premium_account_feature.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/premium_account_feature.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "NO_PREMIUM", 
    "_PremiumQuestsFeature__onPremiumChange", 
    "_PremiumQuestsFeature__onServerSettingsChange", 
    "_PremiumQuestsFeature__updateModel", 
    "_fillModel", 
    "_gameSession", 
    "_itemsCache", 
    "_lobbyContext", 
    "finalize", 
    "initialize", 
    "onClick"
  ], 
  "bases": [
    "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
  ]
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature._PremiumQuestsFeature__onPremiumChange

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/premium_quests_feature.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature._PremiumQuestsFeature__onServerSettingsChange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/premium_quests_feature.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature._PremiumQuestsFeature__updateModel

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature._fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/premium_quests_feature.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/premium_quests_feature.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/premium_quests_feature.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature.onClick

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/premium_quests_feature.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_ReserveStockFeature__isTankPremiumActive", 
    "_ReserveStockFeature__isWotPlusActive", 
    "_ReserveStockFeature__onClick", 
    "_fillModel", 
    "_gameSession", 
    "_itemsCache", 
    "_lobbyContext", 
    "_onConfigModelUpdated", 
    "_onPiggyBankChanged", 
    "_onPremiumNotify", 
    "_onServerSettingsChange", 
    "_onVehiclesInventoryUpdate", 
    "_onWotPlusChanged", 
    "_update", 
    "_wotPlus", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
  ]
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._ReserveStockFeature__isTankPremiumActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/reserve_stock_feature.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._ReserveStockFeature__isWotPlusActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/reserve_stock_feature.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._ReserveStockFeature__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/reserve_stock_feature.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/reserve_stock_feature.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gpKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/reserve_stock_feature.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._onPiggyBankChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/reserve_stock_feature.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._onPremiumNotify

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/reserve_stock_feature.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._onVehiclesInventoryUpdate

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/reserve_stock_feature.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._onWotPlusChanged

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/reserve_stock_feature.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/reserve_stock_feature.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/reserve_stock_feature.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_SubscriptionsFeature__lobbyContext", 
    "_SubscriptionsFeature__onClick", 
    "_SubscriptionsFeature__onServerSettingsChanged", 
    "_SubscriptionsFeature__update", 
    "_fillModel", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
  ]
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature._SubscriptionsFeature__onClick

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/subscriptions_feature.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature._SubscriptionsFeature__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/subscriptions_feature.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature._SubscriptionsFeature__update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature._fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/subscriptions_feature.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/subscriptions_feature.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/subscriptions_feature.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewFlags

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

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewFlags", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl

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

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings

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

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings", 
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

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings"
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings"
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings"
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings"
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings"
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "overlapsUI"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "lockerID", 
      "hard"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "cls", 
      "message", 
      "isSingle", 
      "interruptCallback", 
      "overlapsUI", 
      "isAlwaysOnTop", 
      "backgroundImage", 
      "softStart", 
      "showBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "", 
      "True", 
      "False", 
      "", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "lockerID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.WotPlusAccountDashboardLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onViewFinalize"
  ], 
  "bases": [
    "uilogging.wot_plus.loggers.WotPlusViewCloseLogger", 
    "uilogging.wot_plus.loggers.SubscriptionsStateMixin"
  ]
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.WotPlusAccountDashboardLogger.onViewFinalize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.WotPlusAccountDashboardLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemState"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/uilogging/wot_plus/loggers.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.account_dashboard_view._logger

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

### gui.impl.lobby.account_dashboard.account_dashboard_view.getLobbyStateMachine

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
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 56, 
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

- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel._initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getBonusXpType (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getDogTagsType (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getExcludedMapsType (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getHeaderType (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getIsParentalControlEnabled (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getIsPlayerSubscriptionsEntrypointHidden (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getParentalControlType (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getPremiumAccountType (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getPremiumQuestsType (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getReserveStockType (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getSubscriptionsType (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.setIsParentalControlEnabled (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.setIsPlayerSubscriptionsEntrypointHidden (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.bonusXp (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.dogTags (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.excludedMaps (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.header (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.parentalControl (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.premiumAccount (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.premiumQuests (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.reserveStock (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.subscriptions (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView._AccountDashboardView__onClose (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView._finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView._initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView._onLoading (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView.viewModel (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._BonusXPFeature__onClick (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._BonusXPFeature__onUpdate (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._BonusXPFeature__startListening (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._BonusXPFeature__stopListening (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._BonusXPFeature__updateModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._onWotPlusChange (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature — INHERITS → gui.impl.lobby.account_dashboard.features.base.FeatureItem (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__onAccountSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__onAnimatedDogTagClick (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__onCountersUpdated (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__onCustomizableDogTagClick (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__onDogTagDataChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__onLuiRuleDogTagCompleted (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__updateModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__updatePrem (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature — INHERITS → gui.impl.lobby.account_dashboard.features.base.FeatureItem (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature._ExcludedMapsFeature__onClick (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature._ExcludedMapsFeature__onPreferredMapsChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature._ExcludedMapsFeature__onPremiumNotify (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature._ExcludedMapsFeature__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature._ExcludedMapsFeature__onWotPlusChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature._ExcludedMapsFeature__update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature._onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature — INHERITS → gui.impl.lobby.account_dashboard.features.base.FeatureItem (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Feature — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._HeaderFeature__askEmailStatus (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._HeaderFeature__createHangarTooltipView (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._HeaderFeature__onAccountInfoButtonClick (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._HeaderFeature__onBadgesChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._HeaderFeature__onClanInfoChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._HeaderFeature__onEmailButtonClicked (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._HeaderFeature__onShowBadges (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._HeaderFeature__setBadge (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._setEmailActionNeeded (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._setEmailConfirmed (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._updateBadges (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._updateClanInfo (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature — INHERITS → gui.impl.lobby.account_dashboard.features.base.FeatureItem (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature._ParentalControlFeature__onParentControlNotify (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature._ParentalControlFeature__update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature — INHERITS → gui.impl.lobby.account_dashboard.features.base.FeatureItem (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__getStatsRequester (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__getTimeLeft (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__onClick (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__onPremiumStatusChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__onSettingsChange (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__onStatsChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__setPremBonusValues (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__startListening (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__stopListening (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__toPercents (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__updatePremState (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature — INHERITS → gui.impl.lobby.account_dashboard.features.base.FeatureItem (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature._PremiumQuestsFeature__onPremiumChange (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature._PremiumQuestsFeature__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature._PremiumQuestsFeature__updateModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature.onClick (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature — INHERITS → gui.impl.lobby.account_dashboard.features.base.FeatureItem (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._ReserveStockFeature__isTankPremiumActive (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._ReserveStockFeature__isWotPlusActive (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._ReserveStockFeature__onClick (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._onPiggyBankChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._onPremiumNotify (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._onVehiclesInventoryUpdate (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._onWotPlusChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature — INHERITS → gui.impl.lobby.account_dashboard.features.base.FeatureItem (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature._SubscriptionsFeature__onClick (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature._SubscriptionsFeature__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature._SubscriptionsFeature__update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature — INHERITS → gui.impl.lobby.account_dashboard.features.base.FeatureItem (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.cancelCallback (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.close (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.getWaiting (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.getWaitingView (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.hide (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.isOpened (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.isResumeLocked (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.isSuspended (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.isVisible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.resume (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.rollback (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.show (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.snapshort (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.suspend (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.WotPlusAccountDashboardLogger — DECLARES_METHOD → gui.impl.lobby.account_dashboard.account_dashboard_view.WotPlusAccountDashboardLogger.onViewFinalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.WotPlusAccountDashboardLogger — INHERITS → uilogging.wot_plus.loggers.SubscriptionsStateMixin (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.WotPlusAccountDashboardLogger — INHERITS → uilogging.wot_plus.loggers.WotPlusViewCloseLogger (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.account_dashboard.account_dashboard_view — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.account_dashboard.account_dashboard_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.account_dashboard_view — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:18:08Z | runtime_introspection | Read-only REPL inventory: 225 symbols and 228 relationships.
