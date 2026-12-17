# gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview runtime API

- Module: gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:36:50Z
- Symbols: 126
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "BaseDAAPIComponent", 
    "ILobbyContext", 
    "IOffersDataProvider", 
    "ItemPackEntry", 
    "ItemPackType", 
    "ItemPackTypeGroup", 
    "OfferGiftVehiclePreview", 
    "R", 
    "RENT_VALUE_DESCR_BY_TYPE", 
    "RentType", 
    "STORAGE_CONSTANTS", 
    "VEHPREVIEW_CONSTANTS", 
    "VehiclePreview", 
    "_logger", 
    "absolute_import", 
    "addBuiltInEquipment", 
    "backport", 
    "dependency", 
    "event_dispatcher", 
    "formatters", 
    "g_currentPreviewVehicle", 
    "getDataOneVehicle", 
    "logging", 
    "partial", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.getAmountOfGiftsGenerated

- Kind: method
- Signature: (self, tokenID, mainTokenCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tokenID", 
      "mainTokenCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.getAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.getAvailableOffersByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.getCdnResourcePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cdnRelativePath", 
      "relative"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.getOffer

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.getOfferByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.getReceivedGifts

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.getUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onlyVisible", 
      "includeAllOffers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.iAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.iUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onlyVisible", 
      "includeAllOffers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.isBannerSeen

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.isCdnResourcesReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "timeout"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.isOfferAvailable

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.isOfferUnlocked

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.isSynced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ItemPackEntry(type, id, count, groupID, compensation, iconSource, title, description, extra)

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "compensation", 
    "count", 
    "description", 
    "extra", 
    "groupID", 
    "iconSource", 
    "id", 
    "title", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ItemPackEntry object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ItemPackEntry object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.compensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.extra

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.groupID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.iconSource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 90, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "ATTACHMENT", 
    "BADGE", 
    "BLUEPRINT", 
    "BLUEPRINT_ANY", 
    "BLUEPRINT_INTELEGENCE_DATA", 
    "BLUEPRINT_NATIONAL", 
    "BLUEPRINT_NATIONAL_ANY", 
    "BLUEPRINT_NATIONAL_RANDOM", 
    "CAMOUFLAGE_ALL", 
    "CAMOUFLAGE_DESERT", 
    "CAMOUFLAGE_SUMMER", 
    "CAMOUFLAGE_WINTER", 
    "CREW_100", 
    "CREW_50", 
    "CREW_75", 
    "CREW_BOOK", 
    "CREW_BOOK_BROCHURE", 
    "CREW_BOOK_BROCHURE_RANDOM", 
    "CREW_BOOK_CREW_BOOK", 
    "CREW_BOOK_GUIDE", 
    "CREW_BOOK_GUIDE_RANDOM", 
    "CREW_BOOK_MANUAL_RANDOM", 
    "CREW_BOOK_PERSONAL_BOOK", 
    "CREW_BOOK_RANDOM", 
    "CREW_BOOK_UNIVERSAL_BOOK", 
    "CREW_BOOK_UNIVERSAL_BROCHURE", 
    "CREW_BOOK_UNIVERSAL_GUIDE", 
    "CREW_BUNDLE", 
    "CREW_CUSTOM", 
    "CUSTOM_BATTLE_PASS_POINTS", 
    "CUSTOM_BPCOIN", 
    "CUSTOM_CREDITS", 
    "CUSTOM_CREW_100", 
    "CUSTOM_CRYSTAL", 
    "CUSTOM_EQUIP_COIN", 
    "CUSTOM_EQUIP_COIN_EXTERNAL", 
    "CUSTOM_EVENT_COIN", 
    "CUSTOM_EVENT_COIN_EXTERNAL", 
    "CUSTOM_FREE_XP", 
    "CUSTOM_GOLD", 
    "CUSTOM_PREMIUM", 
    "CUSTOM_PREMIUM_PLUS", 
    "CUSTOM_REFERRAL_CREW", 
    "CUSTOM_SEVERAL_SLOTS", 
    "CUSTOM_SLOT", 
    "CUSTOM_SUPPLY_POINT", 
    "CUSTOM_X3_CREW_BONUS", 
    "CUSTOM_X5_BATTLE_BONUS", 
    "DECAL_1", 
    "DECAL_2", 
    "DEMOUNT_KIT", 
    "DEMOUNT_KITS", 
    "FRONTLINE_TOKEN", 
    "GOODIE_CREDITS", 
    "GOODIE_CREW_EXPERIENCE", 
    "GOODIE_EXPERIENCE", 
    "GOODIE_FREE_AND_CREW_EXPERIENCE", 
    "GOODIE_FREE_EXPERIENCE", 
    "GOODIE_FRONTLINE_EXPERIENCE", 
    "GOODIE_GOLD", 
    "GOODIE_RECERTIFICATIONFORM", 
    "ITEM_CREW_SKIN", 
    "ITEM_DEVICE", 
    "ITEM_EQUIPMENT", 
    "ITEM_SHELL", 
    "MODIFICATION", 
    "OFFER", 
    "OFFER_BATTLE_BOOSTER", 
    "OFFER_BROCHURE", 
    "PAINT_ALL", 
    "PAINT_DESERT", 
    "PAINT_SUMMER", 
    "PAINT_WINTER", 
    "PERSONAL_NUMBER", 
    "PLAYER_BADGE", 
    "PROJECTION_DECAL", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "SINGLE_ACHIEVEMENTS", 
    "STYLE", 
    "TMAN_TOKEN", 
    "TOKEN", 
    "TRADE_IN_INFO", 
    "VEHICLE", 
    "VEHICLE_AT_SPG", 
    "VEHICLE_HEAVY", 
    "VEHICLE_LIGHT", 
    "VEHICLE_MEDIUM", 
    "VEHICLE_SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackTypeGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "CREW", 
    "CREW_BOOKS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DECAL", 
    "DISCOUNT", 
    "GOODIE", 
    "ITEM", 
    "MODIFICATION", 
    "OFFER", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "STYLE", 
    "TMAN_TOKEN", 
    "TOKEN", 
    "TRADE_IN", 
    "VEHICLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_OfferGiftVehiclePreview__getCrewItemPackEntry", 
    "_OfferGiftVehiclePreview__lobbyContext", 
    "_OfferGiftVehiclePreview__offersProvider", 
    "_OfferGiftVehiclePreview__onOffersUpdated", 
    "_OfferGiftVehiclePreview__onServerSettingsChange", 
    "_dispose", 
    "_generateItemsPack", 
    "_getButtonLabel", 
    "_getBuyingPanelData", 
    "_getPreviewDescription", 
    "_onInventoryChanged", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "setBottomPanel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._OfferGiftVehiclePreview__getCrewItemPackEntry

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/offer_gift_vehicle_preview.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._OfferGiftVehiclePreview__onOffersUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/offer_gift_vehicle_preview.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._OfferGiftVehiclePreview__onServerSettingsChange

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/offer_gift_vehicle_preview.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/offer_gift_vehicle_preview.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._generateItemsPack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/offer_gift_vehicle_preview.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._getButtonLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/offer_gift_vehicle_preview.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._getBuyingPanelData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/offer_gift_vehicle_preview.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._getPreviewDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/offer_gift_vehicle_preview.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._onInventoryChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/offer_gift_vehicle_preview.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/offer_gift_vehicle_preview.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/offer_gift_vehicle_preview.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview.setBottomPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/offer_gift_vehicle_preview.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.RentType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLES_RENT", 
    "NO_RENT", 
    "SEASON_CYCLE_RENT", 
    "SEASON_RENT", 
    "TELECOM_RENT", 
    "TIME_RENT", 
    "WINS_RENT", 
    "WOTPLUS_RENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.STORAGE_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "BLUEPRINTS", 
    "BLUEPRINTS_VIEW", 
    "CUSTOMIZATION", 
    "CUSTOMIZATION_VIEW", 
    "FOR_SELL", 
    "FOR_SELL_VIEW", 
    "INVENTORY_TAB_ALL", 
    "INVENTORY_TAB_CONSUMABLE", 
    "INVENTORY_TAB_CREW_BOOKS", 
    "INVENTORY_TAB_EQUIPMENT", 
    "INVENTORY_TAB_MODULES", 
    "INVENTORY_TAB_SHELLS", 
    "IN_HANGAR", 
    "IN_HANGAR_ALL_VEHICLES_TAB", 
    "IN_HANGAR_RENT_VEHICLES_TAB", 
    "IN_HANGAR_RESTORE_VEHICLES_TAB", 
    "IN_HANGAR_VIEW", 
    "OFFERS", 
    "OFFERS_VIEW", 
    "PERSONAL_RESERVES", 
    "PERSONAL_RESERVES_VIEW", 
    "SESSION_TIMEOUT", 
    "STORAGE", 
    "STORAGE_CONSUMABLES_TAB", 
    "STORAGE_CREW_BOOKS_TAB", 
    "STORAGE_DEVICES_TAB", 
    "STORAGE_MODULES_TAB", 
    "STORAGE_REGULAR_ITEMS_TAB", 
    "STORAGE_SHELLS_TAB", 
    "STORAGE_VIEW", 
    "VEHICLES_TAB_ALL", 
    "VEHICLES_TAB_RENT", 
    "VEHICLES_TAB_RESTORE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VEHPREVIEW_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "BATTLE_BONUS", 
    "BOTTOM_PANEL_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_PY_ALIAS", 
    "BOTTOM_PANEL_PY_ALIAS", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_LINKAGE", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_PY_ALIAS", 
    "BOTTOM_PANEL_TRADE_IN_LINKAGE", 
    "BOTTOM_PANEL_TRADE_IN_PY_ALIAS", 
    "BOTTOM_PANEL_WELL", 
    "BOTTOM_PANEL_WELL_PY_ALIAS", 
    "BOTTOM_PANEL_WOT_PLUS_LINKAGE", 
    "BROWSE_LINKAGE", 
    "COLLECTIBLE", 
    "COLLECTIBLE_WITHOUT_MODULES", 
    "CREDIT_BONUS", 
    "CREW_BONUS", 
    "CREW_INFO_DATA_CLASS_NAME", 
    "CREW_INFO_LINKAGE", 
    "CREW_TAB_INJECT", 
    "ELITE_FACT_SHEET_DATA_CLASS_NAME", 
    "ELITE_FACT_SHEET_LINKAGE", 
    "FACT_SHEET_DATA_CLASS_NAME", 
    "FACT_SHEET_LINKAGE", 
    "MODULES_LINKAGE", 
    "MODULES_PY_ALIAS", 
    "PARAMETERS_PY_ALIAS", 
    "REGULAR", 
    "REPLACE_BONUS", 
    "TOP_PANEL_TABS_LINKAGE", 
    "TOP_PANEL_TABS_PY_ALIAS", 
    "TRADE_OFF_WIDGET_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "_VehiclePreview__comparisonBasket", 
    "_VehiclePreview__fullUpdate", 
    "_VehiclePreview__getInfoPanelListDescription", 
    "_VehiclePreview__guiLoader", 
    "_VehiclePreview__handleWindowClose", 
    "_VehiclePreview__heroTanksControl", 
    "_VehiclePreview__onCompareBasketChanged", 
    "_VehiclePreview__onHangarCreateOrRefresh", 
    "_VehiclePreview__onOfferChanged", 
    "_VehiclePreview__onVehicleChanged", 
    "_VehiclePreview__onVehicleLoading", 
    "_VehiclePreview__onViewLoaded", 
    "_VehiclePreview__prepareItems", 
    "_VehiclePreview__settingsCore", 
    "_VehiclePreview__updateCrewTabLabel", 
    "_VehiclePreview__updateHeaderData", 
    "_VehiclePreview__updateModuleBullet", 
    "_VehiclePreview__updateTabsData", 
    "_createSelectableLogic", 
    "_dispose", 
    "_fade3DEntityAndHideTT", 
    "_getData", 
    "_getPrbEntityType", 
    "_hangarSpace", 
    "_highlight3DEntityAndShowTT", 
    "_itemsCache", 
    "_onInventoryChanged", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "_processBackClick", 
    "_resetPostProgressionBullet", 
    "closeView", 
    "handleSelectedEntityUpdated", 
    "onBackClick", 
    "onCompareClick", 
    "onGoToPostProgressionClick", 
    "onOpenInfoTab", 
    "setBottomPanel", 
    "setTopPanel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.LobbySelectableView.LobbySelectableView", 
    "gui.Scaleform.daapi.view.meta.VehiclePreviewMeta.VehiclePreviewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__fullUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__getInfoPanelListDescription

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__handleWindowClose

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__onCompareBasketChanged

- Kind: method
- Signature: (self, changedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "changedData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__onHangarCreateOrRefresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__onOfferChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__onVehicleChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__onVehicleLoading

- Kind: method
- Signature: (self, ctxEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctxEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__onViewLoaded

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__prepareItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__updateCrewTabLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__updateHeaderData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__updateModuleBullet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__updateTabsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._createSelectableLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._fade3DEntityAndHideTT

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._highlight3DEntityAndShowTT

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._onInventoryChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._processBackClick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._resetPostProgressionBullet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 642, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview.closeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview.handleSelectedEntityUpdated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview.onBackClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview.onCompareClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview.onGoToPostProgressionClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview.onOpenInfoTab

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview.setBottomPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview.setTopPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview._logger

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.addBuiltInEquipment

- Kind: function
- Signature: (packItems, itemsCache, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "packItems", 
      "itemsCache", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/items_kit_helper.py", 
    "first_line": 1037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.getDataOneVehicle

- Kind: function
- Signature: (itemsPack, vehicle, vehicleGroupId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "itemsPack", 
      "vehicle", 
      "vehicleGroupId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/items_kit_helper.py", 
    "first_line": 948, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.partial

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.compensation (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.count (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.description (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.extra (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.groupID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.iconSource (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.id (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.title (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.type (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackTypeGroup — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._OfferGiftVehiclePreview__getCrewItemPackEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._OfferGiftVehiclePreview__onOffersUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._OfferGiftVehiclePreview__onServerSettingsChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._generateItemsPack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._getButtonLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._getBuyingPanelData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._getPreviewDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._onInventoryChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview.setBottomPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview — INHERITS → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.RentType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.STORAGE_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VEHPREVIEW_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__fullUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__getInfoPanelListDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__handleWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__onCompareBasketChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__onHangarCreateOrRefresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__onOfferChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__onVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__onVehicleLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__prepareItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__updateCrewTabLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__updateHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__updateModuleBullet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__updateTabsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._createSelectableLogic (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._fade3DEntityAndHideTT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._getData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._getPrbEntityType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._highlight3DEntityAndShowTT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._onInventoryChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._processBackClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._resetPostProgressionBullet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview.handleSelectedEntityUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview.onBackClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview.onCompareClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview.onGoToPostProgressionClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview.onOpenInfoTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview.setBottomPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview.setTopPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — INHERITS → gui.Scaleform.daapi.view.lobby.LobbySelectableView.LobbySelectableView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview — INHERITS → gui.Scaleform.daapi.view.meta.VehiclePreviewMeta.VehiclePreviewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview — IMPORTS → gui.Scaleform.framework.entities.BaseDAAPIComponent (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview — IMPORTS → gui.shared.formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:36:50Z | runtime_introspection | Read-only REPL inventory: 126 symbols and 131 relationships.
