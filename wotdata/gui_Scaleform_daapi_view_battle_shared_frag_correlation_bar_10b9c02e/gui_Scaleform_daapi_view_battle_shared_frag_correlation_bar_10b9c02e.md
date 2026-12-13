# gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:20Z
- Symbols: 107
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "BitmaskHelper", 
    "EVENT_BUS_SCOPE", 
    "FragCorrelationBar", 
    "FragCorrelationBarMeta", 
    "GAME", 
    "GuiTypeViewStateBehaviour", 
    "IBattleFieldListener", 
    "IBattleSessionProvider", 
    "IS_DEVELOPMENT", 
    "ISettingsCore", 
    "ScorePanelStorageKeys", 
    "_DEFAULT_GUI_TYPE", 
    "_FragBarViewState", 
    "_GUI_TYPE_VIEW_STATE_BEHAVIOUR", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "division", 
    "events", 
    "g_eventBus", 
    "namedtuple", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "add", 
    "addIfNot", 
    "getSetBitIndexes", 
    "getSetBitsCount", 
    "hasAllBitsSet", 
    "hasAnyBitSet", 
    "isBitSet", 
    "iterateInt64SetBitsIndexes", 
    "iterateSetBitsIndexes", 
    "remove", 
    "removeIfHas"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.add

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.addIfNot

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.getSetBitIndexes

