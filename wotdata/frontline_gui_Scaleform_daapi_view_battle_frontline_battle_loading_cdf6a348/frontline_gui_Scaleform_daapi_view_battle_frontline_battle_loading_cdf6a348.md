# frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading runtime API

- Module: frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:43Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BattleLoading", 
    "FrontlineEpicBattleLoading", 
    "ILobbyContext", 
    "absolute_import", 
    "dependency"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_addArenaTypeData", 
    "_dispose", 
    "_formatTipBody", 
    "_formatTipTitle", 
    "_getBattlesCount", 
    "_getSettingsID", 
    "_getViewSettingByID", 
    "_makeVisualTipVO", 
    "_populate", 
    "_setTipsInfo", 
    "gui", 
    "invalidateArenaInfo", 
    "lobbyContext", 
    "sessionProvider", 
    "settingsCore", 
    "startControl", 
    "stopControl", 
    "updateSpaceLoadProgress"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BaseBattleLoadingMeta.BaseBattleLoadingMeta", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading._addArenaTypeData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_loading.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_loading.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading._formatTipBody

- Kind: method
- Signature: (self, tipBody)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tipBody"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_loading.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading._formatTipTitle

- Kind: method
- Signature: (self, tipTitleText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tipTitleText"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_loading.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading._getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_loading.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading._getSettingsID

- Kind: method
- Signature: (self, loadingInfo, tip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "loadingInfo", 
      "tip"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_loading.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading._getViewSettingByID

- Kind: method
- Signature: (self, settingID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settingID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_loading.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading._makeVisualTipVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaDP", 
      "tip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_loading.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_loading.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading._setTipsInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_loading.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_loading.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleCtx", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_loading.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_loading.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading.updateSpaceLoadProgress

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_loading.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.FrontlineEpicBattleLoading

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getBattlesCount", 
    "lobbyContext"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.FrontlineEpicBattleLoading._getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.FrontlineEpicBattleLoading", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_loading.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading._addArenaTypeData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading._formatTipBody (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading._formatTipTitle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading._getBattlesCount (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading._getSettingsID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading._getViewSettingByID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading._makeVisualTipVO (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading._setTipsInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading.invalidateArenaInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading.startControl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading.stopControl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading.updateSpaceLoadProgress (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading — INHERITS → gui.Scaleform.daapi.view.meta.BaseBattleLoadingMeta.BaseBattleLoadingMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.BattleLoading — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.FrontlineEpicBattleLoading — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.FrontlineEpicBattleLoading._getBattlesCount (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.FrontlineEpicBattleLoading — INHERITS → gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.clear (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.getBattlesCount (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.getCredentials (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.getGuiCtx (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.getPeripheryName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.getRegionCode (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.getServerSettings (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.isAccountComplete (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.setAccountComplete (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.setCredentials (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.setServerSettings (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.update (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.collectUiStats (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_loading — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:43Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 53 relationships.
