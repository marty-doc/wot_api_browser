# gui.impl.lobby.crew.container_vews.quick_training.controller runtime API

- Module: gui.impl.lobby.crew.container_vews.quick_training.controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:44Z
- Symbols: 83
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.container_vews.quick_training.controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "BigWorld", 
    "CREW_BOOKS_PURCHASE_ENABLED", 
    "FREE_XP_STEPPER_ACTION", 
    "GUI_ITEM_TYPE", 
    "HelpNavigateFrom", 
    "ILobbyContext", 
    "IS_MENTORING_LICENSE_ENABLED", 
    "InteractionController", 
    "NO_SLOT", 
    "NO_TANKMAN", 
    "NO_VEHICLE_ID", 
    "QuickTrainingInteractionController", 
    "QuickTrainingViewEvents", 
    "SOUNDS", 
    "SoundGroups", 
    "_ACTION_KEY", 
    "_ACTION_TYPE_KEY", 
    "_ADD_KEY", 
    "_PERCENT_KEY", 
    "dependency", 
    "dialogs", 
    "event_dispatcher", 
    "factory", 
    "goodie_constants", 
    "typing"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.CREW_BOOKS_PURCHASE_ENABLED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.HelpNavigateFrom

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "PERSONALDATA", 
    "PERSONALFILE", 
    "QUICKTRAINING", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.HelpNavigateFrom._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.HelpNavigateFrom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/help_navigate_from.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext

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

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.controller.IS_MENTORING_LICENSE_ENABLED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getEvents", 
    "_getEventsProvider", 
    "context", 
    "eventsProvider", 
    "itemsCache", 
    "refresh", 
    "subscribe", 
    "unsubscribe", 
    "view"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/controllers.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController._getEventsProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/controllers.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController"
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController.eventsProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController"
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController.refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/controllers.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController.subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/controllers.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController.unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/controllers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController.view

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController"
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.NO_SLOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.NO_TANKMAN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.NO_VEHICLE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_QuickTrainingInteractionController__clearAllSelection", 
    "_QuickTrainingInteractionController__refreshStepperWithAcquiringXp", 
    "_QuickTrainingInteractionController__updatePossibleCrewXp", 
    "_getEvents", 
    "_getEventsProvider", 
    "_onBookMouseEnter", 
    "_onBookSelected", 
    "_onBuyBook", 
    "_onCancel", 
    "_onFreeXpManualInput", 
    "_onFreeXpMouseEnter", 
    "_onFreeXpSelected", 
    "_onFreeXpStepperUpdate", 
    "_onLearn", 
    "_onMentoringClick", 
    "_onPostProgression", 
    "_onServerSettingsChange", 
    "lobbyContext", 
    "onAbout", 
    "onCardMouseLeave", 
    "onChangeTankman", 
    "onEmptyWidgetSlotClick", 
    "onGlobalFreeXpChange", 
    "onGoodiesUpdate", 
    "onInventoryUpdate"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.controllers.InteractionController"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._QuickTrainingInteractionController__clearAllSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._QuickTrainingInteractionController__refreshStepperWithAcquiringXp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._QuickTrainingInteractionController__updatePossibleCrewXp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._getEventsProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onBookMouseEnter

- Kind: method
- Signature: (self, bookId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bookId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onBookSelected

- Kind: method
- Signature: (self, bookId, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bookId", 
      "count"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onBuyBook

- Kind: method
- Signature: (bookId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bookId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onCancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onFreeXpManualInput

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onFreeXpMouseEnter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onFreeXpSelected

- Kind: method
- Signature: (self, isSelected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isSelected"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onFreeXpStepperUpdate

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onLearn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onMentoringClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onPostProgression

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController.onAbout

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController.onCardMouseLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController.onChangeTankman

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanID", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [
      "-1", 
      "-1"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController.onEmptyWidgetSlotClick

- Kind: method
- Signature: (self, _, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController.onGlobalFreeXpChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController.onGoodiesUpdate

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController.onInventoryUpdate

- Kind: method
- Signature: (self, invDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invDiff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingViewEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.lobby.container_views.base.events.ComponentEventsBase"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.controller.SOUNDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "COMMON_SOUND_SPACE", 
    "CONVERSION_AWARD", 
    "CREW_BOOKS_ENTRANCE", 
    "CREW_CHANGE_ROLE", 
    "CREW_LEARN_CLICK", 
    "CREW_PERK_UPGRADE", 
    "CREW_RESET_PERK_HUGE_LOSS", 
    "CREW_RESET_PERK_NO_LOSS", 
    "CREW_RESET_PERK_SELECTION", 
    "CREW_RESET_PERK_XP_LOSS", 
    "CREW_TANK_CLICK", 
    "CREW_TIPS_ERROR", 
    "CREW_TIPS_NOTIFICATION", 
    "MENTORING_LICENSE_AWARD", 
    "OVERLAY_HANGAR_GENERAL", 
    "OVERLAY_HANGAR_GENERAL_OFF", 
    "OVERLAY_HANGAR_GENERAL_ON", 
    "OVERLAY_SOUND_SPACE", 
    "STATE_PLACE", 
    "STATE_PLACE_BARRAKS", 
    "STATE_PLACE_HANGAR"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.controller._ACTION_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.container_vews.quick_training.controller._ACTION_TYPE_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.container_vews.quick_training.controller._ADD_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.container_vews.quick_training.controller._PERCENT_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.crew.container_vews.quick_training.controller.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.controller.HelpNavigateFrom — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.HelpNavigateFrom._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.HelpNavigateFrom — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController._getEventsProvider (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController.refresh (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController.subscribe (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController.unsubscribe (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController.context (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController.eventsProvider (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController.view (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.controller.InteractionController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._QuickTrainingInteractionController__clearAllSelection (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._QuickTrainingInteractionController__refreshStepperWithAcquiringXp (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._QuickTrainingInteractionController__updatePossibleCrewXp (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._getEventsProvider (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onBookMouseEnter (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onBookSelected (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onBuyBook (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onCancel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onFreeXpManualInput (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onFreeXpMouseEnter (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onFreeXpSelected (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onFreeXpStepperUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onLearn (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onMentoringClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onPostProgression (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController._onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController.onAbout (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController.onCardMouseLeave (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController.onChangeTankman (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController.onEmptyWidgetSlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController.onGlobalFreeXpChange (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController.onGoodiesUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController.onInventoryUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingInteractionController — INHERITS → gui.impl.lobby.container_views.base.controllers.InteractionController (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.controller.QuickTrainingViewEvents — INHERITS → gui.impl.lobby.container_views.base.events.ComponentEventsBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.controller.SOUNDS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.controller — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.quick_training.controller — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.quick_training.controller — IMPORTS → goodies.goodie_constants (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.quick_training.controller — IMPORTS → gui.impl.dialogs.dialogs (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.quick_training.controller — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.quick_training.controller — IMPORTS → gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.quick_training.controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.quick_training.controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:44Z | runtime_introspection | Read-only REPL inventory: 83 symbols and 81 relationships.
