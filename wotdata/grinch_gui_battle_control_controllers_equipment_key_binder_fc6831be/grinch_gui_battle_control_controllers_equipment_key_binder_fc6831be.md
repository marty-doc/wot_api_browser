# grinch.gui.battle_control.controllers.equipment_key_binder runtime API

- Module: grinch.gui.battle_control.controllers.equipment_key_binder
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:31Z
- Symbols: 58
- Resources: 0

## Runtime symbols

### grinch.gui.battle_control.controllers.equipment_key_binder

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ABILITY_COMMANDS", 
    "CommandMapping", 
    "EVENT_BUS_SCOPE", 
    "GameEvent", 
    "GrinchEquipmentKeyBinder", 
    "IAmmoListener", 
    "IBattleSessionProvider", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_eventBus", 
    "logging", 
    "typing"
  ]
}

### grinch.gui.battle_control.controllers.equipment_key_binder.EVENT_BUS_SCOPE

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

### grinch.gui.battle_control.controllers.equipment_key_binder.GameEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "ARENA_BORDER_TYPE_CHANGED", 
    "BATTLE_LOADING", 
    "CALLOUT_DISPLAY_EVENT", 
    "CHANGE_AMMUNITION_SETUP", 
    "CHANGE_APP_RESOLUTION", 
    "CHARGE_RELEASED", 
    "CHOICE_CONSUMABLE", 
    "COMMANDER_HINT", 
    "CONTROL_MODE_CHANGE", 
    "CROSSHAIR_VIEW", 
    "CROSSHAIR_VISIBILITY", 
    "DESTROY_TIMERS_PANEL", 
    "EVENT_STATS", 
    "FADE_OUT_AND_IN", 
    "FULL_STATS", 
    "FULL_STATS_PERSONAL_RESERVES", 
    "FULL_STATS_QUEST_PROGRESS", 
    "GO_TO_PREBATTLE_HIGHLIGHTS", 
    "GUI_VISIBILITY", 
    "GUN_MARKER_VISIBILITY", 
    "HIDE_BTN_HINT", 
    "HIDE_CURSOR", 
    "HIDE_EXTERNAL_COMPONENTS", 
    "HIDE_LOBBY_SUB_CONTAINER_ITEMS", 
    "HIDE_VEHICLE_UPGRADE", 
    "MARKERS_2D_VISIBILITY", 
    "MINIMAP_CMD", 
    "MINIMAP_VISIBLE_CMD", 
    "NEXT_PLAYERS_PANEL_MODE", 
    "ON_BACKGROUND_ALPHA_CHANGE", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "PLAYING_TIME_ON_ARENA", 
    "POINT_OF_INTEREST_ADDED", 
    "POINT_OF_INTEREST_REMOVED", 
    "PREBATTLE_INPUT_STATE_LOCKED", 
    "PRE_CHARGE", 
    "RADIAL_MENU_CMD", 
    "RESPOND_TO_CALLOUT", 
    "RETURN_FROM_PREBATTLE_HIGHLIGHTS", 
    "REVEAL_LOBBY_SUB_CONTAINER_ITEMS", 
    "ROLE_HINT_TOGGLE", 
    "SCREEN_SHOT_MADE", 
    "SHOW_BTN_HINT", 
    "SHOW_CURSOR", 
    "SHOW_EXTENDED_INFO", 
    "SHOW_EXTERNAL_COMPONENTS", 
    "SNIPER_CAMERA_TRANSITION", 
    "TOGGLE_DEBUG_PIERCING_PANEL", 
    "TOGGLE_GUI", 
    "TOGGLE_VOIP_CHANNEL_ENABLED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_addListeners", 
    "_createKeyBinding", 
    "_getNewCommand", 
    "_onEquipmentAdded", 
    "_onMappingChanged", 
    "_rebindKeys", 
    "_removeListeners", 
    "_sessionProvider", 
    "getAlias", 
    "handleAmmoKey", 
    "handleEquipmentKey", 
    "isActive", 
    "keysOffset"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener"
  ]
}

### grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder._createKeyBinding

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder._getNewCommand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder._onEquipmentAdded

- Kind: method
- Signature: (self, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder._onMappingChanged

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder._rebindKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder.handleAmmoKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder.handleEquipmentKey

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder.keysOffset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "handleAmmoKey", 
    "isActive", 
    "setCurrentShellCD", 
    "setNextShellCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener.handleAmmoKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener.setCurrentShellCD

- Kind: method
- Signature: (self, shellCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener.setNextShellCD

- Kind: method
- Signature: (self, shellCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider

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

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider"
}

### grinch.gui.battle_control.controllers.equipment_key_binder._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.gui.battle_control.controllers.equipment_key_binder.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_key_binder.GameEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder._addListeners (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder._createKeyBinding (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder._getNewCommand (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder._onEquipmentAdded (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder._onMappingChanged (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder._rebindKeys (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder._removeListeners (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder.getAlias (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder.handleAmmoKey (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder.handleEquipmentKey (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder — DECLARES_PROPERTY → grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder.isActive (Runtime property descriptor)
- grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder — DECLARES_PROPERTY → grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder.keysOffset (Runtime property descriptor)
- grinch.gui.battle_control.controllers.equipment_key_binder.GrinchEquipmentKeyBinder — INHERITS → gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener.handleAmmoKey (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener.setCurrentShellCD (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener.setNextShellCD (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener — DECLARES_PROPERTY → grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener.isActive (Runtime property descriptor)
- grinch.gui.battle_control.controllers.equipment_key_binder.IAmmoListener — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.gui.battle_control.controllers.equipment_key_binder.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_key_binder — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- grinch.gui.battle_control.controllers.equipment_key_binder — IMPORTS → CommandMapping (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.equipment_key_binder — IMPORTS → helpers.dependency (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.equipment_key_binder — IMPORTS → logging (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.equipment_key_binder — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:55Z | runtime_introspection | Read-only REPL inventory: 58 symbols and 61 relationships.
- 2026-12-13T12:18:31Z | runtime_introspection | Read-only REPL inventory: 58 symbols and 61 relationships.
