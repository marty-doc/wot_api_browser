# frontline.gui.prb_control.entities.epic.pre_queue.actions_validator runtime API

- Module: frontline.gui.prb_control.entities.epic.pre_queue.actions_validator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:34Z
- Symbols: 148
- Resources: 0

## Runtime symbols

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BaseActionsValidator", 
    "EpicActionsValidator", 
    "EpicVehicleValidator", 
    "IEpicBattleMetaGameController", 
    "ILobbyContext", 
    "PREBATTLE_RESTRICTION", 
    "PRE_QUEUE_RESTRICTION", 
    "PreQueueActionsValidator", 
    "ValidationResult", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "isAnnouncedCycleState", 
    "isVehLevelUnlockableInBattle"
  ]
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite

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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite.addValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite.addWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.BaseActionsValidator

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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.BaseActionsValidator._isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.BaseActionsValidator", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.BaseActionsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.BaseActionsValidator", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.BaseActionsValidator", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.EpicActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_EpicActionsValidator__epicController", 
    "_createVehiclesValidator", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
  ]
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.EpicActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.EpicActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/prb_control/entities/epic/pre_queue/actions_validator.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.EpicActionsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.EpicActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/prb_control/entities/epic/pre_queue/actions_validator.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.EpicVehicleValidator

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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.EpicVehicleValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.EpicVehicleValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/prb_control/entities/epic/pre_queue/actions_validator.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 85, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "skillIDArray", 
      "vehicleCD", 
      "callback", 
      "classVehs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController"
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1937, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1951, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2044, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1964, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1888, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2048, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1845, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1991, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2025, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skillID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1914, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2031, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1961, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "showDefaultTab"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1988, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext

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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext"
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PREBATTLE_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "CREW_NOT_FULL", 
    "HAS_PLAYER_IN_BATTLE", 
    "LIMIT_AMMO", 
    "LIMIT_AT_SPG", 
    "LIMIT_CLASSES", 
    "LIMIT_CLASS_LEVEL", 
    "LIMIT_COMPONENTS", 
    "LIMIT_HEAVY_TANK", 
    "LIMIT_LEVEL", 
    "LIMIT_LIGHT_TANK", 
    "LIMIT_MAX_COUNT", 
    "LIMIT_MAX_OBSERVERS", 
    "LIMIT_MEDIUM_TANK", 
    "LIMIT_MIN_COUNT", 
    "LIMIT_NATIONS", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_SHELLS", 
    "LIMIT_SPG", 
    "LIMIT_TAGS", 
    "LIMIT_TOTAL_LEVEL", 
    "LIMIT_VEHICLES", 
    "PREVIEW_VEHICLE_IS_PRESENT", 
    "SERVER_LIMITS", 
    "TEAM_IS_IN_QUEUE", 
    "TUTORIAL_NOT_FINISHED", 
    "UNDEFINED", 
    "UNIT_NOT_FULL", 
    "UNSUITABLE_VEHICLE_FOR_BATTLE_ROYALE", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CLASS_LIMITS", 
    "VEHICLE_EPIC_ONLY", 
    "VEHICLE_GROUP_IS_NOT_READY", 
    "VEHICLE_GROUP_MIN", 
    "VEHICLE_GROUP_REQUIRED", 
    "VEHICLE_IGR_RENTALS_IS_OVER", 
    "VEHICLE_INVALID_STATES", 
    "VEHICLE_IN_BATTLE", 
    "VEHICLE_IN_PREMIUM_IGR_ONLY", 
    "VEHICLE_NOT_PRESENT", 
    "VEHICLE_NOT_READY", 
    "VEHICLE_NOT_SUPPORTED", 
    "VEHICLE_RENTALS_IS_OVER", 
    "VEHICLE_ROAMING", 
    "VEHICLE_ROTATION_GROUP_LOCKED", 
    "VEHICLE_TELECOM_RENTALS_IS_OVER", 
    "VEHICLE_WILL_BE_UNLOCKED", 
    "VEHICLE_WOT_PLUS_EXCLUSIVE_UNAVAILABLE", 
    "getVehClassRestrictions", 
    "getVehClassTags", 
    "inVehClassLimit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PREBATTLE_RESTRICTION.getVehClassRestrictions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PREBATTLE_RESTRICTION", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PREBATTLE_RESTRICTION.getVehClassTags

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PREBATTLE_RESTRICTION", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PREBATTLE_RESTRICTION.inVehClassLimit

- Kind: method
- Signature: (cls, search)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PREBATTLE_RESTRICTION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "search"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PRE_QUEUE_RESTRICTION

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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator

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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult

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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult", 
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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult"
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult"
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult.restriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult"
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.g_currentVehicle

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

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.isAnnouncedCycleState

- Kind: function
- Signature: (frontlineState=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "frontlineState"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "frontline/scripts/client/frontline/gui/frontline_helpers.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.isVehLevelUnlockableInBattle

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ActionsValidatorComposite — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.BaseActionsValidator — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.BaseActionsValidator._isEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.BaseActionsValidator — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.BaseActionsValidator._validate (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.BaseActionsValidator — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.BaseActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.EpicActionsValidator — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.EpicActionsValidator._createVehiclesValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.EpicActionsValidator — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.EpicActionsValidator._validate (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.EpicActionsValidator — INHERITS → gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.EpicVehicleValidator — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.EpicVehicleValidator._validate (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.EpicVehicleValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — DECLARES_PROPERTY → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.clear (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getBattlesCount (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getCredentials (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getGuiCtx (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getPeripheryName (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getRegionCode (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.getServerSettings (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.isAccountComplete (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.setAccountComplete (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.setCredentials (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.setServerSettings (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.update (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_PROPERTY → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.collectUiStats (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — DECLARES_PROPERTY → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PREBATTLE_RESTRICTION — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PREBATTLE_RESTRICTION.getVehClassRestrictions (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PREBATTLE_RESTRICTION — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PREBATTLE_RESTRICTION.getVehClassTags (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PREBATTLE_RESTRICTION — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PREBATTLE_RESTRICTION.inVehClassLimit (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PREBATTLE_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PRE_QUEUE_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.PreQueueActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult._make (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult — DECLARES_METHOD → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult._replace (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult — DECLARES_PROPERTY → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult — DECLARES_PROPERTY → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult — DECLARES_PROPERTY → frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator.ValidationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- frontline.gui.prb_control.entities.epic.pre_queue.actions_validator — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:34Z | runtime_introspection | Read-only REPL inventory: 148 symbols and 147 relationships.
