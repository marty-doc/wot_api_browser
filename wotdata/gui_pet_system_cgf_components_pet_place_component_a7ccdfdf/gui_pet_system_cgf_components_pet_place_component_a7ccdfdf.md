# gui.pet_system.cgf_components.pet_place_component runtime API

- Module: gui.pet_system.cgf_components.pet_place_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:09Z
- Symbols: 113
- Resources: 0

## Runtime symbols

### gui.pet_system.cgf_components.pet_place_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "ILobbyContext", 
    "IPetSystemController", 
    "List", 
    "Math", 
    "PET_RTPC_DOG_TYPE", 
    "PetPlaceComponent", 
    "PetPlaceName", 
    "PetPrefabSystem", 
    "PetsConsts", 
    "WWISE", 
    "_ActivePrefabInfo", 
    "_LoadingPrefabInfo", 
    "dependency", 
    "getPetPrefabByID", 
    "namedtuple", 
    "partial", 
    "pet_constants", 
    "registerComponent", 
    "typing"
  ]
}

### gui.pet_system.cgf_components.pet_place_component.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.pet_system.cgf_components.pet_place_component.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ComponentProperty", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shift"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ComponentProperty"
}

### gui.pet_system.cgf_components.pet_place_component.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ComponentProperty"
}

### gui.pet_system.cgf_components.pet_place_component.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ComponentProperty"
}

### gui.pet_system.cgf_components.pet_place_component.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ComponentProperty"
}

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext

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

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext", 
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

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext", 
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

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext", 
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

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext", 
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

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext", 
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

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext", 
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

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext", 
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

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext", 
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

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext", 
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

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext", 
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

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext", 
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

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext", 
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

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext", 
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

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext", 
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

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext", 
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

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext", 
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

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext", 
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

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext", 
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

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext", 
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

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext", 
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

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext", 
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

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext", 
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

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext", 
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

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext"
}

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext", 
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

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext", 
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

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext", 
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

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext", 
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

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext", 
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

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext", 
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

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext", 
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

### gui.pet_system.cgf_components.pet_place_component.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.ILobbyContext", 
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

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "addPetDev", 
    "addSynergyDev", 
    "buyPet", 
    "canInteractInHangar", 
    "changePet", 
    "checkBonusCapsForPetBonus", 
    "commandSender", 
    "getActiveEvent", 
    "getActivePet", 
    "getAvailableBonuses", 
    "getAvailableNames", 
    "getBonusConfig", 
    "getGeneralConfig", 
    "getPetEventConfig", 
    "getPetIDInHangar", 
    "getPetSynergyConfig", 
    "getPetsConfig", 
    "getPetsPromoConfig", 
    "getStateBehavior", 
    "getUnlockedAndPromoPets", 
    "getUnlockedPets", 
    "haveActivePromotion", 
    "isEnabled", 
    "isFirstClickEnable", 
    "isInEventFullscreen", 
    "isInStorage", 
    "isPetInHangarPromoting", 
    "onStorageEntered", 
    "onStorageExited", 
    "onUpdateActivePet", 
    "onUpdateAppliedBonus", 
    "onUpdateCanInteractInHangar", 
    "onUpdateEventData", 
    "onUpdatePrefab", 
    "onUpdateSynergy", 
    "onUpdateUnlockedPetsIDs", 
    "petInHangar", 
    "petProxy", 
    "requester", 
    "selectActivePet", 
    "selectPetName", 
    "selectPetStateBehavior", 
    "sendFirstClick", 
    "showEventView", 
    "storageProxy"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.addPetDev

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.addSynergyDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "synergyPoints", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.buyPet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.canInteractInHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.changePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.checkBonusCapsForPetBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.commandSender

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getActiveEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getActivePet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getAvailableBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getAvailableNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getBonusConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getGeneralConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getPetEventConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getPetIDInHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getPetSynergyConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getPetsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getPetsPromoConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getStateBehavior

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getUnlockedAndPromoPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getUnlockedPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.haveActivePromotion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.isFirstClickEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.isInEventFullscreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.isInStorage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.isPetInHangarPromoting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.onStorageEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.onStorageExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.petInHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.petProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.selectActivePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.selectPetName

- Kind: method
- Signature: (self, petID, nameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "petID", 
      "nameID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.selectPetStateBehavior

- Kind: method
- Signature: (self, stateBehavior)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateBehavior"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.sendFirstClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.showEventView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isFullScreen"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.IPetSystemController.storageProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.IPetSystemController"
}

### gui.pet_system.cgf_components.pet_place_component.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### gui.pet_system.cgf_components.pet_place_component.PET_RTPC_DOG_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.pet_system.cgf_components.pet_place_component.PetPlaceComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "names", 
    "placeName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.pet_system.cgf_components.pet_place_component.PetPlaceName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "DEFAULT", 
    "STORAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "PlaceIterate", 
    "PlacementActivated", 
    "Reactions", 
    "_PetPrefabSystem__onServerSettingsChanged", 
    "_activePet", 
    "_createPet", 
    "_loadingPet", 
    "_onPrefabLoaded", 
    "_removePet", 
    "_setRTPC", 
    "lobbyContext", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onUpdatePetPlace", 
    "petController", 
    "update", 
    "updateActivePet"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem._PetPrefabSystem__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/cgf_components/pet_place_component.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem._createPet

