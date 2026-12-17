# gui.Scaleform.daapi.view.battle_results_window runtime API

- Module: gui.Scaleform.daapi.view.battle_results_window
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:34Z
- Symbols: 191
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle_results_window

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BattleResultsEnv", 
    "BattleResultsMeta", 
    "BattleResultsWindow", 
    "BigWorld", 
    "EMBLEM_TYPE", 
    "EVENT_BUS_SCOPE", 
    "IAppLoader", 
    "IBattleResultsComponent", 
    "IBattleResultsService", 
    "IGameSessionController", 
    "IGlobalListener", 
    "IItemsCache", 
    "ILobbyContext", 
    "PROGRESS_ACTION", 
    "PremiumConfigs", 
    "RequestEmblemContext", 
    "SOUNDS", 
    "SoftException", 
    "SystemMessages", 
    "VIEW_ALIAS", 
    "ViewKey", 
    "_logger", 
    "_wrapEmblemUrl", 
    "absolute_import", 
    "adisp_process", 
    "constants", 
    "dependency", 
    "event_dispatcher", 
    "events", 
    "g_clientUpdateManager", 
    "g_eventBus", 
    "g_prbLoader", 
    "getBuyPremiumUrl", 
    "getWotPlusShopUrl", 
    "isC11nQuest", 
    "logging", 
    "makeHtmlString", 
    "parseEventID", 
    "partial", 
    "quests_events", 
    "showDailyExpPageView", 
    "showPrestigeVehicleStats", 
    "showProgressiveRewardWindow", 
    "showShop"
  ]
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_clearMusicEvent", 
    "_getLastWinStatus", 
    "_onMusicFinished", 
    "_sounds", 
    "sessionProvider", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsEnv._clearMusicEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsEnv._getLastWinStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsEnv._onMusicFinished

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsEnv", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCompleted"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsEnv.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsEnv.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "as_setClanEmblemS", 
    "as_setDataS", 
    "as_setIsInBattleQueueS", 
    "as_setTeamInfoS", 
    "getClanEmblem", 
    "onAppliedPremiumBonus", 
    "onResultsSharingBtnPress", 
    "onShowDetailsPremium", 
    "onShowDetailsWotPlus", 
    "onShowManageableXPScreen", 
    "saveSorting", 
    "showDogTagWindow", 
    "showEventsWindow", 
    "showProgressiveRewardView", 
    "showUnlockWindow", 
    "showVehicleStats"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta.as_setClanEmblemS

