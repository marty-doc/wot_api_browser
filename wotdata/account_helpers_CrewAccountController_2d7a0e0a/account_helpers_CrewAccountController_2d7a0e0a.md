# account_helpers.CrewAccountController runtime API

- Module: account_helpers.CrewAccountController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:11Z
- Symbols: 76
- Resources: 0

## Runtime symbols

### account_helpers.CrewAccountController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CrewAccountController", 
    "GUI_ITEM_TYPE", 
    "IGameController", 
    "IHangarSpace", 
    "IItemsCache", 
    "NotificationPriorityLevel", 
    "SystemMessages", 
    "TankmanAutoReturn", 
    "absolute_import", 
    "decorators", 
    "dependency", 
    "g_currentVehicle"
  ]
}

### account_helpers.CrewAccountController.CrewAccountController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_CrewAccountController__hangarSpace", 
    "_CrewAccountController__itemsCache", 
    "_CrewAccountController__onStartSynchronizeInventory", 
    "_CrewAccountController__returnCrew", 
    "clear", 
    "clearTankmanAnimanions", 
    "getAutoReturnCrewData", 
    "getSkillsCrewBooksConversion", 
    "getSkillsCrewBoostersReplacement", 
    "getTankmanVeteranAnimanion", 
    "hasLearnedSkillAnimation", 
    "indexSkillsUnlockAnimation", 
    "onAvatarBecomePlayer", 
    "setAutoReturnCrewData", 
    "setConversionResults", 
    "setLearnedSkillsAnimanion", 
    "setTankmanVeteranAnimanionPlayed"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### account_helpers.CrewAccountController.CrewAccountController._CrewAccountController__onStartSynchronizeInventory

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.CrewAccountController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/CrewAccountController.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.CrewAccountController._CrewAccountController__returnCrew

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.CrewAccountController", 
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

### account_helpers.CrewAccountController.CrewAccountController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.CrewAccountController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/CrewAccountController.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.CrewAccountController.clearTankmanAnimanions

- Kind: method
- Signature: (self, tankmaninvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.CrewAccountController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmaninvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/CrewAccountController.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.CrewAccountController.getAutoReturnCrewData

- Kind: method
- Signature: (self, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.CrewAccountController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/CrewAccountController.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.CrewAccountController.getSkillsCrewBooksConversion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.CrewAccountController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/CrewAccountController.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.CrewAccountController.getSkillsCrewBoostersReplacement

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.CrewAccountController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/CrewAccountController.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.CrewAccountController.getTankmanVeteranAnimanion

- Kind: method
- Signature: (self, tankmaninvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.CrewAccountController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmaninvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/CrewAccountController.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.CrewAccountController.hasLearnedSkillAnimation

- Kind: method
- Signature: (self, tankmaninvID, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.CrewAccountController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmaninvID", 
      "skillName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/CrewAccountController.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.CrewAccountController.indexSkillsUnlockAnimation

- Kind: method
- Signature: (self, tankmaninvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.CrewAccountController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmaninvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/CrewAccountController.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.CrewAccountController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.CrewAccountController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/CrewAccountController.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.CrewAccountController.setAutoReturnCrewData

- Kind: method
- Signature: (self, vehicleIntCD, skipTmanInvIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.CrewAccountController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleIntCD", 
      "skipTmanInvIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/CrewAccountController.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.CrewAccountController.setConversionResults

- Kind: method
- Signature: (self, resultsDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.CrewAccountController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resultsDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/CrewAccountController.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.CrewAccountController.setLearnedSkillsAnimanion

- Kind: method
- Signature: (self, tankmaninvID, learnedSkills)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.CrewAccountController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmaninvID", 
      "learnedSkills"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/CrewAccountController.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.CrewAccountController.setTankmanVeteranAnimanionPlayed

- Kind: method
- Signature: (self, tankmaninvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.CrewAccountController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmaninvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/CrewAccountController.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.GUI_ITEM_TYPE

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

### account_helpers.CrewAccountController.IGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "fini", 
    "init", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onServerReplayEntering", 
    "onServerReplayExiting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.CrewAccountController.IGameController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.IGameController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.IGameController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.IGameController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.IGameController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.IGameController.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.IGameController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.IGameController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.IGameController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.IGameController.onServerReplayEntering

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.IGameController.onServerReplayExiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.CrewAccountController.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotId", 
      "areaId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.CrewAccountController.IHangarSpace"
}

### account_helpers.CrewAccountController.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.CrewAccountController.IHangarSpace"
}

### account_helpers.CrewAccountController.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.CrewAccountController.IHangarSpace"
}

### account_helpers.CrewAccountController.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.CrewAccountController.IHangarSpace"
}

### account_helpers.CrewAccountController.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.CrewAccountController.IHangarSpace"
}

### account_helpers.CrewAccountController.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isPremium", 
      "attrs", 
      "premiumExpiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPremium", 
      "forceRefresh"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.CrewAccountController.IHangarSpace"
}

### account_helpers.CrewAccountController.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.CrewAccountController.IHangarSpace"
}

### account_helpers.CrewAccountController.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.CrewAccountController.IHangarSpace"
}

