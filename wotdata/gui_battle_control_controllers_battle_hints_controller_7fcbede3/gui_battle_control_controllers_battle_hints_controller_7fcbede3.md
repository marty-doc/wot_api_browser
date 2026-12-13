# gui.battle_control.controllers.battle_hints.controller runtime API

- Module: gui.battle_control.controllers.battle_hints.controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:12Z
- Symbols: 57
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.battle_hints.controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BattleHintComponent", 
    "BattleHintsController", 
    "BattleHintsHistory", 
    "BattleHintsQueuesMgr", 
    "BattleReplay", 
    "Dict", 
    "LOG_DEBUG", 
    "Optional", 
    "SequenceIDGenerator", 
    "Tuple", 
    "Union", 
    "ViewComponentsController", 
    "_logger", 
    "absolute_import", 
    "battleHintsModelsMgr", 
    "condition", 
    "findFirst", 
    "g_playerEvents", 
    "getLogger", 
    "replay", 
    "sys", 
    "typing", 
    "weakref"
  ]
}

### gui.battle_control.controllers.battle_hints.controller.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 80, 
  "attribute_names": [
    "AIMING_SOUNDS_CTRL", 
    "AMMO", 
    "ANONYMIZER_FAKES", 
    "APPEARANCE_CACHE_CTRL", 
    "AREA_MARKER", 
    "ARENA_BORDER", 
    "ARENA_LOAD_PROGRESS", 
    "ARENA_PERIOD", 
    "ARMOR_FLASHLIGHT", 
    "AUTO_SHOOT_CTRL", 
    "AVATAR_PRIVATE_STATS", 
    "BATTLE_FIELD_CTRL", 
    "BATTLE_HINTS", 
    "BATTLE_NOTIFIER", 
    "BATTLE_SPAM_CTRL", 
    "BR_VOIP_CTRL", 
    "CALLOUT", 
    "CHAT_COMMANDS", 
    "COMMENDATIONS_MESSAGES_CTRL", 
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "CROSSHAIR", 
    "DEATHZONES", 
    "DEATH_SCREEN_CTRL", 
    "DEBUG", 
    "DOG_TAGS", 
    "DRR_SCALE", 
    "DYN_SQUADS", 
    "EPIC_MISSIONS", 
    "EQUIPMENTS", 
    "FEEDBACK", 
    "FLAG_NOTS", 
    "GAME_MESSAGES_PANEL", 
    "GAME_NOTIFICATIONS", 
    "GAME_RESTRICTIONS_MESSAGES", 
    "GUI", 
    "HIT_DIRECTION", 
    "INGAME_HELP_CTRL", 
    "KILL_CAM_CTRL", 
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "MAPS", 
    "MAP_ZONES_CONTROLLER", 
    "MESSAGES", 
    "MOD", 
    "OBSERVED_VEHICLE_STATE", 
    "OPTIONAL_DEVICES", 
    "OVERRIDE_SETTINGS", 
    "PERKS", 
    "PERSONAL_DEATH_ZONES_GUI_CTRL", 
    "PERSONAL_EFFICIENCY", 
    "PLAYER_GAME_MODE_DATA", 
    "POINTS_OF_INTEREST_CTRL", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_SETUPS_CTRL", 
    "PREBATTLE_SETUP_CTRL", 
    "PREFAB_EFFECTS_AVAILABILITY_CTRL", 
    "PROGRESSION_CTRL", 
    "PROGRESS_TIMER", 
    "QUEST_PROGRESS", 
    "RADAR_CTRL", 
    "REPAIR", 
    "RESPAWN", 
    "SHOTS_RESULT_SOUND", 
    "SOUND_PLAYERS_CTRL", 
    "SPAWN_CTRL", 
    "SPECTATOR", 
    "SPOTTING_INDICATORS_CTRL", 
    "TEAM_BASES", 
    "TEAM_HEALTH_BAR", 
    "VEHICLES_COUNT_CTRL", 
    "VEHICLES_TRACKING_CTRL", 
    "VEHICLE_PASSENGER_CTRL", 
    "VIEW_POINTS", 
    "VSE_HUD_SETTINGS_CTRL", 
    "W2GT_CTRL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BattleHintComponent__sessionProvider", 
    "_cancelFadeOut", 
    "_hideHint", 
    "_showHint", 
    "cancelFadeOut", 
    "getBattleHintsQueueParams", 
    "hideHint", 
    "onFadeOutFinished", 
    "showHint"
  ], 
  "bases": [
    "gui.battle_control.controllers.battle_hints.component.IBattleHintView"
  ]
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintComponent._cancelFadeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintComponent"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintComponent._hideHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintComponent"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintComponent._showHint