- Kind: method
- Signature: (self, uid, iconTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "iconTag"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta.as_setDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta.as_setIsInBattleQueueS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta.as_setTeamInfoS

- Kind: method
- Signature: (self, uid, iconTag, teamName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "uid", 
      "iconTag", 
      "teamName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta.getClanEmblem

- Kind: method
- Signature: (self, uid, clanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "clanID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta.onAppliedPremiumBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta.onResultsSharingBtnPress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta.onShowDetailsPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta.onShowDetailsWotPlus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta.onShowManageableXPScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta.saveSorting

- Kind: method
- Signature: (self, iconType, sortDirection, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "iconType", 
      "sortDirection", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta.showDogTagWindow

- Kind: method
- Signature: (self, componentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta.showEventsWindow

- Kind: method
- Signature: (self, questID, eventType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "questID", 
      "eventType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta.showProgressiveRewardView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta.showUnlockWindow

- Kind: method
- Signature: (self, itemId, unlockType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemId", 
      "unlockType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta.showVehicleStats

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_BattleResultsWindow__appLoader", 
    "_BattleResultsWindow__battleResults", 
    "_BattleResultsWindow__canNavigate", 
    "_BattleResultsWindow__gameSession", 
    "_BattleResultsWindow__handleBattleResultsClose", 
    "_BattleResultsWindow__handleBattleResultsPosted", 
    "_BattleResultsWindow__itemsCache", 
    "_BattleResultsWindow__lobbyContext", 
    "_BattleResultsWindow__onBattleResultWindowShowQuest", 
    "_BattleResultsWindow__onPremiumStateChanged", 
    "_BattleResultsWindow__onPremiumXpBonusChanged", 
    "_BattleResultsWindow__onServerSettingsChange", 
    "_BattleResultsWindow__requestClanEmblem", 
    "_BattleResultsWindow__setBattleResults", 
    "_BattleResultsWindow__updateVO", 
    "_dispose", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "getClanEmblem", 
    "onAppliedPremiumBonus", 
    "onDequeued", 
    "onEnqueued", 
    "onPrbEntitySwitched", 
    "onResultsSharingBtnPress", 
    "onShowDetailsPremium", 
    "onShowDetailsWotPlus", 
    "onShowManageableXPScreen", 
    "onWindowClose", 
    "saveSorting", 
    "showDogTagWindow", 
    "showEventsWindow", 
    "showProgressiveRewardView", 
    "showUnlockWindow", 
    "showVehicleStats", 
    "startCSAnimationSound"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow._BattleResultsWindow__canNavigate

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle_results_window.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow._BattleResultsWindow__handleBattleResultsClose

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle_results_window.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow._BattleResultsWindow__handleBattleResultsPosted

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle_results_window.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow._BattleResultsWindow__onBattleResultWindowShowQuest

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle_results_window.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow._BattleResultsWindow__onPremiumStateChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle_results_window.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow._BattleResultsWindow__onPremiumXpBonusChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle_results_window.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow._BattleResultsWindow__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle_results_window.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow._BattleResultsWindow__requestClanEmblem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow._BattleResultsWindow__setBattleResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle_results_window.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow._BattleResultsWindow__updateVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow", 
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
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle_results_window.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle_results_window.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle_results_window.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle_results_window.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.getClanEmblem

- Kind: method
- Signature: (self, textureID, clanDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "textureID", 
      "clanDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle_results_window.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.onAppliedPremiumBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle_results_window.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.onDequeued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle_results_window.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.onEnqueued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle_results_window.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle_results_window.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.onResultsSharingBtnPress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle_results_window.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.onShowDetailsPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle_results_window.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.onShowDetailsWotPlus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle_results_window.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.onShowManageableXPScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle_results_window.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle_results_window.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.saveSorting

- Kind: method
- Signature: (self, iconType, sortDirection, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "iconType", 
      "sortDirection", 
      "bonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle_results_window.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.showDogTagWindow

- Kind: method
- Signature: (self, componentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle_results_window.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.showEventsWindow

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.showProgressiveRewardView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle_results_window.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.showUnlockWindow

- Kind: method
- Signature: (self, itemId, unlockType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemId", 
      "unlockType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle_results_window.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.showVehicleStats

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle_results_window.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.startCSAnimationSound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundEffectID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "cs_animation_league_up"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle_results_window.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.EMBLEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "CLAN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle_results_window.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.battle_results_window.IAppLoader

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

### gui.Scaleform.daapi.view.battle_results_window.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IAppLoader", 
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

### gui.Scaleform.daapi.view.battle_results_window.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IAppLoader", 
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

### gui.Scaleform.daapi.view.battle_results_window.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IAppLoader", 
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

### gui.Scaleform.daapi.view.battle_results_window.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IAppLoader", 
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

### gui.Scaleform.daapi.view.battle_results_window.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IAppLoader", 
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

### gui.Scaleform.daapi.view.battle_results_window.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IAppLoader", 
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

### gui.Scaleform.daapi.view.battle_results_window.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IAppLoader", 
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

### gui.Scaleform.daapi.view.battle_results_window.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IAppLoader", 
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

### gui.Scaleform.daapi.view.battle_results_window.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IAppLoader", 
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

### gui.Scaleform.daapi.view.battle_results_window.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IAppLoader", 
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

### gui.Scaleform.daapi.view.battle_results_window.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IAppLoader", 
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

### gui.Scaleform.daapi.view.battle_results_window.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IAppLoader", 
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

### gui.Scaleform.daapi.view.battle_results_window.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IAppLoader", 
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

### gui.Scaleform.daapi.view.battle_results_window.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IAppLoader", 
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

### gui.Scaleform.daapi.view.battle_results_window.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IAppLoader", 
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

### gui.Scaleform.daapi.view.battle_results_window.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IAppLoader", 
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

### gui.Scaleform.daapi.view.battle_results_window.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IAppLoader", 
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

### gui.Scaleform.daapi.view.battle_results_window.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IAppLoader", 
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

### gui.Scaleform.daapi.view.battle_results_window.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IAppLoader", 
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

### gui.Scaleform.daapi.view.battle_results_window.IBattleResultsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setArenaUniqueID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle_results_window.IBattleResultsComponent.setArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IBattleResultsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle_results_window.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.applyAdditionalBonus

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.areResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.getAdditionalXPValue

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.getPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.getResultsVO

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.getStatsCtrl

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.getVehicleForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.isAddXPBonusApplied

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.isAddXPBonusEnabled

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.isCrewSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.isXPToTManSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.notifyBattleResultsPosted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaUniqueID", 
      "needToShowUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.postResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "needToShowUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.requestEmblem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.requestResults

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.saveStatsSorting

- Kind: method
- Signature: (self, bonusType, iconType, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "bonusType", 
      "iconType", 
      "sortDirection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.submitPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID, rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaUniqueID", 
      "rating"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.IGameSessionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.battlesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IGameSessionController"
}

### gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.getCurfewBlockTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.getDailyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.getKickAtTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.getParentControlNotificationMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.getWeeklyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.incBattlesCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.isAdult

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IGameSessionController"
}

### gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IGameSessionController"
}

### gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.isParentControlActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IGameSessionController"
}

### gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.isParentControlEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IGameSessionController"
}

### gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.isPlayTimeBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IGameSessionController"
}

### gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.isPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IGameSessionController"
}

### gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.isSessionStartedThisDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.lastBanMsg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IGameSessionController"
}

### gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.privateMessagesRestrictionReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IGameSessionController"
}

### gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.sessionDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IGameSessionController"
}

### gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.sessionStartedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IGameSessionController"
}

### gui.Scaleform.daapi.view.battle_results_window.IGlobalListener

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

### gui.Scaleform.daapi.view.battle_results_window.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IGlobalListener", 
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

### gui.Scaleform.daapi.view.battle_results_window.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IGlobalListener", 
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

### gui.Scaleform.daapi.view.battle_results_window.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IGlobalListener", 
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

### gui.Scaleform.daapi.view.battle_results_window.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IGlobalListener", 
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

### gui.Scaleform.daapi.view.battle_results_window.IItemsCache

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

### gui.Scaleform.daapi.view.battle_results_window.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IItemsCache"
}

