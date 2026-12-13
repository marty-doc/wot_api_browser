# visual_script_client.pve_common runtime API

- Module: visual_script_client.pve_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:02Z
- Symbols: 74
- Resources: 0

## Runtime symbols

### visual_script_client.pve_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ASPECT", 
    "Block", 
    "ClientBattleHUDWidgetSettings", 
    "EDITOR_TYPE", 
    "IBattleSessionProvider", 
    "IS_VS_EDITOR", 
    "IntEnum", 
    "PVEBattleHUDMeta", 
    "PropertySlotSpec", 
    "SLOT_TYPE", 
    "SettingType", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "errorVScript", 
    "getPveHudLogger", 
    "typing"
  ]
}

### visual_script_client.pve_common.ASPECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.pve_common.Block

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_getInitParams", 
    "_getSlots", 
    "_makeDataInputSlot", 
    "_makeDataOutputSlot", 
    "_makeEventInputSlot", 
    "_makeEventOutputSlot", 
    "_writeLog", 
    "blockId", 
    "captionText", 
    "isOnFinishScriptCallRequired", 
    "isOnStartScriptCallRequired", 
    "onFinishScript", 
    "onStartScript", 
    "planName", 
    "validate", 
    "validateAllRequired"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### visual_script_client.pve_common.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.Block"
}

### visual_script_client.pve_common.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.Block"
}

### visual_script_client.pve_common.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.Block"
}

### visual_script_client.pve_common.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.Block"
}

### visual_script_client.pve_common.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.Block"
}

### visual_script_client.pve_common.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.Block"
}

### visual_script_client.pve_common.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.Block"
}

### visual_script_client.pve_common.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.Block"
}

### visual_script_client.pve_common.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.Block"
}

### visual_script_client.pve_common.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.Block"
}

### visual_script_client.pve_common.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.Block"
}

### visual_script_client.pve_common.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.Block"
}

### visual_script_client.pve_common.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.Block"
}

### visual_script_client.pve_common.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.Block"
}

### visual_script_client.pve_common.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.Block"
}

### visual_script_client.pve_common.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.Block"
}

### visual_script_client.pve_common.ClientBattleHUDWidgetSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ClientBattleHUDWidgetSettings__getSettingValue", 
    "_ClientBattleHUDWidgetSettings__makeSettingsSlot", 
    "_ID_SLOT", 
    "_SETTINGS_CONFIG", 
    "_SETTINGS_MODEL", 
    "_SETTING_TYPE", 
    "_WIDGET_TYPE", 
    "_execute", 
    "blockAspects", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.pve_battle_hud_blocks.PVEBattleHUDMeta"
  ]
}

### visual_script_client.pve_common.ClientBattleHUDWidgetSettings._ClientBattleHUDWidgetSettings__getSettingValue

- Kind: method
- Signature: (slot, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.ClientBattleHUDWidgetSettings"
}

### visual_script_client.pve_common.ClientBattleHUDWidgetSettings._ClientBattleHUDWidgetSettings__makeSettingsSlot

- Kind: method
- Signature: (self, slotSpec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.ClientBattleHUDWidgetSettings"
}

### visual_script_client.pve_common.ClientBattleHUDWidgetSettings._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.ClientBattleHUDWidgetSettings"
}

### visual_script_client.pve_common.ClientBattleHUDWidgetSettings.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.ClientBattleHUDWidgetSettings"
}

### visual_script_client.pve_common.ClientBattleHUDWidgetSettings.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.ClientBattleHUDWidgetSettings"
}

### visual_script_client.pve_common.EDITOR_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "COMPLEX_KEY_SELECTOR", 
    "ENUM_SELECTOR", 
    "NONE", 
    "STR_KEY_SELECTOR", 
    "VEHICLE_NAME_SELECTOR", 
    "VEHICLE_PRESET_SELECTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.pve_common.IBattleSessionProvider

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

### visual_script_client.pve_common.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

