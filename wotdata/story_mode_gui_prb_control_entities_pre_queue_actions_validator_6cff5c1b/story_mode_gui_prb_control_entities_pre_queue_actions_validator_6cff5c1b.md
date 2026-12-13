# story_mode.gui.prb_control.entities.pre_queue.actions_validator runtime API

- Module: story_mode.gui.prb_control.entities.pre_queue.actions_validator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:37Z
- Symbols: 65
- Resources: 0

## Runtime symbols

### story_mode.gui.prb_control.entities.pre_queue.actions_validator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BaseActionsValidator", 
    "IStoryModeController", 
    "InQueueValidator", 
    "StoryModeActionsValidator", 
    "StoryModeStateValidator", 
    "ValidationResult", 
    "absolute_import", 
    "dependency"
  ]
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.addValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.addWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_isEnabled", 
    "_validate", 
    "canPlayerDoAction"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.IActionsValidator"
  ]
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator._isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "awardShown", 
    "chooseSelectedMissionId", 
    "exitQueue", 
    "filterMissions", 
    "getFirstMission", 
    "getNextMission", 
    "goToBattle", 
    "goToHangar", 
    "goToQueue", 
    "isAnyTaskNotCompleted", 
    "isEnabled", 
    "isEventEntryPointVisible", 
    "isEventMissionSuitable", 
    "isFirstTaskNotCompleted", 
    "isInPrb", 
    "isMissionCompleted", 
    "isMissionLocked", 
    "isMissionTaskCompleted", 
    "isNewNeededForNewbies", 
    "isNewbieGuidanceNeeded", 
    "isOnboarding", 
    "isQuittingBattle", 
    "isSelectedMissionLocked", 
    "isSelectedMissionOnboarding", 
    "isShowActiveModeState", 
    "missions", 
    "needToShowAward", 
    "newMissionIdForNewbies", 
    "onMissionsConfigUpdated", 
    "onOutroVideoComplete", 
    "onSettingsUpdated", 
    "onSyncDataUpdated", 
    "popMissionProgressDiff", 
    "popWaitingToBeShownAwardData", 
    "quitBattle", 
    "selectedMissionId", 
    "setNewForNewbiesSeen", 
    "settings", 
    "startBattleMusic", 
    "startMusic", 
    "stopBattleMusic", 
    "stopMusic", 
    "storyModeInfoPageKey", 
    "switchPrb"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.awardShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.chooseSelectedMissionId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.exitQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.filterMissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.getFirstMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.getNextMission

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.goToBattle

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.goToHangar

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.goToQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isAnyTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isEventEntryPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isEventMissionSuitable

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isFirstTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isInPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isMissionCompleted

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isMissionLocked

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isMissionTaskCompleted

- Kind: method
- Signature: (self, missionId, taskId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isNewNeededForNewbies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isNewbieGuidanceNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isQuittingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isSelectedMissionLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isSelectedMissionOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isShowActiveModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.missions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.needToShowAward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.newMissionIdForNewbies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.onOutroVideoComplete

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.popMissionProgressDiff

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.popWaitingToBeShownAwardData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.quitBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.selectedMissionId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.setNewForNewbiesSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.startBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.startMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.stopBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.stopMusic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.storyModeInfoPageKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.switchPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.InQueueValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.InQueueValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.InQueueValidator"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.StoryModeActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
  ]
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.StoryModeStateValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.StoryModeStateValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.StoryModeStateValidator"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ValidationResult(isValid, restriction, ctx)

Attributes JSON:
{
  "attribute_count": 15, 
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

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.restriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator._isEnabled (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator._validate (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.InQueueValidator — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.InQueueValidator._validate (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.InQueueValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.StoryModeActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.StoryModeStateValidator — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.StoryModeStateValidator._validate (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.StoryModeStateValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._make (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._replace (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:37Z | runtime_introspection | Read-only REPL inventory: 65 symbols and 65 relationships.
