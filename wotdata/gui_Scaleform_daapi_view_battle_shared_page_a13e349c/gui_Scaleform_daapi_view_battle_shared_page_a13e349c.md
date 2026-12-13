# gui.Scaleform.daapi.view.battle.shared.page runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.page
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:26Z
- Symbols: 201
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.page

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BattlePageBusinessHandler", 
    "BattlePageMeta", 
    "BattleReplay", 
    "BattleSharedLayoutType", 
    "BigWorld", 
    "CROSSHAIR_VIEW_ID", 
    "ComponentsConfig", 
    "EVENT_BUS_SCOPE", 
    "EventsSubscriber", 
    "IBattleSessionProvider", 
    "IComponentsConfig", 
    "IGameplayLogic", 
    "IPrebattleHintsController", 
    "ISettingsCore", 
    "PackageBusinessHandler", 
    "PlayerEventID", 
    "SPECTATOR_MODE", 
    "SPGAim", 
    "SharedPage", 
    "VIEW_ALIAS", 
    "VIEW_COMPONENT_RULE", 
    "WindowLayer", 
    "_ALIASES", 
    "_HIT_DIRECTION_COMPONENTS_CONFIG", 
    "_HitDirectionComponentsConfig", 
    "_SHARED_COMPONENTS_CONFIG", 
    "_SharedComponentsConfig", 
    "_logger", 
    "absolute_import", 
    "aih_constants", 
    "aih_global_binding", 
    "app_settings", 
    "avatar_getter", 
    "crosshair", 
    "dependency", 
    "event_dispatcher", 
    "events", 
    "indicators", 
    "kill_cam_sound_player", 
    "logging", 
    "markers2d", 
    "typing", 
    "uniprof"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.BATTLE_CTRL_ID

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

### gui.Scaleform.daapi.view.battle.shared.page.BattlePageBusinessHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_loadPage"
  ], 
  "bases": [
    "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.BattlePageBusinessHandler._loadPage

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.BattlePageBusinessHandler"
}

### gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "as_checkDAAPIS", 
    "as_createRoleDescriptionS", 
    "as_getComponentsVisibilityS", 
    "as_isComponentVisibleS", 
    "as_onPostmortemActiveS", 
    "as_setArtyShotIndicatorFlagS", 
    "as_setComponentsVisibilityS", 
    "as_setComponentsVisibilityWithFadeS", 
    "as_setLayoutS", 
    "as_toggleCtrlPressFlagS", 
    "as_togglePiercingPanelS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_checkDAAPIS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta"
}

### gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_createRoleDescriptionS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta"
}

### gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_getComponentsVisibilityS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta"
}

### gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_isComponentVisibleS

- Kind: method
- Signature: (self, componentKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta"
}

### gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_onPostmortemActiveS

- Kind: method
- Signature: (self, isPostMortem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta"
}

### gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_setArtyShotIndicatorFlagS

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta"
}

### gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_setComponentsVisibilityS

- Kind: method
- Signature: (self, visible, hidden)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta"
}

### gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_setComponentsVisibilityWithFadeS

- Kind: method
- Signature: (self, visible, hidden)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta"
}

### gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_setLayoutS

- Kind: method
- Signature: (self, layoutId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta"
}

### gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_toggleCtrlPressFlagS

- Kind: method
- Signature: (self, isCtrlPressed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta"
}

### gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_togglePiercingPanelS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta"
}

### gui.Scaleform.daapi.view.battle.shared.page.BattleSharedLayoutType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BATTLE_PAGE", 
    "CROSSHAIR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.CROSSHAIR_VIEW_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ARCADE", 
    "POSTMORTEM", 
    "SNIPER", 
    "STRATEGIC", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ComponentsConfig__doAdd", 
    "getConfig", 
    "getViewsConfig", 
    "overrideViews"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.page.IComponentsConfig"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig._ComponentsConfig__doAdd

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig"
}

### gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig"
}

### gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig.getViewsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig"
}

### gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig.overrideViews

- Kind: method
- Signature: (self, override)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig"
}