### visual_script_client.pve_common.IS_VS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### visual_script_client.pve_common.IntEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### visual_script_client.pve_common.PVEBattleHUDMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "blockCategory", 
    "blockColor", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### visual_script_client.pve_common.PVEBattleHUDMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.PVEBattleHUDMeta"
}

### visual_script_client.pve_common.PVEBattleHUDMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.PVEBattleHUDMeta"
}

### visual_script_client.pve_common.PVEBattleHUDMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_common.PVEBattleHUDMeta"
}

### visual_script_client.pve_common.PropertySlotSpec

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "defaultValue", 
    "editorData", 
    "required", 
    "slotName", 
    "slotType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.pve_common.SLOT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "AI_ZONE_CENTER", 
    "ANGLE", 
    "AREA_TRIGGER", 
    "ARENA", 
    "BOOL", 
    "COLOR", 
    "CONTROL_POINT", 
    "DICTIONARY", 
    "ENTITY", 
    "E_ARENA_PERIOD", 
    "E_FINISH_REASON", 
    "E_MODULE_STATE", 
    "E_VEHICLE_DEVICE", 
    "E_VEHICLE_STATUS", 
    "E_VEHICLE_TANKMAN", 
    "FLOAT", 
    "GAME_OBJECT", 
    "ID", 
    "INT", 
    "LOOT_ADVANCED", 
    "LOOT_BASIC", 
    "MARKER_POINT", 
    "MATRIX4", 
    "PATROL_NODE", 
    "PERK", 
    "POINT_OF_INTEREST_UDO", 
    "PVE_SPAWN_POINT", 
    "RESOURCE", 
    "SOUND", 
    "SPAWN_POINT", 
    "STR", 
    "TRIGGER_VEHICLE_AREA", 
    "UDO", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4", 
    "VEHICLE", 
    "VEHICLE_ATTR_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.pve_common.SettingType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "GENERAL", 
    "ITEM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### visual_script_client.pve_common._logger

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

### visual_script_client.pve_common.errorVScript

