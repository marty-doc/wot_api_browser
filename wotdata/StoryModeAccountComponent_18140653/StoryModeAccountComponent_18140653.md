# StoryModeAccountComponent runtime API

- Module: StoryModeAccountComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:48Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### StoryModeAccountComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AccountCommands", 
    "BaseAccountExtensionComponent", 
    "IStoryModeController", 
    "QUEUE_TYPE", 
    "StoryModeAccountComponent", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents"
  ]
}

### StoryModeAccountComponent.BaseAccountExtensionComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "account", 
    "base", 
    "instance"
  ], 
  "bases": [
    "BigWorld.StaticScriptComponent"
  ]
}

### StoryModeAccountComponent.BaseAccountExtensionComponent.account

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeAccountComponent.BaseAccountExtensionComponent"
}

### StoryModeAccountComponent.BaseAccountExtensionComponent.base

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeAccountComponent.BaseAccountExtensionComponent"
}

### StoryModeAccountComponent.BaseAccountExtensionComponent.instance

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.BaseAccountExtensionComponent"
}

### StoryModeAccountComponent.IStoryModeController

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

### StoryModeAccountComponent.IStoryModeController.awardShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.chooseSelectedMissionId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.exitQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.filterMissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.getFirstMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.getNextMission

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.goToBattle

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.goToHangar

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.goToQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.isAnyTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.isEventEntryPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.isEventMissionSuitable

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.isFirstTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.isInPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.isMissionCompleted

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.isMissionLocked

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.isMissionTaskCompleted

- Kind: method
- Signature: (self, missionId, taskId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.isNewNeededForNewbies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.isNewbieGuidanceNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.isOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.isQuittingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.isSelectedMissionLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.isSelectedMissionOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.isShowActiveModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.missions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.needToShowAward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.newMissionIdForNewbies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.onOutroVideoComplete

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.popMissionProgressDiff

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.popWaitingToBeShownAwardData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.quitBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.selectedMissionId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.setNewForNewbiesSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.startBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.startMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.stopBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.stopMusic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.storyModeInfoPageKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.IStoryModeController.switchPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.IStoryModeController"
}

### StoryModeAccountComponent.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### StoryModeAccountComponent.StoryModeAccountComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_storyModeCtrl", 
    "dequeueBattle", 
    "enqueueBattle"
  ], 
  "bases": [
    "BaseAccountExtensionComponent.BaseAccountExtensionComponent"
  ]
}

### StoryModeAccountComponent.StoryModeAccountComponent.dequeueBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.StoryModeAccountComponent"
}

### StoryModeAccountComponent.StoryModeAccountComponent.enqueueBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StoryModeAccountComponent.StoryModeAccountComponent"
}