- Kind: method
- Signature: (self, model, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintComponent"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintComponent.cancelFadeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintComponent"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintComponent.getBattleHintsQueueParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintComponent"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintComponent.hideHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintComponent"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintComponent.onFadeOutFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintComponent"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintComponent.showHint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintComponent"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_closeOnRoundFinished", 
    "_components", 
    "_findComponent", 
    "_getModel", 
    "_history", 
    "_maxPriorityOffset", 
    "_modelsMgr", 
    "_onRoundFinished", 
    "_prepare", 
    "_queuesMgr", 
    "_replayController", 
    "_started", 
    "_stop", 
    "checkHintInQueue", 
    "clearViewComponents", 
    "getComponent", 
    "getControllerID", 
    "hideHint", 
    "ifStarted", 
    "onFadeOutFinished", 
    "removeHint", 
    "showHint", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintsController._findComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintsController"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintsController._getModel

- Kind: method
- Signature: (self, hintName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintsController"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintsController._onRoundFinished

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintsController"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintsController._prepare

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintsController"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintsController._stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintsController"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintsController.checkHintInQueue

- Kind: method
- Signature: (self, hintName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintsController"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintsController.clearViewComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintsController"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintsController.getComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintsController"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintsController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintsController"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintsController.hideHint

- Kind: method
- Signature: (self, hintName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintsController"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintsController.ifStarted

- Kind: method
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintsController"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintsController.onFadeOutFinished

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintsController"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintsController.removeHint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintsController"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintsController.showHint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintsController"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintsController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintsController"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintsController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintsController"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintsHistory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_enabled", 
    "_history", 
    "_load", 
    "_update", 
    "destroy", 
    "getLastDisplayTime", 
    "getPerBattleCount", 
    "getTotalDisplayCount", 
    "ifEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintsHistory._load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintsHistory"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintsHistory._update

- Kind: method
- Signature: (self, battleHint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintsHistory"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintsHistory.destroy

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintsHistory"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintsHistory.getLastDisplayTime

- Kind: method
- Signature: (self, uniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintsHistory"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintsHistory.getPerBattleCount

- Kind: method
- Signature: (self, uniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintsHistory"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintsHistory.getTotalDisplayCount

- Kind: method
- Signature: (self, uniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintsHistory"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintsHistory.ifEnabled

- Kind: method
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintsHistory"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintsQueuesMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_enabled", 
    "_queues", 
    "destroy", 
    "get", 
    "ifEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintsQueuesMgr.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintsQueuesMgr"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintsQueuesMgr.get

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintsQueuesMgr"
}

### gui.battle_control.controllers.battle_hints.controller.BattleHintsQueuesMgr.ifEnabled

- Kind: method
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.BattleHintsQueuesMgr"
}

### gui.battle_control.controllers.battle_hints.controller.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### gui.battle_control.controllers.battle_hints.controller.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.controllers.battle_hints.controller.SequenceIDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.battle_hints.controller.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.SequenceIDGenerator"
}

### gui.battle_control.controllers.battle_hints.controller.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.SequenceIDGenerator"
}

### gui.battle_control.controllers.battle_hints.controller.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.SequenceIDGenerator"
}

### gui.battle_control.controllers.battle_hints.controller.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.SequenceIDGenerator"
}

### gui.battle_control.controllers.battle_hints.controller.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.SequenceIDGenerator"
}

### gui.battle_control.controllers.battle_hints.controller.Tuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_control.controllers.battle_hints.controller.ViewComponentsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_viewComponents", 
    "clearViewComponents", 
    "setViewComponents"
  ], 
  "bases": [
    "gui.battle_control.view_components.IViewComponentsController"
  ]
}