### gui.Scaleform.daapi.view.battle.shared.page.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "addCallbackOnUnsubscribe", 
    "subscribeToContextEvent", 
    "subscribeToEvent", 
    "unsubscribeFromAllEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber.addCallbackOnUnsubscribe

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber"
}

### gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber.subscribeToContextEvent

- Kind: method
- Signature: (self, event, delegate, *contextIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber"
}

### gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber.subscribeToEvent

- Kind: method
- Signature: (self, event, delegate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber"
}

### gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber.unsubscribeFromAllEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IComponentsConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getConfig", 
    "getViewsConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.IComponentsConfig.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IComponentsConfig"
}

### gui.Scaleform.daapi.view.battle.shared.page.IComponentsConfig.getViewsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IComponentsConfig"
}

### gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "addOneshotObserver", 
    "addStateEnterBlocker", 
    "addStateExitBlocker", 
    "addStateObserver", 
    "goToLoginByDisconnectRQ", 
    "goToLoginByError", 
    "goToLoginByEvent", 
    "goToLoginByKick", 
    "goToLoginByRQ", 
    "postStateEvent", 
    "quitFromGame", 
    "removeStateObserver", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.addOneshotObserver

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.addStateEnterBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.addStateExitBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.addStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.goToLoginByDisconnectRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.goToLoginByError

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.goToLoginByEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.goToLoginByKick

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.goToLoginByRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.postStateEvent

- Kind: method
- Signature: (self, eventID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.quitFromGame

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.removeStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addControlStrategy", 
    "fini", 
    "isEnabled", 
    "isEnabledForCurrentBattleSession", 
    "onShowHintsWindowSuccess", 
    "removeControlStrategy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController.addControlStrategy

- Kind: method
- Signature: (self, arenaBonusType, strategy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController"
}

### gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController"
}

### gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController"
}

### gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController.isEnabledForCurrentBattleSession

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController"
}

### gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController.onShowHintsWindowSuccess

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController"
}

### gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController.removeControlStrategy

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_PackageBusinessHandler__counter", 
    "_PackageBusinessHandler__getContainer", 
    "_PackageBusinessHandler__loadViewHandler", 
    "_app", 
    "_appNS", 
    "_listeners", 
    "_scope", 
    "bringViewToFront", 
    "findViewByAlias", 
    "findViewByName", 
    "fini", 
    "getAppNS", 
    "getScope", 
    "init", 
    "loadView", 
    "loadViewByCtxEvent", 
    "loadViewBySharedEvent", 
    "loadViewWithDefName", 
    "loadViewWithGenName", 
    "setApp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.bringViewToFront

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.findViewByAlias

