# battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter runtime API

- Module: battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:49:50Z
- Symbols: 118
- Resources: 0

## Runtime symbols

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AlertMessageModel", 
    "AlertMessagePresenter", 
    "AlertType", 
    "BattleRoyaleModeState", 
    "IBattleRoyaleController", 
    "IGlobalListener", 
    "ILobbyContext", 
    "ViewComponent", 
    "_BATTLE_ROYALE_MODE_STATE_TO_ALERT_TYPE", 
    "absolute_import", 
    "dependency", 
    "json", 
    "showBattleRoyalePrimeTime", 
    "time_utils"
  ]
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getAlertType", 
    "getBattleSchedule", 
    "getBattleScheduleType", 
    "onChangeServer", 
    "setAlertType", 
    "setBattleSchedule"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/alert_message_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel.getAlertType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/alert_message_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel.getBattleSchedule

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/alert_message_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel.getBattleScheduleType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/alert_message_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel.setAlertType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/alert_message_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel.setBattleSchedule

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/alert_message_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_AlertMessagePresenter__battleRoyaleController", 
    "_AlertMessagePresenter__lobbyContext", 
    "_AlertMessagePresenter__onChangeServer", 
    "_AlertMessagePresenter__update", 
    "_AlertMessagePresenter__updateBattleSchedule", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter._AlertMessagePresenter__onChangeServer

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/alert_message_presenter.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter._AlertMessagePresenter__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/alert_message_presenter.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter._AlertMessagePresenter__updateBattleSchedule

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/alert_message_presenter.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/alert_message_presenter.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/alert_message_presenter.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/alert_message_presenter.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/alert_message_presenter.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter"
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CEASEFIREALLSERVERS", 
    "CEASEFIRECURRENTSERVER", 
    "MODEISFINISHED", 
    "MODEISUNAVAILABLE", 
    "NONE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.BattleRoyaleModeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CeasefireAllServers", 
    "CeasefireCurrentServer", 
    "Finished", 
    "Regular", 
    "Unavailable", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController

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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener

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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext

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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent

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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.showBattleRoyalePrimeTime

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
    "filename": "battle_royale/scripts/client/battle_royale/gui/shared/event_dispatcher.py", 
    "first_line": 28, 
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

- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel.getAlertType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel.getBattleSchedule (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel.getBattleScheduleType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel.setAlertType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel.setBattleSchedule (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter._AlertMessagePresenter__onChangeServer (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter._AlertMessagePresenter__update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter._AlertMessagePresenter__updateBattleSchedule (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter.onPrbEntitySwitched (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertType — INHERITS → enum.Enum (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.BattleRoyaleModeState — INHERITS → enum.Enum (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener.startGlobalListening (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getBattlesCount (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getCredentials (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getGuiCtx (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getPeripheryName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getRegionCode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getServerSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.isAccountComplete (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.setAccountComplete (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.setCredentials (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.setServerSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.collectUiStats (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._constructChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._getChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._getRoot (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._initChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._registerChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._setChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent.prepare (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent.dependencies (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent.dependents (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter — IMPORTS → json (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:49:50Z | runtime_introspection | Read-only REPL inventory: 118 symbols and 125 relationships.
