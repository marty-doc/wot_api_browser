# gui.impl.lobby.battle_pass.battle_pass_buy_levels_view runtime API

- Module: gui.impl.lobby.battle_pass.battle_pass_buy_levels_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:18:29Z
- Symbols: 209
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "BattlePassBuyLevelViewModel", 
    "BattlePassBuyer", 
    "BattlePassSounds", 
    "BuyLevelsPresenter", 
    "ChapterState", 
    "EVENT_BUS_SCOPE", 
    "IBattlePassController", 
    "IItemsCache", 
    "IWalletController", 
    "PackageAnyLevels", 
    "R", 
    "SoundGroups", 
    "ViewComponent", 
    "ViewStatus", 
    "WindowLayer", 
    "_logger", 
    "absolute_import", 
    "args2params", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "logging", 
    "packBonusModelAndTooltipData", 
    "replaceNoneKwargsModel", 
    "showBattlePass", 
    "switchHangarOverlaySoundFilter"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getChapterID", 
    "getIsWalletAvailable", 
    "getLevelPrice", 
    "getLevelsPassed", 
    "getLevelsTotal", 
    "getPurchaseAbortedCount", 
    "getRewardsType", 
    "onChangeSelectedLevels", 
    "onPurchase", 
    "rewards", 
    "setChapterID", 
    "setIsWalletAvailable", 
    "setLevelPrice", 
    "setLevelsPassed", 
    "setLevelsTotal", 
    "setPurchaseAbortedCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_buy_level_view_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel.getChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_buy_level_view_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel.getIsWalletAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_buy_level_view_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel.getLevelPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_buy_level_view_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel.getLevelsPassed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_buy_level_view_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel.getLevelsTotal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_buy_level_view_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel.getPurchaseAbortedCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_buy_level_view_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_buy_level_view_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel.rewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel.setChapterID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_buy_level_view_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel.setIsWalletAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_buy_level_view_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel.setLevelPrice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_buy_level_view_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel.setLevelsPassed

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_buy_level_view_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel.setLevelsTotal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_buy_level_view_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel.setPurchaseAbortedCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_buy_level_view_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BattlePassBuyer__battlePass", 
    "_BattlePassBuyer__buyBattlePass", 
    "_BattlePassBuyer__buyBattlePassLevels", 
    "_BattlePassBuyer__buyBattlePassWithLevels", 
    "_BattlePassBuyer__itemsCache", 
    "_BattlePassBuyer__soundEventChecker", 
    "buyBP", 
    "buyBPWithLevels", 
    "buyLevels"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyer._BattlePassBuyer__buyBattlePass

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyer", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyer._BattlePassBuyer__buyBattlePassLevels

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyer", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyer._BattlePassBuyer__buyBattlePassWithLevels

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyer", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyer.buyBP

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyer", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyer.buyBPWithLevels

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyer", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyer.buyLevels

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyer", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CONFIRM_BUY", 
    "HOLIDAY_REWARD_SCREEN", 
    "HOLIDAY_TASKS_ENTER", 
    "HOLIDAY_TASKS_EXIT", 
    "HOLIDAY_VOICEOVER_STOP", 
    "REGULAR_VOICEOVER_STOP", 
    "REWARD_SCREEN", 
    "SPECIAL_TASKS_ENTER", 
    "SPECIAL_TASKS_EXIT", 
    "TANK_POINTS_CAP", 
    "TASKS_ENTER", 
    "TASKS_EXIT", 
    "VIDEO_PAUSE", 
    "VIDEO_RESUME", 
    "VIDEO_STOP", 
    "VOICEOVER_STOP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_BuyLevelsPresenter__battlePass", 
    "_BuyLevelsPresenter__clearTooltips", 
    "_BuyLevelsPresenter__fillModel", 
    "_BuyLevelsPresenter__itemsCache", 
    "_BuyLevelsPresenter__notifyPurchaseAborted", 
    "_BuyLevelsPresenter__onAwardViewClose", 
    "_BuyLevelsPresenter__onBuyLevelsCallback", 
    "_BuyLevelsPresenter__onBuying", 
    "_BuyLevelsPresenter__onChangeSelectedLevels", 
    "_BuyLevelsPresenter__onLevelUp", 
    "_BuyLevelsPresenter__onPurchase", 
    "_BuyLevelsPresenter__onSettingsChanged", 
    "_BuyLevelsPresenter__onWalletChanged", 
    "_BuyLevelsPresenter__updateState", 
    "_BuyLevelsPresenter__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "activate", 
    "deactivate", 
    "getTooltipData", 
    "onExtraChapterExpired", 
    "updateInitialData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter._BuyLevelsPresenter__clearTooltips

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_buy_levels_view.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter._BuyLevelsPresenter__fillModel

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter", 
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

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter._BuyLevelsPresenter__notifyPurchaseAborted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_buy_levels_view.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter._BuyLevelsPresenter__onAwardViewClose

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_buy_levels_view.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter._BuyLevelsPresenter__onBuyLevelsCallback

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_buy_levels_view.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter._BuyLevelsPresenter__onBuying

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_buy_levels_view.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter._BuyLevelsPresenter__onChangeSelectedLevels

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter._BuyLevelsPresenter__onLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_buy_levels_view.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter._BuyLevelsPresenter__onPurchase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_buy_levels_view.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter._BuyLevelsPresenter__onSettingsChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_buy_levels_view.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter._BuyLevelsPresenter__onWalletChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_buy_levels_view.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter._BuyLevelsPresenter__updateState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_buy_levels_view.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_buy_levels_view.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_buy_levels_view.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_buy_levels_view.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_buy_levels_view.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_buy_levels_view.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_buy_levels_view.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_buy_levels_view.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter.onExtraChapterExpired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_buy_levels_view.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter.updateInitialData

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_buy_levels_view.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ChapterState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVE", 
    "COMPLETED", 
    "NOT_STARTED", 
    "PAUSED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 112, 
  "attribute_names": [
    "activateChapter", 
    "canChooseAnyReward", 
    "getAwardsInterval", 
    "getBattlePassCost", 
    "getChapterConfig", 
    "getChapterExpiration", 
    "getChapterIDs", 
    "getChapterIndex", 
    "getChapterLevelInterval", 
    "getChapterRemainingTime", 
    "getChapterStarterPack", 
    "getChapterState", 
    "getChapterStyleProgress", 
    "getChapterToTankmenScreen", 
    "getCompletedCyclesCount", 
    "getCurrentChapterID", 
    "getCurrentCollectionId", 
    "getCurrentLevel", 
    "getCurrentLevelWithPostProgress", 
    "getExtraChapterIDs", 
    "getFinalOfferTime", 
    "getFinalOfferTimeLeft", 
    "getFreeFinalRewardTypes", 
    "getFreePoints", 
    "getFullChapterPoints", 
    "getHolidayChapterID", 
    "getLevelByPoints", 
    "getLevelInChapter", 
    "getLevelPoints", 
    "getLevelProgression", 
    "getLevelsConfig", 
    "getMainChapterIDs", 
    "getMaxLevelInChapter", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardsIter", 
    "getPackedAwardsInterval", 
    "getPaidFinalRewardTypes", 
    "getPerBattlePoints", 
    "getPerBattleRoyalePoints", 
    "getPointsDiffForVehicle", 
    "getPointsInChapter", 
    "getPostProgressionChapterID", 
    "getProgressionByPoints", 
    "getRegularChapterIDs", 
    "getRewardLogic", 
    "getRewardTypes", 
    "getSeasonFinishTime", 
    "getSeasonID", 
    "getSeasonNum", 
    "getSeasonStartTime", 
    "getSeasonTimeLeft", 
    "getSingleAward", 
    "getSpecialTankmen", 
    "getSpecialVehicleCapBonus", 
    "getSpecialVehicles", 
    "getState", 
    "getStylesConfig", 
    "getSupportedArenaBonusTypes", 
    "getTankmenEntitlements", 
    "getTankmenScreenID", 
    "getTankmenScreens", 
    "getVehicleCapBonus", 
    "getVehicleProgression", 
    "getVisibleGameModes", 
    "hasActiveChapter", 
    "hasAnyOfferGiftToken", 
    "hasExtra", 
    "hasMaxPointsOnVehicle", 
    "isActive", 
    "isAllMainChaptersBought", 
    "isBought", 
    "isChapterActive", 
    "isChapterCompleted", 
    "isChapterExists", 
    "isChooseRewardEnabled", 
    "isCompleted", 
    "isDisabled", 
    "isEnabled", 
    "isExtraChapter", 
    "isFinalLevel", 
    "isGameModeEnabled", 
    "isHoliday", 
    "isNeedToTakeReward", 
    "isOfferEnabled", 
    "isPaused", 
    "isPostProgressionActive", 
    "isProgressionOnVehiclePossible", 
    "isRareLevel", 
    "isRegularProgressionCompleted", 
    "isSeasonFinished", 
    "isSeasonStarted", 
    "isSpecialVehicle", 
    "isValidBattleType", 
    "isVisible", 
    "isVoicedTankman", 
    "onBattlePassIsBought", 
    "onBattlePassSettingsChange", 
    "onChapterChanged", 
    "onEntitlementCacheUpdated", 
    "onExtraChapterExpired", 
    "onFinalRewardStateChange", 
    "onLevelUp", 
    "onOffersUpdated", 
    "onPointsUpdated", 
    "onRewardSelectChange", 
    "onSeasonStateChanged", 
    "onSelectTokenUpdated", 
    "onVehiclesPointsUpdated", 
    "replaceOfferByReward", 
    "takeAllRewards", 
    "takeRewardForLevel", 
    "tankmenCacheUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "fromLevel", 
      "toLevel", 
      "awardType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2680, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2761, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2771, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "fromLevel", 
      "toLevel", 
      "awardType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameMode", 
      "vehCompDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gameMode", 
      "vehCompDesc", 
      "needPlacesWithoutPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "29", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "gameMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterID", 
      "points", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "level", 
      "awardType", 
      "needSort"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "awardType", 
      "chapterId", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2612, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterId", 
      "awardType", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbEntity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanGroupName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2790, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isWaiting"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IItemsCache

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

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IItemsCache", 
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

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IItemsCache", 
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

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IItemsCache", 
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

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IItemsCache", 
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

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IWalletController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "componentsStatuses", 
    "isAvailable", 
    "isNotAvailable", 
    "isSyncing", 
    "onWalletStatusChanged", 
    "status"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IWalletController.componentsStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IWalletController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IWalletController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IWalletController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IWalletController.isNotAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IWalletController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IWalletController.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IWalletController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IWalletController.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IWalletController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_PackageAnyLevels__battlePass", 
    "_PackageAnyLevels__dynamicLevelsCount", 
    "_PackageAnyLevels__itemsCache", 
    "changeWithLevels", 
    "getDynamicLevelsCount", 
    "getFutureAwards", 
    "getLevelsCount", 
    "getLevelsRange", 
    "getNowAwards", 
    "getPrice", 
    "hasBattlePass", 
    "isBought", 
    "isLocked", 
    "isVisible", 
    "isWithLevels", 
    "resetWithLevels", 
    "setLevels"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_package.BattlePassPackage"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels.changeWithLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_package.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels.getDynamicLevelsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_package.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels.getFutureAwards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_package.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels.getLevelsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_package.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels.getLevelsRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_package.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels.getNowAwards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_package.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels.getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_package.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels.hasBattlePass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_package.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels.isBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_package.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels.isLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_package.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_package.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels.isWithLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_package.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels.resetWithLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_package.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels.setLevels

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_package.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.WindowLayer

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

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view._logger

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

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.packBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "bonuses", 
      "bonusModelsList", 
      "tooltipData", 
      "packer", 
      "showAttachmentsSets"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_packers.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.replaceNoneKwargsModel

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

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.showBattlePass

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

### gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.switchHangarOverlaySoundFilter

- Kind: function
- Signature: (on=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "on"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/sounds/filters.py", 
    "first_line": 54, 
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

- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel.getChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel.getIsWalletAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel.getLevelPrice (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel.getLevelsPassed (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel.getLevelsTotal (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel.getPurchaseAbortedCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel.setChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel.setIsWalletAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel.setLevelPrice (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel.setLevelsPassed (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel.setLevelsTotal (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel.setPurchaseAbortedCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel.rewards (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyLevelViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyer — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyer._BattlePassBuyer__buyBattlePass (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyer — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyer._BattlePassBuyer__buyBattlePassLevels (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyer — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyer._BattlePassBuyer__buyBattlePassWithLevels (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyer — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyer.buyBP (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyer — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyer.buyBPWithLevels (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyer — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyer.buyLevels (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassBuyer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BattlePassSounds — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter._BuyLevelsPresenter__clearTooltips (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter._BuyLevelsPresenter__fillModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter._BuyLevelsPresenter__notifyPurchaseAborted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter._BuyLevelsPresenter__onAwardViewClose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter._BuyLevelsPresenter__onBuyLevelsCallback (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter._BuyLevelsPresenter__onBuying (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter._BuyLevelsPresenter__onChangeSelectedLevels (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter._BuyLevelsPresenter__onLevelUp (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter._BuyLevelsPresenter__onPurchase (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter._BuyLevelsPresenter__onSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter._BuyLevelsPresenter__onWalletChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter._BuyLevelsPresenter__updateState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter.activate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter.deactivate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter.onExtraChapterExpired (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter.updateInitialData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.BuyLevelsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ChapterState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IWalletController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IWalletController.isSyncing (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IWalletController.status (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.IWalletController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels.changeWithLevels (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels.getDynamicLevelsCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels.getFutureAwards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels.getLevelsCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels.getLevelsRange (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels.getNowAwards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels.getPrice (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels.hasBattlePass (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels.isBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels.isLocked (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels.isVisible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels.isWithLevels (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels.resetWithLevels (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels.setLevels (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.PackageAnyLevels — INHERITS → gui.battle_pass.battle_pass_package.BattlePassPackage (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.ViewStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.battle_pass_buy_levels_view — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:18:29Z | runtime_introspection | Read-only REPL inventory: 209 symbols and 207 relationships.
