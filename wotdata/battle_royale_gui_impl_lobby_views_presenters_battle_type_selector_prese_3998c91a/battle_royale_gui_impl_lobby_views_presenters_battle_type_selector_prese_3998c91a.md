# battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter runtime API

- Module: battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:49:51Z
- Symbols: 86
- Resources: 0

## Runtime symbols

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BattleRoyaleSubMode", 
    "BattleType", 
    "BattleTypeSelectorPresenter", 
    "BattleTypeSelectorViewModel", 
    "BattleTypeToSubMode", 
    "IBattleRoyaleController", 
    "IGlobalListener", 
    "SubModeIdToBattleType", 
    "ViewComponent", 
    "absolute_import", 
    "args2params", 
    "dependency"
  ]
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleRoyaleSubMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL_RANGE", 
    "SOLO_DYNAMIC_MODE_ID", 
    "SOLO_MODE_ID", 
    "SQUAD_MODE_ID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "PLATOON", 
    "SOLO", 
    "TEAM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_BattleTypeSelectorPresenter__addListeners", 
    "_BattleTypeSelectorPresenter__battleRoyaleController", 
    "_BattleTypeSelectorPresenter__onSelectTab", 
    "_BattleTypeSelectorPresenter__onSubModeUpdated", 
    "_BattleTypeSelectorPresenter__removeListeners", 
    "_BattleTypeSelectorPresenter__update", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/battle_type_selector_presenter.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__onSelectTab

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__onSubModeUpdated

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/battle_type_selector_presenter.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/battle_type_selector_presenter.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/battle_type_selector_presenter.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/battle_type_selector_presenter.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/battle_type_selector_presenter.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/battle_type_selector_presenter.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter"
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getAnimationState", 
    "getIsHintShown", 
    "getSelectedTab", 
    "onSelectTab", 
    "setAnimationState", 
    "setIsHintShown", 
    "setSelectedTab"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_type_selector_view_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel.getAnimationState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_type_selector_view_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel.getIsHintShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_type_selector_view_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel.getSelectedTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_type_selector_view_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel.setAnimationState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_type_selector_view_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel.setIsHintShown

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_type_selector_view_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel.setSelectedTab

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_type_selector_view_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2089, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2095, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "place"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2098, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isModeSelector"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selectedSubModeID"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "subModeID", 
      "updateNeeded"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ctx", 
      "parent", 
      "guiLoader"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent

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

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.args2params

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleRoyaleSubMode — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__addListeners (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__onSelectTab (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__onSubModeUpdated (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__removeListeners (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter.onPrbEntitySwitched (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel.getAnimationState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel.getIsHintShown (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel.getSelectedTab (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel.setAnimationState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel.setIsHintShown (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel.setSelectedTab (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleType — INHERITS → enum.Enum (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener.startGlobalListening (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._constructChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._getChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._getRoot (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._initChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._registerChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._setChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent.prepare (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent.dependencies (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent.dependents (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:49:51Z | runtime_introspection | Read-only REPL inventory: 86 symbols and 91 relationships.