### StoryModeAccountComponent.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- StoryModeAccountComponent.BaseAccountExtensionComponent — DECLARES_METHOD → StoryModeAccountComponent.BaseAccountExtensionComponent.instance (Runtime class dictionary)
- StoryModeAccountComponent.BaseAccountExtensionComponent — DECLARES_PROPERTY → StoryModeAccountComponent.BaseAccountExtensionComponent.account (Runtime property descriptor)
- StoryModeAccountComponent.BaseAccountExtensionComponent — DECLARES_PROPERTY → StoryModeAccountComponent.BaseAccountExtensionComponent.base (Runtime property descriptor)
- StoryModeAccountComponent.BaseAccountExtensionComponent — INHERITS → BigWorld.StaticScriptComponent (Runtime class __bases__)
- StoryModeAccountComponent.IStoryModeController — DECLARES_METHOD → StoryModeAccountComponent.IStoryModeController.awardShown (Runtime class dictionary)
- StoryModeAccountComponent.IStoryModeController — DECLARES_METHOD → StoryModeAccountComponent.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- StoryModeAccountComponent.IStoryModeController — DECLARES_METHOD → StoryModeAccountComponent.IStoryModeController.exitQueue (Runtime class dictionary)
- StoryModeAccountComponent.IStoryModeController — DECLARES_METHOD → StoryModeAccountComponent.IStoryModeController.filterMissions (Runtime class dictionary)
- StoryModeAccountComponent.IStoryModeController — DECLARES_METHOD → StoryModeAccountComponent.IStoryModeController.getFirstMission (Runtime class dictionary)
- StoryModeAccountComponent.IStoryModeController — DECLARES_METHOD → StoryModeAccountComponent.IStoryModeController.getNextMission (Runtime class dictionary)
- StoryModeAccountComponent.IStoryModeController — DECLARES_METHOD → StoryModeAccountComponent.IStoryModeController.goToBattle (Runtime class dictionary)
- StoryModeAccountComponent.IStoryModeController — DECLARES_METHOD → StoryModeAccountComponent.IStoryModeController.goToHangar (Runtime class dictionary)
- StoryModeAccountComponent.IStoryModeController — DECLARES_METHOD → StoryModeAccountComponent.IStoryModeController.goToQueue (Runtime class dictionary)
- StoryModeAccountComponent.IStoryModeController — DECLARES_METHOD → StoryModeAccountComponent.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- StoryModeAccountComponent.IStoryModeController — DECLARES_METHOD → StoryModeAccountComponent.IStoryModeController.isEnabled (Runtime class dictionary)
- StoryModeAccountComponent.IStoryModeController — DECLARES_METHOD → StoryModeAccountComponent.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- StoryModeAccountComponent.IStoryModeController — DECLARES_METHOD → StoryModeAccountComponent.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- StoryModeAccountComponent.IStoryModeController — DECLARES_METHOD → StoryModeAccountComponent.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- StoryModeAccountComponent.IStoryModeController — DECLARES_METHOD → StoryModeAccountComponent.IStoryModeController.isInPrb (Runtime class dictionary)
- StoryModeAccountComponent.IStoryModeController — DECLARES_METHOD → StoryModeAccountComponent.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- StoryModeAccountComponent.IStoryModeController — DECLARES_METHOD → StoryModeAccountComponent.IStoryModeController.isMissionLocked (Runtime class dictionary)
- StoryModeAccountComponent.IStoryModeController — DECLARES_METHOD → StoryModeAccountComponent.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- StoryModeAccountComponent.IStoryModeController — DECLARES_METHOD → StoryModeAccountComponent.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- StoryModeAccountComponent.IStoryModeController — DECLARES_METHOD → StoryModeAccountComponent.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- StoryModeAccountComponent.IStoryModeController — DECLARES_METHOD → StoryModeAccountComponent.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- StoryModeAccountComponent.IStoryModeController — DECLARES_METHOD → StoryModeAccountComponent.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- StoryModeAccountComponent.IStoryModeController — DECLARES_METHOD → StoryModeAccountComponent.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- StoryModeAccountComponent.IStoryModeController — DECLARES_METHOD → StoryModeAccountComponent.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- StoryModeAccountComponent.IStoryModeController — DECLARES_METHOD → StoryModeAccountComponent.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- StoryModeAccountComponent.IStoryModeController — DECLARES_METHOD → StoryModeAccountComponent.IStoryModeController.quitBattle (Runtime class dictionary)
- StoryModeAccountComponent.IStoryModeController — DECLARES_METHOD → StoryModeAccountComponent.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- StoryModeAccountComponent.IStoryModeController — DECLARES_METHOD → StoryModeAccountComponent.IStoryModeController.startBattleMusic (Runtime class dictionary)
- StoryModeAccountComponent.IStoryModeController — DECLARES_METHOD → StoryModeAccountComponent.IStoryModeController.startMusic (Runtime class dictionary)
- StoryModeAccountComponent.IStoryModeController — DECLARES_METHOD → StoryModeAccountComponent.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- StoryModeAccountComponent.IStoryModeController — DECLARES_METHOD → StoryModeAccountComponent.IStoryModeController.stopMusic (Runtime class dictionary)
- StoryModeAccountComponent.IStoryModeController — DECLARES_METHOD → StoryModeAccountComponent.IStoryModeController.switchPrb (Runtime class dictionary)
- StoryModeAccountComponent.IStoryModeController — DECLARES_PROPERTY → StoryModeAccountComponent.IStoryModeController.isOnboarding (Runtime property descriptor)
- StoryModeAccountComponent.IStoryModeController — DECLARES_PROPERTY → StoryModeAccountComponent.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- StoryModeAccountComponent.IStoryModeController — DECLARES_PROPERTY → StoryModeAccountComponent.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- StoryModeAccountComponent.IStoryModeController — DECLARES_PROPERTY → StoryModeAccountComponent.IStoryModeController.missions (Runtime property descriptor)
- StoryModeAccountComponent.IStoryModeController — DECLARES_PROPERTY → StoryModeAccountComponent.IStoryModeController.needToShowAward (Runtime property descriptor)
- StoryModeAccountComponent.IStoryModeController — DECLARES_PROPERTY → StoryModeAccountComponent.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- StoryModeAccountComponent.IStoryModeController — DECLARES_PROPERTY → StoryModeAccountComponent.IStoryModeController.selectedMissionId (Runtime property descriptor)
- StoryModeAccountComponent.IStoryModeController — DECLARES_PROPERTY → StoryModeAccountComponent.IStoryModeController.settings (Runtime property descriptor)
- StoryModeAccountComponent.IStoryModeController — DECLARES_PROPERTY → StoryModeAccountComponent.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- StoryModeAccountComponent.IStoryModeController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- StoryModeAccountComponent.StoryModeAccountComponent — DECLARES_METHOD → StoryModeAccountComponent.StoryModeAccountComponent.dequeueBattle (Runtime class dictionary)
- StoryModeAccountComponent.StoryModeAccountComponent — DECLARES_METHOD → StoryModeAccountComponent.StoryModeAccountComponent.enqueueBattle (Runtime class dictionary)
- StoryModeAccountComponent.StoryModeAccountComponent — INHERITS → BaseAccountExtensionComponent.BaseAccountExtensionComponent (Runtime class __bases__)
- StoryModeAccountComponent — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- StoryModeAccountComponent — IMPORTS → AccountCommands (Runtime module namespace reference)
- StoryModeAccountComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:48Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 52 relationships.
