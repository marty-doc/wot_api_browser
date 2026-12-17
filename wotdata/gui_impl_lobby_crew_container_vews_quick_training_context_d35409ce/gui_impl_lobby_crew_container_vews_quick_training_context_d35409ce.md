# gui.impl.lobby.crew.container_vews.quick_training.context runtime API

- Module: gui.impl.lobby.crew.container_vews.quick_training.context
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:43Z
- Symbols: 154
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.container_vews.quick_training.context

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "CREW_BOOK_RARITY", 
    "CREW_TIPS", 
    "CrewConstants", 
    "FreeXpStepperCalculator", 
    "GUI_ITEM_TYPE", 
    "ILobbyContext", 
    "MAX_SKILLS_EFFICIENCY", 
    "MAX_SKILL_LEVEL", 
    "NO_SLOT", 
    "NO_TANKMAN", 
    "NO_VEHICLE_ID", 
    "QuickTrainingSelectionData", 
    "QuickTrainingViewContext", 
    "REQ_CRITERIA", 
    "SkillLvlFormatter", 
    "TRAINING_TIPS", 
    "TankmanAutoselector", 
    "TankmanContext", 
    "crewBooksViewedCache", 
    "dependency", 
    "first", 
    "quickEarnTmanSkills", 
    "sortItems", 
    "typing"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.context.CREW_BOOK_RARITY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL_TYPES", 
    "CREW_COMMON", 
    "CREW_EPIC", 
    "CREW_RARE", 
    "NO_NATION_TYPES", 
    "ORDER", 
    "PERSONAL", 
    "UNIVERSAL", 
    "UNIVERSAL_BROCHURE", 
    "UNIVERSAL_GUIDE"
  ], 
  "bases": []
}

### gui.impl.lobby.crew.container_vews.quick_training.context.CrewConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "DONT_SHOW_LEVEL", 
    "MAX_BONUS_SKILLS_AMOUNT", 
    "MAX_FULL_SKILLS_FOR_DISCOUNT", 
    "MAX_MAJOR_SKILLS_AMOUNT", 
    "NEW_SKILL", 
    "NO_TANKMAN", 
    "SKILL_EFFICIENCY_MAX_LEVEL", 
    "SKILL_EFFICIENCY_UNTRAINED", 
    "SKILL_MAX_LEVEL", 
    "SKILL_MIN_LEVEL", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.context.CrewConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.CrewConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/crew_constants.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_FreeXpStepperCalculator__convertToFreeXp", 
    "_countResultAndConvertToFreeXp", 
    "getLevelDownXpCost", 
    "getLevelUpXpCost", 
    "getMaxPossibleValue", 
    "getSkillDownXpCost", 
    "getSkillUpXpCost", 
    "itemsCache", 
    "setAquiringPersonalXp", 
    "setCurrentTankman", 
    "setInitialPossibleValues", 
    "setManualInputPossibleValues"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator._FreeXpStepperCalculator__convertToFreeXp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/stepper_calculator.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator._countResultAndConvertToFreeXp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/stepper_calculator.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.getLevelDownXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/stepper_calculator.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.getLevelUpXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/stepper_calculator.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.getMaxPossibleValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/stepper_calculator.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.getSkillDownXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/stepper_calculator.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.getSkillUpXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/stepper_calculator.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.setAquiringPersonalXp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/stepper_calculator.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.setCurrentTankman