### gui.Scaleform.daapi.view.battle_results_window.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IItemsCache", 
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

### gui.Scaleform.daapi.view.battle_results_window.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IItemsCache", 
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

### gui.Scaleform.daapi.view.battle_results_window.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IItemsCache"
}

### gui.Scaleform.daapi.view.battle_results_window.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IItemsCache", 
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

### gui.Scaleform.daapi.view.battle_results_window.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IItemsCache", 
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

### gui.Scaleform.daapi.view.battle_results_window.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.IItemsCache"
}

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext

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

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.ILobbyContext", 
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

### gui.Scaleform.daapi.view.battle_results_window.PROGRESS_ACTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "NEW_FREE_SKILL_UNLOCK_TYPE", 
    "NEW_SKILL_UNLOCK_TYPE", 
    "PURCHASE_UNLOCK_TYPE", 
    "RESEARCH_UNLOCK_TYPE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle_results_window.PremiumConfigs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DAILY_BONUS", 
    "IS_PREFERRED_MAPS_ENABLED", 
    "PIGGY_BANK", 
    "PREFERRED_MAPS", 
    "PREM_QUESTS", 
    "PREM_SQUAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle_results_window.RequestEmblemContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_RequestEmblemContext__emblemType", 
    "_RequestEmblemContext__formationDBID", 
    "_RequestEmblemContext__textureID", 
    "getEmblemType", 
    "getFormationDBID", 
    "getTextureID", 
    "getUniqueID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle_results_window.RequestEmblemContext.getEmblemType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.RequestEmblemContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/context.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.RequestEmblemContext.getFormationDBID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.RequestEmblemContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/context.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.RequestEmblemContext.getTextureID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.RequestEmblemContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/context.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.RequestEmblemContext.getUniqueID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle_results_window.RequestEmblemContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/context.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.SOUNDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "APPLY", 
    "APPLY_ATTACHMENT", 
    "CHOOSE", 
    "COMMON_SOUND_SPACE", 
    "CUST_CHOICE_BACKSPACE", 
    "CUST_CHOICE_DELETE", 
    "CUST_CHOICE_ENTER", 
    "CUST_CHOICE_ESC", 
    "CUST_CHOICE_NUMBER", 
    "CUST_CHOICE_NUMBER_DENIED", 
    "CUST_CHOICE_NUMBER_OVER", 
    "CUST_TICK_OFF", 
    "CUST_TICK_ON", 
    "CUST_TICK_ON_ALL", 
    "EDIT_MODE_SWITCH_OFF", 
    "EDIT_MODE_SWITCH_ON", 
    "ENTER", 
    "EXIT", 
    "HOVER", 
    "NEW_PROGRESSIVE_DECAL", 
    "PICK", 
    "PROGRESSIVE_DECAL_COULD_BE_INSTALLED", 
    "PROGRESSIVE_DECAL_UPGRADE", 
    "PURCHASE", 
    "RELEASE", 
    "REMOVE", 
    "RTPC_STYLEINFO", 
    "SEASON_SELECT", 
    "SEASON_SELECT_DESERT", 
    "SEASON_SELECT_SUMMER", 
    "SEASON_SELECT_WINTER", 
    "SELECT", 
    "SELL", 
    "STATE_PLACE", 
    "STATE_PLACE_C11N", 
    "STATE_STYLEINFO", 
    "STATE_STYLEINFO_HIDE", 
    "STATE_STYLEINFO_SHOW", 
    "TAB_SWITCH"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle_results_window.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.Scaleform.daapi.view.battle_results_window.VIEW_ALIAS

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

### gui.Scaleform.daapi.view.battle_results_window.ViewKey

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

