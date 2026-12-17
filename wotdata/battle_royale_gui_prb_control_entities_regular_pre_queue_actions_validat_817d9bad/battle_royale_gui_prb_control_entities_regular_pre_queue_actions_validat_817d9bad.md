# battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator runtime API

- Module: battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:03Z
- Symbols: 67
- Resources: 0

## Runtime symbols

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BaseActionsValidator", 
    "BattleRoyaleActionsValidator", 
    "BattleRoyaleValidator", 
    "IBattleRoyaleController", 
    "PRE_QUEUE_RESTRICTION", 
    "PreQueueActionsValidator", 
    "PrimeTimeStatus", 
    "ValidationResult", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_validate", 
    "addValidator", 
    "addWarning", 
    "removeValidator", 
    "removeWarning"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite.addValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "validator"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite.addWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "warning"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "validator"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "warning"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_isEnabled", 
    "_validate", 
    "canPlayerDoAction"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.IActionsValidator"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator._isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ignoreEnable"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_createStateValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/pre_queue/actions_validator.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/pre_queue/actions_validator.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController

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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PRE_QUEUE_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BAN_IS_SET", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_NO_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MODE_IS_IN_PREANNOUNCE", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "MODE_SEASON_ENDED", 
    "QUALIFICATION_RESULTS_PROCESSING", 
    "UNDEFINED", 
    "VEHICLE_LIMITS", 
    "VEHICLE_WILL_BE_UNLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_createPreviewVehiclesValidator", 
    "_createStateValidator", 
    "_createTutorialValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/actions_validator.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/actions_validator.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/actions_validator.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/actions_validator.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PrimeTimeStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ValidationResult(isValid, restriction, ctx)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "isValid", 
    "restriction"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult.restriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.g_currentVehicle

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

- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ActionsValidatorComposite — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator._isEnabled (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator._validate (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BaseActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleActionsValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleActionsValidator._createStateValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleActionsValidator — INHERITS → gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleValidator._validate (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.BattleRoyaleValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PRE_QUEUE_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PreQueueActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult._make (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult._replace (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator.ValidationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- battle_royale.gui.prb_control.entities.regular.pre_queue.actions_validator — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:03Z | runtime_introspection | Read-only REPL inventory: 67 symbols and 68 relationships.