### account_helpers.CrewAccountController.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.CrewAccountController.IHangarSpace"
}

### account_helpers.CrewAccountController.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit", 
      "showWaitingBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.CrewAccountController.IHangarSpace"
}

### account_helpers.CrewAccountController.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.CrewAccountController.IHangarSpace"
}

### account_helpers.CrewAccountController.IItemsCache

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

### account_helpers.CrewAccountController.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.CrewAccountController.IItemsCache"
}

### account_helpers.CrewAccountController.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IItemsCache", 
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

### account_helpers.CrewAccountController.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IItemsCache", 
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

### account_helpers.CrewAccountController.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.CrewAccountController.IItemsCache"
}

### account_helpers.CrewAccountController.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IItemsCache", 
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

### account_helpers.CrewAccountController.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.IItemsCache", 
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

### account_helpers.CrewAccountController.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.CrewAccountController.IItemsCache"
}

### account_helpers.CrewAccountController.NotificationPriorityLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.CrewAccountController.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.NotificationPriorityLevel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/notifications.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.TankmanAutoReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_errorHandler", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.tankman.TankmanReturn"
  ]
}

### account_helpers.CrewAccountController.TankmanAutoReturn._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.TankmanAutoReturn", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.TankmanAutoReturn._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CrewAccountController.TankmanAutoReturn", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.CrewAccountController.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- account_helpers.CrewAccountController.CrewAccountController — DECLARES_METHOD → account_helpers.CrewAccountController.CrewAccountController._CrewAccountController__onStartSynchronizeInventory (Runtime class dictionary)
- account_helpers.CrewAccountController.CrewAccountController — DECLARES_METHOD → account_helpers.CrewAccountController.CrewAccountController._CrewAccountController__returnCrew (Runtime class dictionary)
- account_helpers.CrewAccountController.CrewAccountController — DECLARES_METHOD → account_helpers.CrewAccountController.CrewAccountController.clear (Runtime class dictionary)
- account_helpers.CrewAccountController.CrewAccountController — DECLARES_METHOD → account_helpers.CrewAccountController.CrewAccountController.clearTankmanAnimanions (Runtime class dictionary)
- account_helpers.CrewAccountController.CrewAccountController — DECLARES_METHOD → account_helpers.CrewAccountController.CrewAccountController.getAutoReturnCrewData (Runtime class dictionary)
- account_helpers.CrewAccountController.CrewAccountController — DECLARES_METHOD → account_helpers.CrewAccountController.CrewAccountController.getSkillsCrewBooksConversion (Runtime class dictionary)
- account_helpers.CrewAccountController.CrewAccountController — DECLARES_METHOD → account_helpers.CrewAccountController.CrewAccountController.getSkillsCrewBoostersReplacement (Runtime class dictionary)
- account_helpers.CrewAccountController.CrewAccountController — DECLARES_METHOD → account_helpers.CrewAccountController.CrewAccountController.getTankmanVeteranAnimanion (Runtime class dictionary)
- account_helpers.CrewAccountController.CrewAccountController — DECLARES_METHOD → account_helpers.CrewAccountController.CrewAccountController.hasLearnedSkillAnimation (Runtime class dictionary)
- account_helpers.CrewAccountController.CrewAccountController — DECLARES_METHOD → account_helpers.CrewAccountController.CrewAccountController.indexSkillsUnlockAnimation (Runtime class dictionary)
- account_helpers.CrewAccountController.CrewAccountController — DECLARES_METHOD → account_helpers.CrewAccountController.CrewAccountController.onAvatarBecomePlayer (Runtime class dictionary)
- account_helpers.CrewAccountController.CrewAccountController — DECLARES_METHOD → account_helpers.CrewAccountController.CrewAccountController.setAutoReturnCrewData (Runtime class dictionary)
- account_helpers.CrewAccountController.CrewAccountController — DECLARES_METHOD → account_helpers.CrewAccountController.CrewAccountController.setConversionResults (Runtime class dictionary)
- account_helpers.CrewAccountController.CrewAccountController — DECLARES_METHOD → account_helpers.CrewAccountController.CrewAccountController.setLearnedSkillsAnimanion (Runtime class dictionary)
- account_helpers.CrewAccountController.CrewAccountController — DECLARES_METHOD → account_helpers.CrewAccountController.CrewAccountController.setTankmanVeteranAnimanionPlayed (Runtime class dictionary)
- account_helpers.CrewAccountController.CrewAccountController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- account_helpers.CrewAccountController.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.CrewAccountController.IGameController — DECLARES_METHOD → account_helpers.CrewAccountController.IGameController.fini (Runtime class dictionary)
- account_helpers.CrewAccountController.IGameController — DECLARES_METHOD → account_helpers.CrewAccountController.IGameController.init (Runtime class dictionary)
- account_helpers.CrewAccountController.IGameController — DECLARES_METHOD → account_helpers.CrewAccountController.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.CrewAccountController.IGameController — DECLARES_METHOD → account_helpers.CrewAccountController.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.CrewAccountController.IGameController — DECLARES_METHOD → account_helpers.CrewAccountController.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- account_helpers.CrewAccountController.IGameController — DECLARES_METHOD → account_helpers.CrewAccountController.IGameController.onConnected (Runtime class dictionary)
- account_helpers.CrewAccountController.IGameController — DECLARES_METHOD → account_helpers.CrewAccountController.IGameController.onDisconnected (Runtime class dictionary)
- account_helpers.CrewAccountController.IGameController — DECLARES_METHOD → account_helpers.CrewAccountController.IGameController.onLobbyInited (Runtime class dictionary)
- account_helpers.CrewAccountController.IGameController — DECLARES_METHOD → account_helpers.CrewAccountController.IGameController.onLobbyStarted (Runtime class dictionary)
- account_helpers.CrewAccountController.IGameController — DECLARES_METHOD → account_helpers.CrewAccountController.IGameController.onServerReplayEntering (Runtime class dictionary)
- account_helpers.CrewAccountController.IGameController — DECLARES_METHOD → account_helpers.CrewAccountController.IGameController.onServerReplayExiting (Runtime class dictionary)
- account_helpers.CrewAccountController.IGameController — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.CrewAccountController.IHangarSpace — DECLARES_METHOD → account_helpers.CrewAccountController.IHangarSpace.destroy (Runtime class dictionary)
- account_helpers.CrewAccountController.IHangarSpace — DECLARES_METHOD → account_helpers.CrewAccountController.IHangarSpace.getAnchorParams (Runtime class dictionary)
- account_helpers.CrewAccountController.IHangarSpace — DECLARES_METHOD → account_helpers.CrewAccountController.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- account_helpers.CrewAccountController.IHangarSpace — DECLARES_METHOD → account_helpers.CrewAccountController.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- account_helpers.CrewAccountController.IHangarSpace — DECLARES_METHOD → account_helpers.CrewAccountController.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- account_helpers.CrewAccountController.IHangarSpace — DECLARES_METHOD → account_helpers.CrewAccountController.IHangarSpace.init (Runtime class dictionary)
- account_helpers.CrewAccountController.IHangarSpace — DECLARES_METHOD → account_helpers.CrewAccountController.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- account_helpers.CrewAccountController.IHangarSpace — DECLARES_METHOD → account_helpers.CrewAccountController.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- account_helpers.CrewAccountController.IHangarSpace — DECLARES_METHOD → account_helpers.CrewAccountController.IHangarSpace.refreshSpace (Runtime class dictionary)
- account_helpers.CrewAccountController.IHangarSpace — DECLARES_METHOD → account_helpers.CrewAccountController.IHangarSpace.removeVehicle (Runtime class dictionary)
- account_helpers.CrewAccountController.IHangarSpace — DECLARES_METHOD → account_helpers.CrewAccountController.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- account_helpers.CrewAccountController.IHangarSpace — DECLARES_METHOD → account_helpers.CrewAccountController.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- account_helpers.CrewAccountController.IHangarSpace — DECLARES_METHOD → account_helpers.CrewAccountController.IHangarSpace.spaceLoading (Runtime class dictionary)
- account_helpers.CrewAccountController.IHangarSpace — DECLARES_METHOD → account_helpers.CrewAccountController.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- account_helpers.CrewAccountController.IHangarSpace — DECLARES_METHOD → account_helpers.CrewAccountController.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- account_helpers.CrewAccountController.IHangarSpace — DECLARES_METHOD → account_helpers.CrewAccountController.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- account_helpers.CrewAccountController.IHangarSpace — DECLARES_METHOD → account_helpers.CrewAccountController.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- account_helpers.CrewAccountController.IHangarSpace — DECLARES_METHOD → account_helpers.CrewAccountController.IHangarSpace.updateVehicle (Runtime class dictionary)
- account_helpers.CrewAccountController.IHangarSpace — DECLARES_METHOD → account_helpers.CrewAccountController.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- account_helpers.CrewAccountController.IHangarSpace — DECLARES_METHOD → account_helpers.CrewAccountController.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- account_helpers.CrewAccountController.IHangarSpace — DECLARES_PROPERTY → account_helpers.CrewAccountController.IHangarSpace.inited (Runtime property descriptor)
- account_helpers.CrewAccountController.IHangarSpace — DECLARES_PROPERTY → account_helpers.CrewAccountController.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- account_helpers.CrewAccountController.IHangarSpace — DECLARES_PROPERTY → account_helpers.CrewAccountController.IHangarSpace.isModelLoaded (Runtime property descriptor)
- account_helpers.CrewAccountController.IHangarSpace — DECLARES_PROPERTY → account_helpers.CrewAccountController.IHangarSpace.isPremium (Runtime property descriptor)
- account_helpers.CrewAccountController.IHangarSpace — DECLARES_PROPERTY → account_helpers.CrewAccountController.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- account_helpers.CrewAccountController.IHangarSpace — DECLARES_PROPERTY → account_helpers.CrewAccountController.IHangarSpace.space (Runtime property descriptor)
- account_helpers.CrewAccountController.IHangarSpace — DECLARES_PROPERTY → account_helpers.CrewAccountController.IHangarSpace.spaceID (Runtime property descriptor)
- account_helpers.CrewAccountController.IHangarSpace — DECLARES_PROPERTY → account_helpers.CrewAccountController.IHangarSpace.spaceInited (Runtime property descriptor)
- account_helpers.CrewAccountController.IHangarSpace — DECLARES_PROPERTY → account_helpers.CrewAccountController.IHangarSpace.spacePath (Runtime property descriptor)
- account_helpers.CrewAccountController.IHangarSpace — DECLARES_PROPERTY → account_helpers.CrewAccountController.IHangarSpace.videoCameraController (Runtime property descriptor)
- account_helpers.CrewAccountController.IHangarSpace — DECLARES_PROPERTY → account_helpers.CrewAccountController.IHangarSpace.visibilityMask (Runtime property descriptor)
- account_helpers.CrewAccountController.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.CrewAccountController.IItemsCache — DECLARES_METHOD → account_helpers.CrewAccountController.IItemsCache.fini (Runtime class dictionary)
- account_helpers.CrewAccountController.IItemsCache — DECLARES_METHOD → account_helpers.CrewAccountController.IItemsCache.init (Runtime class dictionary)
- account_helpers.CrewAccountController.IItemsCache — DECLARES_METHOD → account_helpers.CrewAccountController.IItemsCache.onDisconnected (Runtime class dictionary)
- account_helpers.CrewAccountController.IItemsCache — DECLARES_METHOD → account_helpers.CrewAccountController.IItemsCache.update (Runtime class dictionary)
- account_helpers.CrewAccountController.IItemsCache — DECLARES_PROPERTY → account_helpers.CrewAccountController.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- account_helpers.CrewAccountController.IItemsCache — DECLARES_PROPERTY → account_helpers.CrewAccountController.IItemsCache.items (Runtime property descriptor)
- account_helpers.CrewAccountController.IItemsCache — DECLARES_PROPERTY → account_helpers.CrewAccountController.IItemsCache.waitForSync (Runtime property descriptor)
- account_helpers.CrewAccountController.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- account_helpers.CrewAccountController.NotificationPriorityLevel — DECLARES_METHOD → account_helpers.CrewAccountController.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- account_helpers.CrewAccountController.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.CrewAccountController.TankmanAutoReturn — DECLARES_METHOD → account_helpers.CrewAccountController.TankmanAutoReturn._errorHandler (Runtime class dictionary)
- account_helpers.CrewAccountController.TankmanAutoReturn — DECLARES_METHOD → account_helpers.CrewAccountController.TankmanAutoReturn._successHandler (Runtime class dictionary)
- account_helpers.CrewAccountController.TankmanAutoReturn — INHERITS → gui.shared.gui_items.processors.tankman.TankmanReturn (Runtime class __bases__)
- account_helpers.CrewAccountController — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- account_helpers.CrewAccountController — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- account_helpers.CrewAccountController — IMPORTS → gui.shared.utils.decorators (Runtime module namespace reference)
- account_helpers.CrewAccountController — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:11Z | runtime_introspection | Read-only REPL inventory: 76 symbols and 78 relationships.