- Kind: function
- Signature: (owner, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script_client.pve_common.getPveHudLogger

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

- visual_script_client.pve_common.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.pve_common.Block — DECLARES_METHOD → visual_script_client.pve_common.Block._getInitParams (Runtime class dictionary)
- visual_script_client.pve_common.Block — DECLARES_METHOD → visual_script_client.pve_common.Block._getSlots (Runtime class dictionary)
- visual_script_client.pve_common.Block — DECLARES_METHOD → visual_script_client.pve_common.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.pve_common.Block — DECLARES_METHOD → visual_script_client.pve_common.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.pve_common.Block — DECLARES_METHOD → visual_script_client.pve_common.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.pve_common.Block — DECLARES_METHOD → visual_script_client.pve_common.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.pve_common.Block — DECLARES_METHOD → visual_script_client.pve_common.Block._writeLog (Runtime class dictionary)
- visual_script_client.pve_common.Block — DECLARES_METHOD → visual_script_client.pve_common.Block.blockId (Runtime class dictionary)
- visual_script_client.pve_common.Block — DECLARES_METHOD → visual_script_client.pve_common.Block.captionText (Runtime class dictionary)
- visual_script_client.pve_common.Block — DECLARES_METHOD → visual_script_client.pve_common.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.pve_common.Block — DECLARES_METHOD → visual_script_client.pve_common.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.pve_common.Block — DECLARES_METHOD → visual_script_client.pve_common.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.pve_common.Block — DECLARES_METHOD → visual_script_client.pve_common.Block.onStartScript (Runtime class dictionary)
- visual_script_client.pve_common.Block — DECLARES_METHOD → visual_script_client.pve_common.Block.planName (Runtime class dictionary)
- visual_script_client.pve_common.Block — DECLARES_METHOD → visual_script_client.pve_common.Block.validate (Runtime class dictionary)
- visual_script_client.pve_common.Block — DECLARES_METHOD → visual_script_client.pve_common.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.pve_common.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.pve_common.ClientBattleHUDWidgetSettings — DECLARES_METHOD → visual_script_client.pve_common.ClientBattleHUDWidgetSettings._ClientBattleHUDWidgetSettings__getSettingValue (Runtime class dictionary)
- visual_script_client.pve_common.ClientBattleHUDWidgetSettings — DECLARES_METHOD → visual_script_client.pve_common.ClientBattleHUDWidgetSettings._ClientBattleHUDWidgetSettings__makeSettingsSlot (Runtime class dictionary)
- visual_script_client.pve_common.ClientBattleHUDWidgetSettings — DECLARES_METHOD → visual_script_client.pve_common.ClientBattleHUDWidgetSettings._execute (Runtime class dictionary)
- visual_script_client.pve_common.ClientBattleHUDWidgetSettings — DECLARES_METHOD → visual_script_client.pve_common.ClientBattleHUDWidgetSettings.blockAspects (Runtime class dictionary)
- visual_script_client.pve_common.ClientBattleHUDWidgetSettings — DECLARES_METHOD → visual_script_client.pve_common.ClientBattleHUDWidgetSettings.validate (Runtime class dictionary)
- visual_script_client.pve_common.ClientBattleHUDWidgetSettings — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pve_common.ClientBattleHUDWidgetSettings — INHERITS → visual_script.pve_battle_hud_blocks.PVEBattleHUDMeta (Runtime class __bases__)
- visual_script_client.pve_common.EDITOR_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.pve_common.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.pve_common.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.pve_common.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.pve_common.IBattleSessionProvider.exit (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.pve_common.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.pve_common.IBattleSessionProvider.getCtx (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.pve_common.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.pve_common.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.pve_common.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.pve_common.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.pve_common.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.pve_common.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.pve_common.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.pve_common.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.pve_common.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.pve_common.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.pve_common.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.pve_common.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.pve_common.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.pve_common.IBattleSessionProvider.start (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.pve_common.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.pve_common.IBattleSessionProvider.stop (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.pve_common.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.pve_common.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.pve_common.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.pve_common.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.pve_common.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.pve_common.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.pve_common.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_PROPERTY → visual_script_client.pve_common.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_PROPERTY → visual_script_client.pve_common.IBattleSessionProvider.battleCache (Runtime property descriptor)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_PROPERTY → visual_script_client.pve_common.IBattleSessionProvider.dynamic (Runtime property descriptor)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_PROPERTY → visual_script_client.pve_common.IBattleSessionProvider.invitations (Runtime property descriptor)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_PROPERTY → visual_script_client.pve_common.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- visual_script_client.pve_common.IBattleSessionProvider — DECLARES_PROPERTY → visual_script_client.pve_common.IBattleSessionProvider.shared (Runtime property descriptor)
- visual_script_client.pve_common.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.pve_common.IntEnum — INHERITS → __builtin__.int (Runtime class __bases__)
- visual_script_client.pve_common.IntEnum — INHERITS → enum.Enum (Runtime class __bases__)
- visual_script_client.pve_common.PVEBattleHUDMeta — DECLARES_METHOD → visual_script_client.pve_common.PVEBattleHUDMeta.blockCategory (Runtime class dictionary)
- visual_script_client.pve_common.PVEBattleHUDMeta — DECLARES_METHOD → visual_script_client.pve_common.PVEBattleHUDMeta.blockColor (Runtime class dictionary)
- visual_script_client.pve_common.PVEBattleHUDMeta — DECLARES_METHOD → visual_script_client.pve_common.PVEBattleHUDMeta.blockIcon (Runtime class dictionary)
- visual_script_client.pve_common.PVEBattleHUDMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.pve_common.PropertySlotSpec — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.pve_common.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.pve_common.SettingType — INHERITS → enum.IntEnum (Runtime class __bases__)
- visual_script_client.pve_common — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- visual_script_client.pve_common — IMPORTS → helpers.dependency (Runtime module namespace reference)
- visual_script_client.pve_common — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:02Z | runtime_introspection | Read-only REPL inventory: 74 symbols and 74 relationships.