- Kind: method
- Signature: (self, layer, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.findViewByName

- Kind: method
- Signature: (self, layer, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.getAppNS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.getScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.loadView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.loadViewByCtxEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.loadViewBySharedEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.loadViewWithDefName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.loadViewWithGenName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.setApp

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.battle.shared.page.PlayerEventID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ACCOUNT_BECOME_NON_PLAYER", 
    "ACCOUNT_BECOME_PLAYER", 
    "ACCOUNT_SHOW_GUI", 
    "AVATAR_ARENA_INFO", 
    "AVATAR_ARENA_LOADED", 
    "AVATAR_ARENA_LOADING", 
    "AVATAR_BECOME_NON_PLAYER", 
    "AVATAR_BECOME_PLAYER", 
    "AVATAR_SHOW_GUI", 
    "BATTLE_START", 
    "NON_PLAYER_BECOME_PLAYER", 
    "PREBATTLE_HIGHLIGHTS_START", 
    "PREBATTLE_START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.SPECTATOR_MODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FOLLOW", 
    "FREECAM", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.SPGAim

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AIM_ENTRANCE_MODE", 
    "AUTO_CHANGE_AIM_MODE", 
    "SHOTS_RESULT_INDICATOR", 
    "SPG_SCALE_WIDGET", 
    "SPG_STRATEGIC_CAM_MODE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "_SharedPage__destroyTimersListener", 
    "_SharedPage__handleBattleLoading", 
    "_SharedPage__handleCalloutDisplayEvent", 
    "_SharedPage__handleDeathCamHiddenEvent", 
    "_SharedPage__handleDeathCamSpectatorModeEvent", 
    "_SharedPage__handleHideBtnHint", 
    "_SharedPage__handleHideCursor", 
    "_SharedPage__handleHideExternals", 
    "_SharedPage__handleLobbyEvent", 
    "_SharedPage__handleShowBtnHint", 
    "_SharedPage__handleShowCursor", 
    "_SharedPage__handleShowExternals", 
    "_SharedPage__isOptionalComponentVisible", 
    "_SharedPage__onCrosshairViewChanged", 
    "_SharedPage__onKillCamStateChanged", 
    "_SharedPage__onSettingsChanged", 
    "_SharedPage__onSettingsReady", 
    "_SharedPage__prebattleHints", 
    "_SharedPage__setArtyShotIndicatorFlag", 
    "_SharedPage__settingsCore", 
    "_SharedPage__toggleDebugPiercingPanel", 
    "_addDefaultHitDirectionController", 
    "_canShowPostmortemTips", 
    "_changeCtrlMode", 
    "_dispose", 
    "_handleGUIToggled", 
    "_handleHelpEvent", 
    "_handleRadialMenuCmd", 
    "_handleToggleFullStats", 
    "_handleToggleFullStatsPersonalReserves", 
    "_handleToggleFullStatsQuestProgress", 
    "_hasBattleMessenger", 
    "_onAvatarCtrlModeChanged", 
    "_onBattleLoadingFinish", 
    "_onBattleLoadingStart", 
    "_onDestroyTimerFinish", 
    "_onDestroyTimerStart", 
    "_onKillCamCtrlModeActivated", 
    "_onKillCamSimulationFinish", 
    "_onKillCamSimulationStart", 
    "_onPostMortemReload", 
    "_onPostMortemSwitched", 
    "_onRegisterFlashComponent", 
    "_onRespawnBaseMoving", 
    "_onUnregisterFlashComponent", 
    "_populate", 
    "_processCallout", 
    "_processHint", 
    "_reloadPostmortem", 
    "_setComponentsVisibility", 
    "_setComponentsVisibilityWithFade", 
    "_setupLayout", 
    "_startBattleSession", 
    "_stopBattleSession", 
    "_switchToPostmortem", 
    "_toggleGuiVisible", 
    "gameplay", 
    "hideEverythingButTimer", 
    "isGuiVisible", 
    "reload", 
    "restoreFromPrebattleHighlights", 
    "sessionProvider", 
    "setComponentsVisibilityWithFade"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BattlePageMeta.BattlePageMeta"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__destroyTimersListener

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleBattleLoading

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleCalloutDisplayEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleDeathCamHiddenEvent

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleDeathCamSpectatorModeEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleHideBtnHint

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleHideCursor

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleHideExternals

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleLobbyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleShowBtnHint

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleShowCursor

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleShowExternals

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__isOptionalComponentVisible

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__onCrosshairViewChanged

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__onKillCamStateChanged

- Kind: method
- Signature: (self, state, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__onSettingsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__setArtyShotIndicatorFlag

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__toggleDebugPiercingPanel

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._addDefaultHitDirectionController

- Kind: method
- Signature: (self, components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._canShowPostmortemTips

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._changeCtrlMode

- Kind: method
- Signature: (self, ctrlMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._dispose

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._handleGUIToggled

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._handleHelpEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._handleRadialMenuCmd

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._handleToggleFullStats

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._handleToggleFullStatsPersonalReserves

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._handleToggleFullStatsQuestProgress

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._hasBattleMessenger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onAvatarCtrlModeChanged

- Kind: method
- Signature: (self, ctrlMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onBattleLoadingFinish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onBattleLoadingStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onDestroyTimerFinish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onDestroyTimerStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onKillCamCtrlModeActivated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onKillCamSimulationFinish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onKillCamSimulationStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onPostMortemReload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onRespawnBaseMoving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._populate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._processCallout

- Kind: method
- Signature: (self, needShow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._processHint

- Kind: method
- Signature: (self, needShow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._reloadPostmortem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._setComponentsVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._setComponentsVisibilityWithFade

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._setupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._startBattleSession

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._stopBattleSession

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._switchToPostmortem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._toggleGuiVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage.hideEverythingButTimer

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage.isGuiVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage.restoreFromPrebattleHighlights

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage.setComponentsVisibilityWithFade

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.VIEW_COMPONENT_RULE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "NONE", 
    "PROXY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page._ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 133, 
  "attribute_names": [
    "ACCURACY_DECORATIVE_CROSSHAIR", 
    "AUTORELOADER_SURGE_WIDGET", 
    "AUXILIARY_ROCKET_LAUNCHER_WIDGET", 
    "BATTLE_DAMAGE_LOG_PANEL", 
    "BATTLE_END_WARNING_PANEL", 
    "BATTLE_HINT", 
    "BATTLE_LEVEL_PANEL", 
    "BATTLE_LOADING", 
    "BATTLE_MESSENGER", 
    "BATTLE_NOTIFIER", 
    "BATTLE_ROYALE_WINNER_CONGRATS", 
    "BATTLE_STATISTIC_DATA_CONTROLLER", 
    "BATTLE_TEAM_PANEL", 
    "BATTLE_TIMER", 
    "BATTLE_VEHICLE_CONFIGURATOR", 
    "BATTLE_VEH_MODULES_CONFIGURATOR_CMP", 
    "BR_PLAYER_STATS_IN_BATTLE", 
    "BR_RESPAWN_MESSAGE_PANEL", 
    "BR_SELECT_RESPAWN", 
    "BR_SHAMROCK_COLLECT", 
    "BR_SHAMROCK_CONTROLLER", 
    "BR_SHAMROCK_SIDEBAR", 
    "BR_TIMERS_PANEL", 
    "BUSTLE_FEED_WIDGET", 
    "CALLOUT_PANEL", 
    "CHARGEABLE_BURST_WIDGET", 
    "CHARGE_SHOT_WIDGET", 
    "COMP7_BANS_PROGRESS_WIDGET", 
    "COMP7_BANS_WIDGET", 
    "COMP7_SIXTH_SENSE_INDICATOR", 
    "COMP7_TANK_CAROUSEL", 
    "COMP7_TANK_CAROUSEL_FILTER_POPOVER", 
    "CONCENTRATION_DECORATIVE_CROSSHAIR", 
    "CONCENTRATION_WIDGET", 
    "CONSUMABLES_PANEL", 
    "CORRODING_SHOT_INDICATOR", 
    "CROSSHAIR_PANEL", 
    "DAMAGE_INDICATOR", 
    "DAMAGE_INFO_PANEL", 
    "DAMAGE_PANEL", 
    "DEATH_CAM_HUD", 
    "DEBUG_PANEL", 
    "DECORATIVE_CROSSHAIR_PANEL", 
    "DUAL_GUN_PANEL", 
    "EVENT_BUFFS_PANEL", 
    "EVENT_DESTROY_TIMERS_PANEL", 
    "EVENT_OBJECTIVES", 
    "EVENT_POINT_COUNTER", 
    "EVENT_POSTMORTEM_PANEL", 
    "EVENT_STATS", 
    "EVENT_TIMER", 
    "FLAG_NOTIFICATION", 
    "FRAG_CORRELATION_BAR", 
    "FRAG_PANEL", 
    "FULLSCREEN_MAP", 
    "FULL_STATS", 
    "FURY_DECORATIVE_CROSSHAIR", 
    "GAME_MESSAGES_PANEL", 
    "GRINCH_HUD", 
    "HELP_DETAILED", 
    "HINT_PANEL", 
    "HIT_DIRECTION", 
    "KILL_CAM_SOUND_PLAYER", 
    "LOW_CHARGE_SHOT_WIDGET", 
    "MAPS_TRAINING_GOALS", 
    "MAP_INFO_TIP", 
    "MARKERS_2D", 
    "MINIMAP", 
    "NEWBIE_HINT", 
    "OVERHEAT_DECORATIVE_CROSSHAIR", 
    "PENETRATION_PANEL", 
    "PERSONAL_RESERVES_TAB", 
    "PIERCING_DEBUG_PANEL", 
    "PILLBOX_SIEGE_DECORATIVE_CROSSHAIR", 
    "PILLBOX_SIEGE_WIDGET", 
    "PLAYERS_PANEL", 
    "PLAYERS_PANEL_EVENT", 
    "PLAYER_MESSAGES", 
    "POINT_OF_INTEREST_NOTIFICATIONS_PANEL", 
    "POSTMORTEM_INFO_PAGE", 
    "POSTMORTEM_PANEL", 
    "POWER_WIDGET", 
    "PREBATTLE_AMMUNITION_PANEL", 
    "PREBATTLE_TIMER", 
    "PREDICTION_INDICATOR", 
    "PROPELLANT_GUN_WIDGET", 
    "PVE_PLAYER_LIVES", 
    "PVE_PRIMARY_OBJECTIVE", 
    "PVE_PROGRESS_COUNTER", 
    "PVE_SECONDARY_OBJECTIVES", 
    "QUEST_PROGRESS_TOP_VIEW", 
    "RADAR_BUTTON", 
    "RADIAL_MENU", 
    "RECHARGEABLE_NITRO_WIDGET", 
    "REPAIR_POINT_TIMER", 
    "REPORT_BUG", 
    "RIBBONS_PANEL", 
    "ROCKET_ACCELERATOR_INDICATOR", 
    "ROLE_DESCRIPTION", 
    "SHELL_CALIBRATION_WIDGET", 
    "SHELL_PARAMS_SWITCHER_WIDGET", 
    "SIEGE_MODE_INDICATOR", 
    "SIGHT_POINTER_SPOTTED_INDICATOR", 
    "SIGHT_POINTER_UNDER_SCANNING_INDICATOR", 
    "SIGHT_POINTER_WIDGET", 
    "SITUATION_INDICATORS", 
    "SIXTH_SENSE", 
    "SPECTATOR_VIEW", 
    "SPEC_BOOST_MODE_WIDGET", 
    "STAGED_JET_BOOSTERS_WIDGET", 
    "STANCE_DANCE_WIDGET_FIGHT", 
    "STANCE_DANCE_WIDGET_TURBO", 
    "STATIONARY_RELOAD_WIDGET", 
    "STATUS_NOTIFICATIONS_PANEL", 
    "SUPPORT_WEAPON", 
    "TAB_CONTENT", 
    "TARGET_DESIGNATOR_UNSPOTTED_MARKER", 
    "TARGET_DESIGNATOR_WIDGET", 
    "TEAM_BASES_PANEL", 
    "TEMPERATURE_GUN_HEAT_ZONES_WIDGET", 
    "TEMPERATURE_GUN_OVERHEAT_DECORATIVE_CROSSHAIR", 
    "TEMPERATURE_GUN_OVERHEAT_WIDGET", 
    "TIMERS_PANEL", 
    "UPGRADE_PANEL", 
    "VEHICLE_ERROR_MESSAGES", 
    "VEHICLE_MECHANICS_PANELS", 
    "VEHICLE_MESSAGES", 
    "WHEELED_DASH_WIDGET", 
    "WIDGETS_PANEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page._HIT_DIRECTION_COMPONENTS_CONFIG

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ComponentsConfig__config", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "_ComponentsConfig__viewsConfig", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "gui.Scaleform.daapi.view.battle.shared.page._HitDirectionComponentsConfig"
}

### gui.Scaleform.daapi.view.battle.shared.page._HitDirectionComponentsConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page._SHARED_COMPONENTS_CONFIG

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ComponentsConfig__config", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "_ComponentsConfig__viewsConfig", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "gui.Scaleform.daapi.view.battle.shared.page._SharedComponentsConfig"
}

### gui.Scaleform.daapi.view.battle.shared.page._SharedComponentsConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.battle.shared.page.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.BattlePageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.BattlePageBusinessHandler._loadPage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.BattlePageBusinessHandler — INHERITS → gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_checkDAAPIS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_createRoleDescriptionS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_getComponentsVisibilityS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_isComponentVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_onPostmortemActiveS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_setArtyShotIndicatorFlagS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_setComponentsVisibilityS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_setComponentsVisibilityWithFadeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_setLayoutS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_toggleCtrlPressFlagS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_togglePiercingPanelS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.BattleSharedLayoutType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.CROSSHAIR_VIEW_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig._ComponentsConfig__doAdd (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig.getConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig.getViewsConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig.overrideViews (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig — INHERITS → gui.Scaleform.daapi.view.battle.shared.page.IComponentsConfig (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber.addCallbackOnUnsubscribe (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber.subscribeToContextEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber.subscribeToEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber.unsubscribeFromAllEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.IComponentsConfig — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IComponentsConfig.getConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IComponentsConfig — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IComponentsConfig.getViewsConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IComponentsConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.addStateObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.postStateEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.quitFromGame (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.tick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController.addControlStrategy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController.isEnabledForCurrentBattleSession (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController.onShowHintsWindowSuccess (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController.removeControlStrategy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.getScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.loadView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.setApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.PlayerEventID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.SPECTATOR_MODE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.SPGAim — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__destroyTimersListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleBattleLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleCalloutDisplayEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleDeathCamHiddenEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleDeathCamSpectatorModeEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleHideBtnHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleHideCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleHideExternals (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleLobbyEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleShowBtnHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleShowCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleShowExternals (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__isOptionalComponentVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__onKillCamStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__onSettingsReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__setArtyShotIndicatorFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__toggleDebugPiercingPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._addDefaultHitDirectionController (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._canShowPostmortemTips (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._changeCtrlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._handleGUIToggled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._handleHelpEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._handleRadialMenuCmd (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._handleToggleFullStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._handleToggleFullStatsPersonalReserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._handleToggleFullStatsQuestProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._hasBattleMessenger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onAvatarCtrlModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onBattleLoadingFinish (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onBattleLoadingStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onDestroyTimerFinish (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onDestroyTimerStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onKillCamCtrlModeActivated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onKillCamSimulationFinish (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onKillCamSimulationStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onPostMortemReload (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onPostMortemSwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onRespawnBaseMoving (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onUnregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._processCallout (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._processHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._reloadPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._setComponentsVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._setComponentsVisibilityWithFade (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._setupLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._startBattleSession (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._stopBattleSession (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage._toggleGuiVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage.hideEverythingButTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage.isGuiVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage.reload (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage.restoreFromPrebattleHighlights (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.page.SharedPage.setComponentsVisibilityWithFade (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage — INHERITS → gui.Scaleform.daapi.view.meta.BattlePageMeta.BattlePageMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.VIEW_COMPONENT_RULE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page._ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page._HitDirectionComponentsConfig — INHERITS → gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page._SharedComponentsConfig — INHERITS → gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.page — EXPOSES_RUNTIME_INSTANCE → gui.Scaleform.daapi.view.battle.shared.page._HitDirectionComponentsConfig (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.page — EXPOSES_RUNTIME_INSTANCE → gui.Scaleform.daapi.view.battle.shared.page._SharedComponentsConfig (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.page — IMPORTS → AvatarInputHandler.aih_global_binding (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.page — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.page — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.page — IMPORTS → aih_constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.page — IMPORTS → gui.Scaleform.daapi.view.battle.shared.crosshair (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.page — IMPORTS → gui.Scaleform.daapi.view.battle.shared.indicators (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.page — IMPORTS → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.page — IMPORTS → gui.Scaleform.daapi.view.battle.shared.markers2d (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.page — IMPORTS → gui.app_loader.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.page — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.page — IMPORTS → gui.battle_control.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.page — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.page — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.page — IMPORTS → helpers.uniprof (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.page — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.page — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:26Z | runtime_introspection | Read-only REPL inventory: 201 symbols and 216 relationships.