### gui.Scaleform.daapi.view.battle_results_window._logger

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

### gui.Scaleform.daapi.view.battle_results_window._wrapEmblemUrl

- Kind: function
- Signature: (emblemUrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "emblemUrl"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle_results_window.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.g_clientUpdateManager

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

### gui.Scaleform.daapi.view.battle_results_window.getBuyPremiumUrl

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/browser/shop_helpers.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.getWotPlusShopUrl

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/browser/shop_helpers.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.isC11nQuest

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

### gui.Scaleform.daapi.view.battle_results_window.makeHtmlString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "path", 
      "key", 
      "ctx"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/__init__.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle_results_window.parseEventID

- Kind: function
- Signature: (eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/progression_helpers.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle_results_window.showDailyExpPageView

- Kind: function
- Signature: (exitEvent=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "exitEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.showPrestigeVehicleStats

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

### gui.Scaleform.daapi.view.battle_results_window.showProgressiveRewardWindow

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
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 1389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle_results_window.showShop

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
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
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

- gui.Scaleform.daapi.view.battle_results_window.BattleResultsEnv — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsEnv._clearMusicEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsEnv — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsEnv._getLastWinStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsEnv — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsEnv._onMusicFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsEnv — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsEnv.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsEnv — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsEnv.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta.as_setClanEmblemS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta.as_setIsInBattleQueueS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta.as_setTeamInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta.getClanEmblem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta.onAppliedPremiumBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta.onResultsSharingBtnPress (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta.onShowDetailsPremium (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta.onShowDetailsWotPlus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta.onShowManageableXPScreen (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta.saveSorting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta.showDogTagWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta.showEventsWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta.showProgressiveRewardView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta.showUnlockWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta.showVehicleStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow._BattleResultsWindow__canNavigate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow._BattleResultsWindow__handleBattleResultsClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow._BattleResultsWindow__handleBattleResultsPosted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow._BattleResultsWindow__onBattleResultWindowShowQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow._BattleResultsWindow__onPremiumStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow._BattleResultsWindow__onPremiumXpBonusChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow._BattleResultsWindow__onServerSettingsChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow._BattleResultsWindow__requestClanEmblem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow._BattleResultsWindow__setBattleResults (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow._BattleResultsWindow__updateVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.getClanEmblem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.onAppliedPremiumBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.onDequeued (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.onEnqueued (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.onResultsSharingBtnPress (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.onShowDetailsPremium (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.onShowDetailsWotPlus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.onShowManageableXPScreen (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.saveSorting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.showDogTagWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.showEventsWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.showProgressiveRewardView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.showUnlockWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.showVehicleStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow.startCSAnimationSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow — INHERITS → gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle_results_window.BattleResultsWindow — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle_results_window.EMBLEM_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle_results_window.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle_results_window.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IAppLoader.attachCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IAppLoader.changeSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IAppLoader.createBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IAppLoader.createLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IAppLoader.detachCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IAppLoader.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IAppLoader.getApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IAppLoader.handleKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IAppLoader.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IAppLoader.showLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IAppLoader.syncCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle_results_window.IBattleResultsComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IBattleResultsComponent.setArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IBattleResultsComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.getResultsVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.postResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.requestEmblem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.requestResults (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IBattleResultsService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle_results_window.IGameSessionController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IGameSessionController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IGameSessionController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IGameSessionController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IGameSessionController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IGameSessionController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IGameSessionController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle_results_window.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.isAdult (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle_results_window.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle_results_window.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle_results_window.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle_results_window.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle_results_window.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle_results_window.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle_results_window.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle_results_window.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle_results_window.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle_results_window.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle_results_window.IGameSessionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle_results_window.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle_results_window.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle_results_window.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle_results_window.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle_results_window.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle_results_window.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle_results_window.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle_results_window.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle_results_window.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle_results_window.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle_results_window.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle_results_window.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle_results_window.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle_results_window.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle_results_window.PROGRESS_ACTION — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle_results_window.PremiumConfigs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle_results_window.RequestEmblemContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.RequestEmblemContext.getEmblemType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.RequestEmblemContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.RequestEmblemContext.getFormationDBID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.RequestEmblemContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.RequestEmblemContext.getTextureID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.RequestEmblemContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle_results_window.RequestEmblemContext.getUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle_results_window.RequestEmblemContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle_results_window.SOUNDS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle_results_window.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle_results_window.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle_results_window.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle_results_window.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle_results_window — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle_results_window — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle_results_window — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle_results_window — IMPORTS → constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle_results_window — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle_results_window — IMPORTS → gui.server_events.events_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle_results_window — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle_results_window — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle_results_window — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle_results_window — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:34Z | runtime_introspection | Read-only REPL inventory: 191 symbols and 192 relationships.