- Kind: method
- Signature: (self, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankman"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/stepper_calculator.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.setInitialPossibleValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/stepper_calculator.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.setManualInputPossibleValues

- Kind: method
- Signature: (self, possibleCount, possibleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "possibleCount", 
      "possibleLevel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/stepper_calculator.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.GUI_ITEM_TYPE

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

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext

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

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext", 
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

### gui.impl.lobby.crew.container_vews.quick_training.context.MAX_SKILLS_EFFICIENCY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.MAX_SKILL_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.NO_SLOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.NO_TANKMAN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.NO_VEHICLE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_aquiringCommonXp", 
    "_aquiringPersonalXp", 
    "_freeXP", 
    "_preSelectedBookId", 
    "_preSelectedCommonXp", 
    "_preSelectedFreeXp", 
    "_preSelectedPersonalXp", 
    "_selectedBooks", 
    "books", 
    "clear", 
    "clearPreSelected", 
    "freeXp", 
    "getAcquiringBooksXpValues", 
    "getAllAquiringBooksXpValue", 
    "getBookCountById", 
    "getPersonalBookId", 
    "hasAnyBook", 
    "hasCommonBook", 
    "hasPersonalBook", 
    "isBookPreSelecteed", 
    "preSelectedFreeXp", 
    "setBook", 
    "setFreeXpFromPreSelected", 
    "setPreSelectedBook", 
    "setPreSelectedFreeXp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.books

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/quick_training_selection_data.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.clearPreSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/quick_training_selection_data.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.freeXp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.getAcquiringBooksXpValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/quick_training_selection_data.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.getAllAquiringBooksXpValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/quick_training_selection_data.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.getBookCountById

- Kind: method
- Signature: (self, bookId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bookId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/quick_training_selection_data.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.getPersonalBookId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/quick_training_selection_data.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.hasAnyBook

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.hasCommonBook

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.hasPersonalBook

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.isBookPreSelecteed

- Kind: method
- Signature: (self, bookId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bookId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/quick_training_selection_data.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.preSelectedFreeXp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.setBook

- Kind: method
- Signature: (self, book, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "book", 
      "count"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/quick_training_selection_data.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.setFreeXpFromPreSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/quick_training_selection_data.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.setPreSelectedBook

- Kind: method
- Signature: (self, book)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "book"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/quick_training_selection_data.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.setPreSelectedFreeXp

- Kind: method
- Signature: (self, freeXp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "freeXp"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/quick_training_selection_data.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "_QuickTrainingViewContext__getComputableFreeXpValue", 
    "_QuickTrainingViewContext__getCrewBooks", 
    "_QuickTrainingViewContext__getCurrentVehicle", 
    "_QuickTrainingViewContext__setInitialCrewProperties", 
    "_QuickTrainingViewContext__updateWithNewTankman", 
    "accountMaxedTankmenCount", 
    "alreadyMaxedTankmanName", 
    "canCrewSelectBook", 
    "canCrewSelectFreeXp", 
    "canCrewSelectPersonalBook", 
    "canCurrentTankmanUseFreeXp", 
    "canCurrentTankmanUseMorePersonalBook", 
    "canCurrentTankmanUsePersonalBook", 
    "crew", 
    "crewBooks", 
    "crewTip", 
    "getAcquiringFreeXpValue", 
    "getPossibleCrewSkillsAndEfficiencies", 
    "hasCrewLowTrainedTman", 
    "hasCrewMaxedTman", 
    "hasCrewUntrainedTman", 
    "hasCurrTmanMaxSkillsEfficiency", 
    "hiddenShopItems", 
    "isAllCrewMaxTrained", 
    "isCurrTmanMaxTrained", 
    "isFullCrew", 
    "isMentoringLicenseEnabled", 
    "isSingleTankman", 
    "lobbyContext", 
    "maxPossibleXpCount", 
    "possibleMaxedTankmanName", 
    "postProgressionXp", 
    "rewardBook", 
    "selection", 
    "slotIdx", 
    "stepper", 
    "update", 
    "updateBooks", 
    "updateOnFreeXpGlobalChange", 
    "updateOnGlobalSync", 
    "updatePossibleCrewState", 
    "vehicle", 
    "vehicleID", 
    "willAllTmenGainMaxXp", 
    "willAnyTmanBeMaxed", 
    "xpConversionDiscount", 
    "xpDefaultConversionRate", 
    "xpDiscountConversionRate"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.context.TankmanContext"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext._QuickTrainingViewContext__getComputableFreeXpValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/context.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext._QuickTrainingViewContext__getCrewBooks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/context.py", 
    "first_line": 480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext._QuickTrainingViewContext__getCurrentVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/context.py", 
    "first_line": 473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext._QuickTrainingViewContext__setInitialCrewProperties

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanId"
    ], 
    "code_flags": 67, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/context.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext._QuickTrainingViewContext__updateWithNewTankman

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/context.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.accountMaxedTankmenCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.alreadyMaxedTankmanName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.canCrewSelectBook

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.canCrewSelectFreeXp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.canCrewSelectPersonalBook

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.canCurrentTankmanUseFreeXp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.canCurrentTankmanUseMorePersonalBook

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.canCurrentTankmanUsePersonalBook

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.crewBooks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.crewTip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.getAcquiringFreeXpValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/context.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.getPossibleCrewSkillsAndEfficiencies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/context.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.hasCrewLowTrainedTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.hasCrewMaxedTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.hasCrewUntrainedTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.hasCurrTmanMaxSkillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.hiddenShopItems

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.isAllCrewMaxTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.isCurrTmanMaxTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.isFullCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.isMentoringLicenseEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.isSingleTankman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.maxPossibleXpCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.possibleMaxedTankmanName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.postProgressionXp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.rewardBook

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.selection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.slotIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.stepper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext", 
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
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/context.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.updateBooks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/context.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.updateOnFreeXpGlobalChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/context.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.updateOnGlobalSync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/context.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.updatePossibleCrewState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/context.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.vehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.willAllTmenGainMaxXp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.willAnyTmanBeMaxed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.xpConversionDiscount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.xpDefaultConversionRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.xpDiscountConversionRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "MAX_FRACTION", 
    "MIN_FRACTION", 
    "NDIG", 
    "_SkillLvlFormatter__lvlCost", 
    "_SkillLvlFormatter__residual", 
    "_SkillLvlFormatter__skillLvl", 
    "_cmp", 
    "formatLvl", 
    "formattedSkillLvl", 
    "intSkillLvl", 
    "isSkillLvl", 
    "lvlCostXp", 
    "makeRealLvl", 
    "realSkillLvl", 
    "residualXp", 
    "roundLvl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_formatters.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.formatLvl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_formatters.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.formattedSkillLvl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.intSkillLvl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.isSkillLvl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.lvlCostXp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.makeRealLvl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_formatters.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.realSkillLvl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.residualXp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.roundLvl

- Kind: method
- Signature: (realNumber, ndig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "realNumber", 
      "ndig"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_formatters.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.TRAINING_TIPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL_FULL_TRAINED", 
    "FULL_TRAINED_FEW_MEMBERS", 
    "FULL_TRAINED_PERSONAL", 
    "LOW_PE_CREW", 
    "LOW_PE_NOT_FULL_CREW", 
    "LOW_PE_NOT_TRAINED_CREW", 
    "LOW_PE_NOT_TRAINED_NOT_FULL_CREW", 
    "LOW_PE_TIPS_PERSONAL", 
    "NOT_FULL_AND_NOT_TRAINED_CREW", 
    "NOT_FULL_CREW", 
    "NOT_TRAINED_THIS_VEHICLE", 
    "WILL_FULL_TRAINED_CREW", 
    "WILL_FULL_TRAINED_FEW_MEMBERS", 
    "WILL_FULL_TRAINED_PERSONAL", 
    "tips"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.context.TankmanAutoselector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "clear", 
    "getSelectedTankman", 
    "selectedIdx", 
    "selectedTman", 
    "selectedTmanWithIssues", 
    "selectedTmanWithPerkLimit", 
    "validateTankman"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.context.TankmanAutoselector.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.TankmanAutoselector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/context.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.TankmanAutoselector.getSelectedTankman

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.TankmanAutoselector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/context.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.TankmanAutoselector.validateTankman

- Kind: method
- Signature: (self, tankmanId, idx, isMaxSkillXp, isUntrained, hasMaxSkillsEfficiency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.TankmanAutoselector", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "tankmanId", 
      "idx", 
      "isMaxSkillXp", 
      "isUntrained", 
      "hasMaxSkillsEfficiency"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/context.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.TankmanContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_tankman", 
    "_tankmanCurrentVehicle", 
    "_tankmanID", 
    "_tankmanNativeVehicle", 
    "tankman", 
    "tankmanID", 
    "update"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.context.ContextBase"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.context.TankmanContext.tankman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.TankmanContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.TankmanContext.tankmanID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.TankmanContext"
}

### gui.impl.lobby.crew.container_vews.quick_training.context.TankmanContext.update

- Kind: method
- Signature: (self, tankmanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.context.TankmanContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/context.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.crewBooksViewedCache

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
    "filename": "scripts/client/gui/impl/auxiliary/crew_books_helper.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.quickEarnTmanSkills

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "tankman", 
      "possibleXp", 
      "ignoreEfficiency"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_helpers.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.context.sortItems

- Kind: function
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "items"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_book.py", 
    "first_line": 31, 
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

- gui.impl.lobby.crew.container_vews.quick_training.context.CrewConstants — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.CrewConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.CrewConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator._FreeXpStepperCalculator__convertToFreeXp (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator._countResultAndConvertToFreeXp (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.getLevelDownXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.getLevelUpXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.getMaxPossibleValue (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.getSkillDownXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.getSkillUpXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.setAquiringPersonalXp (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.setCurrentTankman (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.setInitialPossibleValues (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator.setManualInputPossibleValues (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.FreeXpStepperCalculator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.context.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.clear (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.clearPreSelected (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.getAcquiringBooksXpValues (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.getAllAquiringBooksXpValue (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.getBookCountById (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.getPersonalBookId (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.isBookPreSelecteed (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.setBook (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.setFreeXpFromPreSelected (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.setPreSelectedBook (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.setPreSelectedFreeXp (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.books (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.freeXp (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.hasAnyBook (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.hasCommonBook (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.hasPersonalBook (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData.preSelectedFreeXp (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingSelectionData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext._QuickTrainingViewContext__getComputableFreeXpValue (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext._QuickTrainingViewContext__getCrewBooks (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext._QuickTrainingViewContext__getCurrentVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext._QuickTrainingViewContext__setInitialCrewProperties (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext._QuickTrainingViewContext__updateWithNewTankman (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.getAcquiringFreeXpValue (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.getPossibleCrewSkillsAndEfficiencies (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.update (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.updateBooks (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.updateOnFreeXpGlobalChange (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.updateOnGlobalSync (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.updatePossibleCrewState (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.accountMaxedTankmenCount (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.alreadyMaxedTankmanName (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.canCrewSelectBook (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.canCrewSelectFreeXp (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.canCrewSelectPersonalBook (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.canCurrentTankmanUseFreeXp (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.canCurrentTankmanUseMorePersonalBook (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.canCurrentTankmanUsePersonalBook (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.crew (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.crewBooks (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.crewTip (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.hasCrewLowTrainedTman (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.hasCrewMaxedTman (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.hasCrewUntrainedTman (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.hasCurrTmanMaxSkillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.hiddenShopItems (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.isAllCrewMaxTrained (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.isCurrTmanMaxTrained (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.isFullCrew (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.isMentoringLicenseEnabled (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.isSingleTankman (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.maxPossibleXpCount (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.possibleMaxedTankmanName (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.postProgressionXp (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.rewardBook (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.selection (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.slotIdx (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.stepper (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.vehicle (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.vehicleID (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.willAllTmenGainMaxXp (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.willAnyTmanBeMaxed (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.xpConversionDiscount (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.xpDefaultConversionRate (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext.xpDiscountConversionRate (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.QuickTrainingViewContext — INHERITS → gui.impl.lobby.container_views.base.context.TankmanContext (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter._cmp (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.formatLvl (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.makeRealLvl (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.roundLvl (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.formattedSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.intSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.isSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.lvlCostXp (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.realSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter.residualXp (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.SkillLvlFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.context.TRAINING_TIPS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.context.TankmanAutoselector — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.TankmanAutoselector.clear (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.TankmanAutoselector — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.TankmanAutoselector.getSelectedTankman (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.TankmanAutoselector — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.TankmanAutoselector.validateTankman (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.TankmanAutoselector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.context.TankmanContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.context.TankmanContext.update (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.context.TankmanContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.TankmanContext.tankman (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.TankmanContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.quick_training.context.TankmanContext.tankmanID (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.context.TankmanContext — INHERITS → gui.impl.lobby.container_views.base.context.ContextBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.context — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.quick_training.context — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:43Z | runtime_introspection | Read-only REPL inventory: 154 symbols and 145 relationships.