- Kind: method
- Signature: (self, prefabPath, placeGO, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "prefabPath", 
      "placeGO", 
      "petID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/cgf_components/pet_place_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem._onPrefabLoaded

- Kind: method
- Signature: (self, loadingPet, petID, objects, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "loadingPet", 
      "petID", 
      "objects", 
      "queue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/cgf_components/pet_place_component.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem._removePet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/cgf_components/pet_place_component.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem._setRTPC

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/cgf_components/pet_place_component.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/cgf_components/pet_place_component.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/cgf_components/pet_place_component.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem.onUpdatePetPlace

- Kind: method
- Signature: (self, petPlaceName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petPlaceName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/cgf_components/pet_place_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/cgf_components/pet_place_component.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem.updateActivePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/cgf_components/pet_place_component.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.cgf_components.pet_place_component.PetsConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "CONFIG_NAME", 
    "PET", 
    "PETS", 
    "PET_BATTLE_PREFAB", 
    "PET_BONUSES", 
    "PET_BONUS_IDS", 
    "PET_BREED", 
    "PET_EVENTS", 
    "PET_EVENT_IDS", 
    "PET_ID", 
    "PET_NAMES", 
    "PET_NAMES_DEFAULT", 
    "PET_NAMES_DEFAULT_LOCKED", 
    "PET_NAMES_UNLOCKED", 
    "PET_NOT_IN_SHOP", 
    "PET_PREFAB", 
    "PET_PRICE", 
    "PET_SYNERGY_GROUP_ID", 
    "PET_TYPE", 
    "STOCK_NAMES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ActivePrefabInfo(petID, prefabGO)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "petID", 
    "prefabGO"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo", 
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

### gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ActivePrefabInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo", 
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

### gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ActivePrefabInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo", 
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

### gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo.petID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo"
}

### gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo.prefabGO

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo"
}

### gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_LoadingPrefabInfo(prefabPath, placeGO, petID)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "petID", 
    "placeGO", 
    "prefabPath"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo", 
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

### gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _LoadingPrefabInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo", 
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

### gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _LoadingPrefabInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo", 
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

### gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo.petID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo"
}

### gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo.placeGO

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo"
}

### gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo.prefabPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo"
}

### gui.pet_system.cgf_components.pet_place_component.getPetPrefabByID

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

### gui.pet_system.cgf_components.pet_place_component.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.pet_system.cgf_components.pet_place_component.partial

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

### gui.pet_system.cgf_components.pet_place_component.registerComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 127, 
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

- gui.pet_system.cgf_components.pet_place_component.ComponentProperty — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.ComponentProperty.applyIndex (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ComponentProperty — DECLARES_PROPERTY → gui.pet_system.cgf_components.pet_place_component.ComponentProperty.index (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component.ComponentProperty — DECLARES_PROPERTY → gui.pet_system.cgf_components.pet_place_component.ComponentProperty.metadata (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component.ComponentProperty — DECLARES_PROPERTY → gui.pet_system.cgf_components.pet_place_component.ComponentProperty.name (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component.ComponentProperty — DECLARES_PROPERTY → gui.pet_system.cgf_components.pet_place_component.ComponentProperty.ownerName (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.clear (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.update (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_PROPERTY → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — DECLARES_PROPERTY → gui.pet_system.cgf_components.pet_place_component.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.addPetDev (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.addSynergyDev (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.buyPet (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.changePet (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getActiveEvent (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getActivePet (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getAvailableBonuses (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getAvailableNames (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getBonusConfig (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getGeneralConfig (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getPetEventConfig (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getPetIDInHangar (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getPetSynergyConfig (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getPetsConfig (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getPetsPromoConfig (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getStateBehavior (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.getUnlockedPets (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.haveActivePromotion (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.isFirstClickEnable (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.onStorageEntered (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.onStorageExited (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.selectActivePet (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.selectPetName (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.selectPetStateBehavior (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.sendFirstClick (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.showEventView (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.canInteractInHangar (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.commandSender (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.isEnabled (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.isInEventFullscreen (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.isInStorage (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.petInHangar (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.petProxy (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.requester (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.cgf_components.pet_place_component.IPetSystemController.storageProxy (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component.IPetSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.pet_system.cgf_components.pet_place_component.List — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.pet_system.cgf_components.pet_place_component.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- gui.pet_system.cgf_components.pet_place_component.PetPlaceComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.pet_system.cgf_components.pet_place_component.PetPlaceName — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem._PetPrefabSystem__onServerSettingsChanged (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem._createPet (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem._onPrefabLoaded (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem._removePet (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem._setRTPC (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem.onMappingLoaded (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem.onMappingUnloaded (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem.onUpdatePetPlace (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem.update (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem.updateActivePet (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component.PetPrefabSystem — INHERITS → CGF.System (Runtime class __bases__)
- gui.pet_system.cgf_components.pet_place_component.PetsConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo._asdict (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo._make (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo._replace (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo — DECLARES_PROPERTY → gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo.petID (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo — DECLARES_PROPERTY → gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo.prefabGO (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component._ActivePrefabInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo._asdict (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo._make (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo — DECLARES_METHOD → gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo._replace (Runtime class dictionary)
- gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo — DECLARES_PROPERTY → gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo.petID (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo — DECLARES_PROPERTY → gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo.placeGO (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo — DECLARES_PROPERTY → gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo.prefabPath (Runtime property descriptor)
- gui.pet_system.cgf_components.pet_place_component._LoadingPrefabInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.pet_system.cgf_components.pet_place_component.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.pet_system.cgf_components.pet_place_component — IMPORTS → CGF (Runtime module namespace reference)
- gui.pet_system.cgf_components.pet_place_component — IMPORTS → Math (Runtime module namespace reference)
- gui.pet_system.cgf_components.pet_place_component — IMPORTS → WWISE (Runtime module namespace reference)
- gui.pet_system.cgf_components.pet_place_component — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.pet_system.cgf_components.pet_place_component — IMPORTS → pet_system_common.pet_constants (Runtime module namespace reference)
- gui.pet_system.cgf_components.pet_place_component — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:09Z | runtime_introspection | Read-only REPL inventory: 113 symbols and 115 relationships.
