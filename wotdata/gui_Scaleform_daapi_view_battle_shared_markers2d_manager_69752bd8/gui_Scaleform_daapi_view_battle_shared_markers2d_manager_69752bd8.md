# gui.Scaleform.daapi.view.battle.shared.markers2d.manager runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.markers2d.manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:23Z
- Symbols: 205
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "BATTLE_VIEW_ALIASES", 
    "BattleReplay", 
    "CallbackDelayer", 
    "CommonMarkerType", 
    "DEPTH_OF_VehicleMarker", 
    "EVENT_BUS_SCOPE", 
    "ExternalFlashComponent", 
    "ExternalFlashSettings", 
    "GUI", 
    "GUI_SETTINGS", 
    "IBattleCommunicationsSettings", 
    "IBattleSessionProvider", 
    "IGameplayLogic", 
    "INVALID_MARKER_ID", 
    "INVALID_MARKER_SUBTYPE", 
    "InputKeyMode", 
    "KillCamMarkersManager", 
    "MapZonesPlugin", 
    "MarkerPlugin", 
    "MarkerType", 
    "MarkersManager", 
    "MarkersManagerEvent", 
    "PluginsCollection", 
    "R", 
    "ROOT_SWF_CONSTANTS", 
    "SoftException", 
    "VehicleMarkersManagerMeta", 
    "_STICKY_MARKER_RADIUS_SCALE", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "isPlayerAvatar", 
    "logging", 
    "plugins", 
    "vehicle_plugins", 
    "weakref"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.BATTLE_VIEW_ALIASES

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CommonMarkerType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "BASE", 
    "FRONTLINE_BASE", 
    "FRONTLINE_HEADQUARTER", 
    "FRONTLINE_WARNING", 
    "FRONTLINE_WAYPOINT", 
    "LOCATION", 
    "NORMAL", 
    "TARGET_POINT", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.DEPTH_OF_VehicleMarker

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_ExternalFlashComponent__invokeUnregisterEvent", 
    "_ExternalFlashComponent__tryToInvokeRegisterEvent", 
    "afterCreate", 
    "alias", 
    "close", 
    "createExternalComponent", 
    "getScale", 
    "getSize", 
    "invokeRegisterComponentForReplay", 
    "owner", 
    "setOwner", 
    "setScale", 
    "setSize", 
    "startPlugins"
  ], 
  "bases": [
    "gui.Scaleform.flash_wrapper.FlashComponentWrapper", 
    "gui.Scaleform.daapi.view.external_components.IExternalFlashComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent._ExternalFlashComponent__invokeUnregisterEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent._ExternalFlashComponent__tryToInvokeRegisterEvent

- Kind: method
- Signature: (self, step)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.afterCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.alias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.createExternalComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.getScale

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.getSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.invokeRegisterComponentForReplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.owner

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.setOwner

- Kind: method
- Signature: (self, owner)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.setScale

- Kind: method
- Signature: (self, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.setSize

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.startPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ExternalFlashSettings(alias, url, rootPath, initCallback)

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "alias", 
    "initCallback", 
    "rootPath", 
    "url"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ExternalFlashSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ExternalFlashSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings.alias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings.initCallback

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings.rootPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "fini", 
    "init", 
    "isEnabled", 
    "onChanged", 
    "showBaseMarkers", 
    "showCalloutMessages", 
    "showCommendationsFeedbackOnReceive", 
    "showInPlayerList", 
    "showLocationMarkers", 
    "showStickyMarkers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.showBaseMarkers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.showCalloutMessages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.showInPlayerList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.showLocationMarkers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.showStickyMarkers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.addOneshotObserver

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.addStateEnterBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.addStateExitBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.addStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.goToLoginByDisconnectRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.goToLoginByError

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.goToLoginByEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.goToLoginByKick

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.goToLoginByRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.postStateEvent

- Kind: method
- Signature: (self, eventID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.quitFromGame

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.removeStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.INVALID_MARKER_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.INVALID_MARKER_SUBTYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.InputKeyMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT", 
    "IGNORE_RESULT", 
    "NO_HANDLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.KillCamMarkersManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_setupPlugins"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.KillCamMarkersManager._setupPlugins

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.KillCamMarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "MINIMAP_ENTRY_SYMBOL", 
    "_MapZonesPlugin__addMarkerToZone", 
    "_MapZonesPlugin__destroyMarkers", 
    "_MapZonesPlugin__removeMarkerFromZone", 
    "_MapZonesPlugin__updateProgress", 
    "_onMarkerFromZoneRemoved", 
    "_onMarkerProgressUpdated", 
    "_onMarkerToZoneAdded", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
    "gui.Scaleform.daapi.view.battle.shared.map_zones.mixins.MapZonesListener"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin._MapZonesPlugin__addMarkerToZone

- Kind: method
- Signature: (self, zoneMarker, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin._MapZonesPlugin__destroyMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin._MapZonesPlugin__removeMarkerFromZone

- Kind: method
- Signature: (self, zoneMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin._MapZonesPlugin__updateProgress

- Kind: method
- Signature: (self, zoneMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin._onMarkerFromZoneRemoved

- Kind: method
- Signature: (self, zoneMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin._onMarkerProgressUpdated

- Kind: method
- Signature: (self, zoneMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin._onMarkerToZoneAdded

- Kind: method
- Signature: (self, zoneMarker, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_createMarkerWithMatrix", 
    "_createMarkerWithPosition", 
    "_destroyMarker", 
    "_invokeMarker", 
    "_setMarkerActive", 
    "_setMarkerBoundEnabled", 
    "_setMarkerLocationOffset", 
    "_setMarkerMatrix", 
    "_setMarkerObjectInFocus", 
    "_setMarkerPlanarCullEnabled", 
    "_setMarkerPosition", 
    "_setMarkerRenderInfo", 
    "_setMarkerSticky", 
    "getMarkerSubtype", 
    "getMarkerType", 
    "getTargetIDFromMarkerID", 
    "invokeMarker", 
    "sessionProvider", 
    "setVisibility", 
    "settingsCore"
  ], 
  "bases": [
    "gui.shared.utils.plugins.IPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._createMarkerWithMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._createMarkerWithPosition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._destroyMarker

- Kind: method
- Signature: (self, markerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._invokeMarker

- Kind: method
- Signature: (self, markerID, function, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerActive

- Kind: method
- Signature: (self, markerID, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerBoundEnabled

- Kind: method
- Signature: (self, markerID, isBoundEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerLocationOffset

- Kind: method
- Signature: (self, markerID, minYOffset, maxYOffset, distanceForMinYOffset, maxBoost, boostStart)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerMatrix

- Kind: method
- Signature: (self, markerID, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerObjectInFocus

- Kind: method
- Signature: (self, markerID, isBoundEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerPlanarCullEnabled

- Kind: method
- Signature: (self, markerID, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerPosition

- Kind: method
- Signature: (self, markerID, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerRenderInfo

- Kind: method
- Signature: (self, markerID, minScale, offset, innerOffset, cullDistance, boundsMinScale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerSticky

- Kind: method
- Signature: (self, markerID, isSticky)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin.getMarkerSubtype

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin.getMarkerType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin.getTargetIDFromMarkerID

- Kind: method
- Signature: (self, markerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin.invokeMarker

- Kind: method
- Signature: (self, markerID, function, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin.setVisibility

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BASE_MARKER_TYPE", 
    "HEADQUARTER_MARKER_TYPE", 
    "INVALID_MARKER_TYPE", 
    "LOCATION_MARKER_TYPE", 
    "NON_INTERACTIVE", 
    "TARGET_POINT_MARKER_TYPE", 
    "VEHICLE_MARKER_TYPE", 
    "ZONE_MARKER_TYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getEnumValueByName"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerType.getEnumValueByName

- Kind: method
- Signature: (markerTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerType"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "MARKERS_MANAGER_SWF", 
    "_MarkersManager__addCanvas", 
    "_MarkersManager__createPlugins", 
    "_MarkersManager__destroyPlugins", 
    "_MarkersManager__markerWasHovered", 
    "_MarkersManager__onBattleCommunicationSettingsChanged", 
    "_MarkersManager__removeCanvas", 
    "_MarkersManager__setMarkerDuration", 
    "_MarkersManager__setPlugin", 
    "_createCanvas", 
    "_dispose", 
    "_isMarkerHoveringEnabled", 
    "_populate", 
    "_setupPlugins", 
    "_updateMarkerStickyState", 
    "battleCommunications", 
    "canvas", 
    "createExternalComponent", 
    "createMarker", 
    "destroyMarker", 
    "gameplayLogic", 
    "getCurrentlyAimedAtMarkerIDAndType", 
    "getPlugin", 
    "guiSessionProvider", 
    "invokeMarker", 
    "isIBCEnabled", 
    "isStickyEnabled", 
    "markerIds", 
    "onMarkerBeingHovered", 
    "setActiveCameraAimOffset", 
    "setColorBlindFlag", 
    "setColorsSchemes", 
    "setIsPivotAtCameraForMarkers", 
    "setMarkerActive", 
    "setMarkerBoundCheckEnabled", 
    "setMarkerCullPlanarEnabled", 
    "setMarkerLocationOffset", 
    "setMarkerMatrix", 
    "setMarkerMinScale", 
    "setMarkerObjectInFocus", 
    "setMarkerRenderInfo", 
    "setMarkerSettings", 
    "setMarkerSticky", 
    "setScaleProps", 
    "setShowExInfoFlag", 
    "setablePluginsDict", 
    "startPlugins", 
    "stopPlugins", 
    "updateCameraAimOffset"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.external_components.ExternalFlashComponent", 
    "gui.Scaleform.daapi.view.meta.VehicleMarkersManagerMeta.VehicleMarkersManagerMeta", 
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._MarkersManager__addCanvas

- Kind: method
- Signature: (self, sessionProvider, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._MarkersManager__createPlugins

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._MarkersManager__destroyPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._MarkersManager__markerWasHovered

- Kind: method
- Signature: (self, isHovered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._MarkersManager__onBattleCommunicationSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._MarkersManager__removeCanvas

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._MarkersManager__setMarkerDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._MarkersManager__setPlugin

- Kind: method
- Signature: (self, pluginName, startPlugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._createCanvas

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._isMarkerHoveringEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._setupPlugins

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._updateMarkerStickyState

- Kind: method
- Signature: (self, isSticky)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.canvas

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.createExternalComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.createMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.destroyMarker

- Kind: method
- Signature: (self, markerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.getCurrentlyAimedAtMarkerIDAndType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.getPlugin

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.invokeMarker

- Kind: method
- Signature: (self, markerID, *signature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.isIBCEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.isStickyEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.markerIds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.onMarkerBeingHovered

- Kind: method
- Signature: (self, isHovered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setActiveCameraAimOffset

- Kind: method
- Signature: (self, aimOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setColorBlindFlag

- Kind: method
- Signature: (self, isColorBlind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setColorsSchemes

- Kind: method
- Signature: (self, defaultSchemes, colorBlindSchemes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setIsPivotAtCameraForMarkers

- Kind: method
- Signature: (self, isPivotAtCamera)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerActive

- Kind: method
- Signature: (self, markerID, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerBoundCheckEnabled

- Kind: method
- Signature: (self, markerID, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerCullPlanarEnabled

- Kind: method
- Signature: (self, markerID, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerLocationOffset

- Kind: method
- Signature: (self, markerID, minYOffset, maxYOffset, distanceForMinYOffset, maxBoost, boostStart)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerMatrix

- Kind: method
- Signature: (self, markerID, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerMinScale

- Kind: method
- Signature: (self, markerID, minScale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerObjectInFocus

- Kind: method
- Signature: (self, markerID, inFocus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerRenderInfo

- Kind: method
- Signature: (self, markerID, minScale, bounds, innerBounds, cullDistance, markerBoundsScale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerSticky

- Kind: method
- Signature: (self, markerID, isSticky)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setScaleProps

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setShowExInfoFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.startPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.stopPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.updateCameraAimOffset

- Kind: method
- Signature: (self, offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManagerEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "MARKERS_CREATED", 
    "getMarkersManager"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManagerEvent.getMarkersManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManagerEvent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_PluginsCollection__initArgs", 
    "_PluginsCollection__parentObjRef", 
    "_PluginsCollection__plugins", 
    "_invoke", 
    "addPlugins", 
    "fini", 
    "getPlugin", 
    "init", 
    "removePlugins", 
    "reset", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "gui.shared.utils.plugins.IPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection._invoke

- Kind: method
- Signature: (self, method, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.addPlugins

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.getPlugin

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.init

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.removePlugins

- Kind: method
- Signature: (self, *names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ROOT_SWF_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BATTLE_CROSSHAIRS_REGISTER_CALLBACK", 
    "BATTLE_VEHICLE_MARKERS_REGISTER_CALLBACK", 
    "WAITING_TRANSITION_CALLBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "as_setColorBlindS", 
    "as_setColorSchemesS", 
    "as_setMarkerDurationS", 
    "as_setMarkerSettingsS", 
    "as_setShowExInfoFlagS", 
    "as_updateMarkersSettingsS", 
    "onMarkerBeingHovered"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta.as_setColorBlindS

- Kind: method
- Signature: (self, isColorBlind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta.as_setColorSchemesS

- Kind: method
- Signature: (self, defaultSchemes, colorBlindSchemes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta.as_setMarkerDurationS

- Kind: method
- Signature: (self, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta.as_setMarkerSettingsS

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta.as_setShowExInfoFlagS

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta.as_updateMarkersSettingsS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta.onMarkerBeingHovered

- Kind: method
- Signature: (self, isHovered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager._STICKY_MARKER_RADIUS_SCALE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager._logger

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.isPlayerAvatar

- Kind: function
- Signature: ()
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

- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.BATTLE_VIEW_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CommonMarkerType — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent._ExternalFlashComponent__invokeUnregisterEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent._ExternalFlashComponent__tryToInvokeRegisterEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.afterCreate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.close (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.createExternalComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.getScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.getSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.invokeRegisterComponentForReplay (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.setOwner (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.setScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.setSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.startPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.alias (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.owner (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent — INHERITS → gui.Scaleform.daapi.view.external_components.IExternalFlashComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent — INHERITS → gui.Scaleform.flash_wrapper.FlashComponentWrapper (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings.alias (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings.initCallback (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings.rootPath (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings.url (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.isEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.showBaseMarkers (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.showCalloutMessages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.showInPlayerList (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.showLocationMarkers (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.showStickyMarkers (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.addStateObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.postStateEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.quitFromGame (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.tick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.InputKeyMode — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.KillCamMarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.KillCamMarkersManager._setupPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.KillCamMarkersManager — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin._MapZonesPlugin__addMarkerToZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin._MapZonesPlugin__destroyMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin._MapZonesPlugin__removeMarkerFromZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin._MapZonesPlugin__updateProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin._onMarkerFromZoneRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin._onMarkerProgressUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin._onMarkerToZoneAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.map_zones.mixins.MapZonesListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._createMarkerWithMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._createMarkerWithPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._destroyMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._invokeMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerBoundEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerLocationOffset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerObjectInFocus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerPlanarCullEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerRenderInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerSticky (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin.getMarkerSubtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin.getMarkerType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin.getTargetIDFromMarkerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin.invokeMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin.setVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin — INHERITS → gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerType — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerType.getEnumValueByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManagerEvent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManagerEvent.getMarkersManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManagerEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._MarkersManager__addCanvas (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._MarkersManager__createPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._MarkersManager__destroyPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._MarkersManager__markerWasHovered (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._MarkersManager__onBattleCommunicationSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._MarkersManager__removeCanvas (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._MarkersManager__setMarkerDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._MarkersManager__setPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._createCanvas (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._setupPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._updateMarkerStickyState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.createExternalComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.createMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.destroyMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.getCurrentlyAimedAtMarkerIDAndType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.getPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.invokeMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.onMarkerBeingHovered (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setActiveCameraAimOffset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setColorBlindFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setColorsSchemes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setIsPivotAtCameraForMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerBoundCheckEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerCullPlanarEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerLocationOffset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerMinScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerObjectInFocus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerRenderInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerSticky (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setScaleProps (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setShowExInfoFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.startPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.stopPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.updateCameraAimOffset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._isMarkerHoveringEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.canvas (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.isIBCEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.isStickyEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.markerIds (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — INHERITS → gui.Scaleform.daapi.view.external_components.ExternalFlashComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — INHERITS → gui.Scaleform.daapi.view.meta.VehicleMarkersManagerMeta.VehicleMarkersManagerMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection._invoke (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.addPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.getPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.removePlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection — INHERITS → gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ROOT_SWF_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta.as_setColorBlindS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta.as_setColorSchemesS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta.as_setMarkerDurationS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta.as_setMarkerSettingsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta.as_setShowExInfoFlagS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta.as_updateMarkersSettingsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta.onMarkerBeingHovered (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager — IMPORTS → GUI (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager — IMPORTS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager — IMPORTS → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:23Z | runtime_introspection | Read-only REPL inventory: 205 symbols and 212 relationships.
