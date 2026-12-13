# FLAccountComponent runtime API

- Module: FLAccountComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:15Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### FLAccountComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "AccountCommands", 
    "BaseAccountExtensionComponent", 
    "FLAccountComponent", 
    "LOG_DEBUG_DEV", 
    "QUEUE_TYPE", 
    "absolute_import", 
    "events", 
    "frontline_account_commands", 
    "skipResponse"
  ]
}

### FLAccountComponent.BaseAccountExtensionComponent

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

### FLAccountComponent.BaseAccountExtensionComponent.account

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAccountComponent.BaseAccountExtensionComponent"
}

### FLAccountComponent.BaseAccountExtensionComponent.base

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAccountComponent.BaseAccountExtensionComponent"
}

### FLAccountComponent.BaseAccountExtensionComponent.instance

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAccountComponent.BaseAccountExtensionComponent"
}

### FLAccountComponent.FLAccountComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "addFamePoints", 
    "createDevEpicPrebattle", 
    "createEpicTrainingPrebattle", 
    "dequeueEpic", 
    "enqueueEpic", 
    "flGameModeSetup", 
    "forceEpicDevStart", 
    "increaseAbility", 
    "resetEpicMetaGame", 
    "resetScreenShown", 
    "setSelectedAbilities", 
    "showFrontlineSysMessage", 
    "unlockFrontlineReserves"
  ], 
  "bases": [
    "BaseAccountExtensionComponent.BaseAccountExtensionComponent"
  ]
}

### FLAccountComponent.FLAccountComponent.addFamePoints

- Kind: method
- Signature: (self, famePoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAccountComponent.FLAccountComponent"
}

### FLAccountComponent.FLAccountComponent.createDevEpicPrebattle

- Kind: method
- Signature: (self, arenaTypeID, roundLength, isOpened, comment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAccountComponent.FLAccountComponent"
}

### FLAccountComponent.FLAccountComponent.createEpicTrainingPrebattle

- Kind: method
- Signature: (self, arenaTypeID, roundLength, isOpened, comment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAccountComponent.FLAccountComponent"
}

### FLAccountComponent.FLAccountComponent.dequeueEpic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAccountComponent.FLAccountComponent"
}

### FLAccountComponent.FLAccountComponent.enqueueEpic

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAccountComponent.FLAccountComponent"
}

### FLAccountComponent.FLAccountComponent.flGameModeSetup

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAccountComponent.FLAccountComponent"
}

### FLAccountComponent.FLAccountComponent.forceEpicDevStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAccountComponent.FLAccountComponent"
}

### FLAccountComponent.FLAccountComponent.increaseAbility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAccountComponent.FLAccountComponent"
}

### FLAccountComponent.FLAccountComponent.resetEpicMetaGame

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAccountComponent.FLAccountComponent"
}

### FLAccountComponent.FLAccountComponent.resetScreenShown

- Kind: method
- Signature: (self, screenName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAccountComponent.FLAccountComponent"
}

### FLAccountComponent.FLAccountComponent.setSelectedAbilities

- Kind: method
- Signature: (self, listOfAbilities, vehicleCD, callback, isForVehsClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAccountComponent.FLAccountComponent"
}

### FLAccountComponent.FLAccountComponent.showFrontlineSysMessage

- Kind: method
- Signature: (self, msgID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAccountComponent.FLAccountComponent"
}

### FLAccountComponent.FLAccountComponent.unlockFrontlineReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAccountComponent.FLAccountComponent"
}

### FLAccountComponent.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### FLAccountComponent.QUEUE_TYPE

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

### FLAccountComponent.events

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

### FLAccountComponent.skipResponse

- Kind: function
- Signature: (resultID, errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- FLAccountComponent.BaseAccountExtensionComponent — DECLARES_METHOD → FLAccountComponent.BaseAccountExtensionComponent.instance (Runtime class dictionary)
- FLAccountComponent.BaseAccountExtensionComponent — DECLARES_PROPERTY → FLAccountComponent.BaseAccountExtensionComponent.account (Runtime property descriptor)
- FLAccountComponent.BaseAccountExtensionComponent — DECLARES_PROPERTY → FLAccountComponent.BaseAccountExtensionComponent.base (Runtime property descriptor)
- FLAccountComponent.BaseAccountExtensionComponent — INHERITS → BigWorld.StaticScriptComponent (Runtime class __bases__)
- FLAccountComponent.FLAccountComponent — DECLARES_METHOD → FLAccountComponent.FLAccountComponent.addFamePoints (Runtime class dictionary)
- FLAccountComponent.FLAccountComponent — DECLARES_METHOD → FLAccountComponent.FLAccountComponent.createDevEpicPrebattle (Runtime class dictionary)
- FLAccountComponent.FLAccountComponent — DECLARES_METHOD → FLAccountComponent.FLAccountComponent.createEpicTrainingPrebattle (Runtime class dictionary)
- FLAccountComponent.FLAccountComponent — DECLARES_METHOD → FLAccountComponent.FLAccountComponent.dequeueEpic (Runtime class dictionary)
- FLAccountComponent.FLAccountComponent — DECLARES_METHOD → FLAccountComponent.FLAccountComponent.enqueueEpic (Runtime class dictionary)
- FLAccountComponent.FLAccountComponent — DECLARES_METHOD → FLAccountComponent.FLAccountComponent.flGameModeSetup (Runtime class dictionary)
- FLAccountComponent.FLAccountComponent — DECLARES_METHOD → FLAccountComponent.FLAccountComponent.forceEpicDevStart (Runtime class dictionary)
- FLAccountComponent.FLAccountComponent — DECLARES_METHOD → FLAccountComponent.FLAccountComponent.increaseAbility (Runtime class dictionary)
- FLAccountComponent.FLAccountComponent — DECLARES_METHOD → FLAccountComponent.FLAccountComponent.resetEpicMetaGame (Runtime class dictionary)
- FLAccountComponent.FLAccountComponent — DECLARES_METHOD → FLAccountComponent.FLAccountComponent.resetScreenShown (Runtime class dictionary)
- FLAccountComponent.FLAccountComponent — DECLARES_METHOD → FLAccountComponent.FLAccountComponent.setSelectedAbilities (Runtime class dictionary)
- FLAccountComponent.FLAccountComponent — DECLARES_METHOD → FLAccountComponent.FLAccountComponent.showFrontlineSysMessage (Runtime class dictionary)
- FLAccountComponent.FLAccountComponent — DECLARES_METHOD → FLAccountComponent.FLAccountComponent.unlockFrontlineReserves (Runtime class dictionary)
- FLAccountComponent.FLAccountComponent — INHERITS → BaseAccountExtensionComponent.BaseAccountExtensionComponent (Runtime class __bases__)
- FLAccountComponent — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- FLAccountComponent — IMPORTS → AccountCommands (Runtime module namespace reference)
- FLAccountComponent — IMPORTS → frontline_common.frontline_account_commands (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:29Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 21 relationships.