### gui.battle_control.controllers.battle_hints.controller.ViewComponentsController.clearViewComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.ViewComponentsController"
}

### gui.battle_control.controllers.battle_hints.controller.ViewComponentsController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.controller.ViewComponentsController"
}

### gui.battle_control.controllers.battle_hints.controller._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.battle_control.controllers.battle_hints.controller.condition

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.controllers.battle_hints.controller.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.controllers.battle_hints.controller.g_playerEvents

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

### gui.battle_control.controllers.battle_hints.controller.getLogger

- Kind: function
- Signature: (*names)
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

- gui.battle_control.controllers.battle_hints.controller.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.battle_hints.controller.BattleHintComponent — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintComponent._cancelFadeOut (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintComponent — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintComponent._hideHint (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintComponent — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintComponent._showHint (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintComponent — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintComponent.cancelFadeOut (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintComponent — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintComponent.getBattleHintsQueueParams (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintComponent — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintComponent.hideHint (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintComponent — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintComponent.onFadeOutFinished (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintComponent — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintComponent.showHint (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintComponent — INHERITS → gui.battle_control.controllers.battle_hints.component.IBattleHintView (Runtime class __bases__)
- gui.battle_control.controllers.battle_hints.controller.BattleHintsController — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintsController._findComponent (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintsController — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintsController._getModel (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintsController — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintsController._onRoundFinished (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintsController — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintsController._prepare (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintsController — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintsController._stop (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintsController — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintsController.checkHintInQueue (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintsController — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintsController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintsController — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintsController.getComponent (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintsController — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintsController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintsController — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintsController.hideHint (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintsController — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintsController.ifStarted (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintsController — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintsController.onFadeOutFinished (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintsController — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintsController.removeHint (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintsController — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintsController.showHint (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintsController — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintsController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintsController — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintsController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintsController — INHERITS → gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.battle_hints.controller.BattleHintsHistory — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintsHistory._load (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintsHistory — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintsHistory._update (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintsHistory — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintsHistory.destroy (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintsHistory — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintsHistory.getLastDisplayTime (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintsHistory — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintsHistory.getPerBattleCount (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintsHistory — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintsHistory.getTotalDisplayCount (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintsHistory — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintsHistory.ifEnabled (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintsHistory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.battle_hints.controller.BattleHintsQueuesMgr — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintsQueuesMgr.destroy (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintsQueuesMgr — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintsQueuesMgr.get (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintsQueuesMgr — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.BattleHintsQueuesMgr.ifEnabled (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.BattleHintsQueuesMgr — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.battle_hints.controller.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.battle_control.controllers.battle_hints.controller.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- gui.battle_control.controllers.battle_hints.controller.SequenceIDGenerator — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.SequenceIDGenerator — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.SequenceIDGenerator.max (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.SequenceIDGenerator — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.SequenceIDGenerator.next (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.SequenceIDGenerator — DECLARES_PROPERTY → gui.battle_control.controllers.battle_hints.controller.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.battle_control.controllers.battle_hints.controller.SequenceIDGenerator — DECLARES_PROPERTY → gui.battle_control.controllers.battle_hints.controller.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.battle_control.controllers.battle_hints.controller.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.battle_hints.controller.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_control.controllers.battle_hints.controller.ViewComponentsController — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.ViewComponentsController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.ViewComponentsController — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.controller.ViewComponentsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.controller.ViewComponentsController — INHERITS → gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.battle_hints.controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.battle_hints.controller — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.battle_control.controllers.battle_hints.controller — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.battle_control.controllers.battle_hints.controller — IMPORTS → gui.battle_control.controllers.battle_hints.replay (Runtime module namespace reference)
- gui.battle_control.controllers.battle_hints.controller — IMPORTS → hints.battle.manager (Runtime module namespace reference)
- gui.battle_control.controllers.battle_hints.controller — IMPORTS → sys (Runtime module namespace reference)
- gui.battle_control.controllers.battle_hints.controller — IMPORTS → typing (Runtime module namespace reference)
- gui.battle_control.controllers.battle_hints.controller — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:03Z | runtime_introspection | Read-only REPL inventory: 57 symbols and 59 relationships.