- Kind: method
- Signature: (cls, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.getSetBitsCount

- Kind: method
- Signature: (cls, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.hasAllBitsSet

- Kind: method
- Signature: (cls, number, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.hasAnyBitSet

- Kind: method
- Signature: (cls, number, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.isBitSet

- Kind: method
- Signature: (cls, number, bitIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.iterateInt64SetBitsIndexes

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.iterateSetBitsIndexes

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.remove

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.removeIfHas

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_FragCorrelationBar__changeSetting", 
    "_FragCorrelationBar__formatValuesToUserPreferences", 
    "_FragCorrelationBar__getArenaTypeBehaviour", 
    "_FragCorrelationBar__handleBattleLoading", 
    "_FragCorrelationBar__initializeSettings", 
    "_FragCorrelationBar__onSettingsChanged", 
    "_dispose", 
    "_populate", 
    "sessionProvider", 
    "settingsCore", 
    "updateDeadVehicles", 
    "updateTeamHealth", 
    "updateVehicleHealth"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.FragCorrelationBarMeta.FragCorrelationBarMeta", 
    "gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar._FragCorrelationBar__changeSetting

- Kind: method
- Signature: (self, mask, newValue, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar._FragCorrelationBar__formatValuesToUserPreferences

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar._FragCorrelationBar__getArenaTypeBehaviour

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar._FragCorrelationBar__handleBattleLoading

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar._FragCorrelationBar__initializeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar._FragCorrelationBar__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar.updateDeadVehicles

- Kind: method
- Signature: (self, aliveAllies, deadAllies, aliveEnemies, deadEnemies)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar.updateTeamHealth

- Kind: method
- Signature: (self, alliesHP, enemiesHP, totalAlliesHP, totalEnemiesHP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar.updateVehicleHealth

- Kind: method
- Signature: (self, vehicleID, newHealth, maxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBarMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_updateTeamHealthValuesS", 
    "as_updateViewSettingS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBarMeta.as_updateTeamHealthValuesS

- Kind: method
- Signature: (self, allyTeamHealth, diffValue, allyTeamHealthPercentage, enemyTeamHealth, enemyTeamHealthPercentage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBarMeta"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBarMeta.as_updateViewSettingS

- Kind: method
- Signature: (self, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBarMeta"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 76, 
  "attribute_names": [
    "ANONYMIZER", 
    "BATTLE_LOADING_INFO", 
    "BATTLE_LOADING_RANKED_INFO", 
    "CAROUSEL_TYPE", 
    "CHAT_CONTACTS_LIST_ONLY", 
    "COMMANDER_CAM", 
    "COMP7_MINIMAP_SIZE", 
    "CUSTOMIZATION_DISPLAY_TYPE", 
    "DATE_TIME_MESSAGE_INDEX", 
    "DISABLE_BATTLE_CHAT", 
    "DISPLAY_PLATOON_MEMBERS", 
    "DOUBLE_CAROUSEL_TYPE", 
    "DYNAMIC_CAMERA", 
    "ENABLE_BATTLE_NOTIFIER", 
    "ENABLE_OL_FILTER", 
    "ENABLE_REPAIR_TIMER", 
    "ENABLE_SERVER_AIM", 
    "ENABLE_SPAM_FILTER", 
    "ENABLE_SPEEDOMETER", 
    "EPIC_RANDOM_PLAYERS_PANELS_STATE", 
    "GAMEPLAY_CTF", 
    "GAMEPLAY_MASK", 
    "HANGAR_CAM_PARALLAX_ENABLED", 
    "HANGAR_CAM_PERIOD", 
    "HULLLOCK_ENABLED", 
    "INCREASED_ZOOM", 
    "INVITES_FROM_FRIENDS", 
    "LENS_EFFECT", 
    "LIMITED_UI_ACTIVE", 
    "LOGIN_SERVER_SELECTION", 
    "MINIMAP_ALPHA", 
    "MINIMAP_ALPHA_ENABLED", 
    "MINIMAP_DRAW_RANGE", 
    "MINIMAP_MAX_VIEW_RANGE", 
    "MINIMAP_MIN_SPOTTING_RANGE", 
    "MINIMAP_SIZE", 
    "MINIMAP_VIEW_RANGE", 
    "NEWBIE_BATTLE_HINTS", 
    "NEWBIE_PREBATTLE_HINTS", 
    "PLAYERS_PANELS_SHOW_LEVELS", 
    "PLAYERS_PANELS_SHOW_TYPES", 
    "PLAYERS_PANELS_STATE", 
    "POSTMORTEM_MODE", 
    "PRE_COMMANDER_CAM", 
    "RECEIVE_CLAN_INVITES_NOTIFICATIONS", 
    "RECEIVE_FRIENDSHIP_REQUEST", 
    "RECEIVE_INVITES_IN_BATTLE", 
    "REPLAY_ENABLED", 
    "SCROLL_SMOOTHING", 
    "SHOW_ARTY_HIT_ON_MAP", 
    "SHOW_DAMAGE_ICON", 
    "SHOW_DATE_MESSAGE", 
    "SHOW_DOGTAG_TO_KILLER", 
    "SHOW_KILLERS_DOGTAG", 
    "SHOW_MARKS_ON_GUN", 
    "SHOW_PERSONAL_ANIMATED_DOGTAG", 
    "SHOW_SECTOR_ON_MAP", 
    "SHOW_TIME_MESSAGE", 
    "SHOW_VECTOR_ON_MAP", 
    "SHOW_VEHICLES_COUNTER", 
    "SHOW_VEHICLE_HP_IN_MINIMAP", 
    "SHOW_VEHICLE_HP_IN_PLAYERS_PANEL", 
    "SHOW_VEH_MODELS_ON_MAP", 
    "SHOW_VICTIMS_DOGTAG", 
    "SNIPER_MODE_BY_SHIFT", 
    "SNIPER_MODE_STABILIZATION", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_ZOOM", 
    "STORE_RECEIVER_IN_BATTLE", 
    "SWITCH_SETUPS_IN_LOADING", 
    "TRAINING_MINIMAP_SIZE", 
    "UNIT_FILTER", 
    "VEHICLE_CAROUSEL_STATS", 
    "W2GT_ENABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

GuiTypeViewStateBehaviour(allowHPBar, allowHPVal, allowDiff, allowTierGrp, allowVehIcons)

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "allowDiff", 
    "allowHPBar", 
    "allowHPVal", 
    "allowTierGrp", 
    "allowVehIcons"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new GuiTypeViewStateBehaviour object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new GuiTypeViewStateBehaviour object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour.allowDiff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour.allowHPBar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour.allowHPVal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour.allowTierGrp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour.allowVehIcons

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleFieldListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "updateDeadVehicles", 
    "updateTeamHealth", 
    "updateVehicleHealth"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleFieldListener.updateDeadVehicles

- Kind: method
- Signature: (self, aliveAllies, deadAllies, aliveEnemies, deadEnemies)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleFieldListener"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleFieldListener.updateTeamHealth

- Kind: method
- Signature: (self, alliesHP, enemiesHP, totalAlliesHP, totalEnemiesHP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleFieldListener"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleFieldListener.updateVehicleHealth

- Kind: method
- Signature: (self, vehicleID, newHealth, maxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleFieldListener"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore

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

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ScorePanelStorageKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ENABLE_TIER_GROUPING", 
    "SHOW_HP_BAR", 
    "SHOW_HP_DIFFERENCE", 
    "SHOW_HP_VALUES"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar._DEFAULT_GUI_TYPE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    {
      "name": "allowHPBar", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "allowHPVal", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "allowDiff", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "allowTierGrp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "allowVehIcons", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar._FragBarViewState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT", 
    "SHOW_HP_BAR", 
    "SHOW_HP_DIFFERENCE", 
    "SHOW_HP_VALUES", 
    "SHOW_TIER_GROUPING", 
    "SHOW_VEHICLES_COUNTER"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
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

- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.add (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.addIfNot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.getSetBitIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.getSetBitsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.hasAllBitsSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.hasAnyBitSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.isBitSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.iterateInt64SetBitsIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.iterateSetBitsIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.removeIfHas (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBarMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBarMeta.as_updateTeamHealthValuesS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBarMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBarMeta.as_updateViewSettingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBarMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar._FragCorrelationBar__changeSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar._FragCorrelationBar__formatValuesToUserPreferences (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar._FragCorrelationBar__getArenaTypeBehaviour (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar._FragCorrelationBar__handleBattleLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar._FragCorrelationBar__initializeSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar._FragCorrelationBar__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar.updateDeadVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar.updateTeamHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar.updateVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar — INHERITS → gui.Scaleform.daapi.view.meta.FragCorrelationBarMeta.FragCorrelationBarMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar — INHERITS → gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour.allowDiff (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour.allowHPBar (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour.allowHPVal (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour.allowTierGrp (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour.allowVehIcons (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleFieldListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleFieldListener.updateDeadVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleFieldListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleFieldListener.updateTeamHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleFieldListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleFieldListener.updateVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleFieldListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ScorePanelStorageKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar._FragBarViewState — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar — EXPOSES_RUNTIME_INSTANCE → gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:20Z | runtime_introspection | Read-only REPL inventory: 107 symbols and 108 relationships.
