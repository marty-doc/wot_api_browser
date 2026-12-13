# visual_script_client.battle_hud_block runtime API

- Module: visual_script_client.battle_hud_block
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:00Z
- Symbols: 87
- Resources: 0

## Runtime symbols

### visual_script_client.battle_hud_block

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ASPECT", 
    "BattleHUDEventMeta", 
    "BattleHUDMeta", 
    "BigWorld", 
    "Block", 
    "IBattleSessionProvider", 
    "Math", 
    "Meta", 
    "OnShowMessage", 
    "SLOT_TYPE", 
    "ShowVehicleErrorMessage", 
    "absolute_import", 
    "dependency", 
    "dependencyImporter", 
    "errorVScript", 
    "helpers"
  ]
}

### visual_script_client.battle_hud_block.ASPECT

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

### visual_script_client.battle_hud_block.BattleHUDEventMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "blockIcon"
  ], 
  "bases": [
    "visual_script_client.battle_hud_block.BattleHUDMeta"
  ]
}

### visual_script_client.battle_hud_block.BattleHUDEventMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.BattleHUDEventMeta"
}

### visual_script_client.battle_hud_block.BattleHUDMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_avatar", 
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### visual_script_client.battle_hud_block.BattleHUDMeta._avatar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hud_block.BattleHUDMeta"
}

### visual_script_client.battle_hud_block.BattleHUDMeta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.BattleHUDMeta"
}

### visual_script_client.battle_hud_block.BattleHUDMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.BattleHUDMeta"
}

### visual_script_client.battle_hud_block.BattleHUDMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.BattleHUDMeta"
}

### visual_script_client.battle_hud_block.BattleHUDMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.BattleHUDMeta"
}

### visual_script_client.battle_hud_block.Block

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

### visual_script_client.battle_hud_block.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Block"
}

### visual_script_client.battle_hud_block.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Block"
}

### visual_script_client.battle_hud_block.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Block"
}

### visual_script_client.battle_hud_block.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Block"
}

### visual_script_client.battle_hud_block.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Block"
}

### visual_script_client.battle_hud_block.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Block"
}

### visual_script_client.battle_hud_block.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Block"
}

### visual_script_client.battle_hud_block.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Block"
}

### visual_script_client.battle_hud_block.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Block"
}

### visual_script_client.battle_hud_block.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Block"
}

### visual_script_client.battle_hud_block.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Block"
}

### visual_script_client.battle_hud_block.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Block"
}

### visual_script_client.battle_hud_block.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Block"
}

### visual_script_client.battle_hud_block.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Block"
}

### visual_script_client.battle_hud_block.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Block"
}

### visual_script_client.battle_hud_block.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Block"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider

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

### visual_script_client.battle_hud_block.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.Meta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon", 
    "blockModule", 
    "blockName", 
    "initParams", 
    "mode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.battle_hud_block.Meta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Meta"
}

### visual_script_client.battle_hud_block.Meta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Meta"
}

### visual_script_client.battle_hud_block.Meta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Meta"
}

### visual_script_client.battle_hud_block.Meta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Meta"
}

### visual_script_client.battle_hud_block.Meta.blockModule

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Meta"
}

### visual_script_client.battle_hud_block.Meta.blockName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Meta"
}

### visual_script_client.battle_hud_block.Meta.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Meta"
}

### visual_script_client.battle_hud_block.Meta.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Meta"
}

### visual_script_client.battle_hud_block.OnShowMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_OnShowMessage__onShowPlayerMessageByCode", 
    "_OnShowMessage__onShowPlayerMessageByKey", 
    "_OnShowMessage__onShowVehicleErrorByKey", 
    "_OnShowMessage__onShowVehicleMessageByCode", 
    "_OnShowMessage__onShowVehicleMessageByKey", 
    "active", 
    "onFinishScript", 
    "onStartScript", 
    "validate"
  ], 
  "bases": [
    "visual_script_client.battle_hud_block.BattleHUDEventMeta", 
    "visual_script.block.Block"
  ]
}

### visual_script_client.battle_hud_block.OnShowMessage._OnShowMessage__onShowPlayerMessageByCode

- Kind: method
- Signature: (self, code, postfix, targetID, attackerID, equipmentID, ignoreMessages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.OnShowMessage"
}

### visual_script_client.battle_hud_block.OnShowMessage._OnShowMessage__onShowPlayerMessageByKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.OnShowMessage"
}

### visual_script_client.battle_hud_block.OnShowMessage._OnShowMessage__onShowVehicleErrorByKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.OnShowMessage"
}

### visual_script_client.battle_hud_block.OnShowMessage._OnShowMessage__onShowVehicleMessageByCode

- Kind: method
- Signature: (self, code, postfix, entityID, extra, equipmentID, ignoreMessages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.OnShowMessage"
}

### visual_script_client.battle_hud_block.OnShowMessage._OnShowMessage__onShowVehicleMessageByKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.OnShowMessage"
}

### visual_script_client.battle_hud_block.OnShowMessage.active

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hud_block.OnShowMessage"
}

### visual_script_client.battle_hud_block.OnShowMessage.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.OnShowMessage"
}

### visual_script_client.battle_hud_block.OnShowMessage.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.OnShowMessage"
}

### visual_script_client.battle_hud_block.OnShowMessage.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.OnShowMessage"
}

### visual_script_client.battle_hud_block.SLOT_TYPE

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

### visual_script_client.battle_hud_block.ShowVehicleErrorMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.battle_hud_block.BattleHUDEventMeta"
  ]
}

### visual_script_client.battle_hud_block.ShowVehicleErrorMessage._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.ShowVehicleErrorMessage"
}

### visual_script_client.battle_hud_block.dependencyImporter

- Kind: function
- Signature: (*modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script_client.battle_hud_block.errorVScript

- Kind: function
- Signature: (owner, msg)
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

- visual_script_client.battle_hud_block.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.battle_hud_block.BattleHUDEventMeta — DECLARES_METHOD → visual_script_client.battle_hud_block.BattleHUDEventMeta.blockIcon (Runtime class dictionary)
- visual_script_client.battle_hud_block.BattleHUDEventMeta — INHERITS → visual_script_client.battle_hud_block.BattleHUDMeta (Runtime class __bases__)
- visual_script_client.battle_hud_block.BattleHUDMeta — DECLARES_METHOD → visual_script_client.battle_hud_block.BattleHUDMeta.blockAspects (Runtime class dictionary)
- visual_script_client.battle_hud_block.BattleHUDMeta — DECLARES_METHOD → visual_script_client.battle_hud_block.BattleHUDMeta.blockCategory (Runtime class dictionary)
- visual_script_client.battle_hud_block.BattleHUDMeta — DECLARES_METHOD → visual_script_client.battle_hud_block.BattleHUDMeta.blockColor (Runtime class dictionary)
- visual_script_client.battle_hud_block.BattleHUDMeta — DECLARES_METHOD → visual_script_client.battle_hud_block.BattleHUDMeta.blockIcon (Runtime class dictionary)
- visual_script_client.battle_hud_block.BattleHUDMeta — DECLARES_PROPERTY → visual_script_client.battle_hud_block.BattleHUDMeta._avatar (Runtime property descriptor)
- visual_script_client.battle_hud_block.BattleHUDMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.battle_hud_block.Block — DECLARES_METHOD → visual_script_client.battle_hud_block.Block._getInitParams (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block — DECLARES_METHOD → visual_script_client.battle_hud_block.Block._getSlots (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block — DECLARES_METHOD → visual_script_client.battle_hud_block.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block — DECLARES_METHOD → visual_script_client.battle_hud_block.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block — DECLARES_METHOD → visual_script_client.battle_hud_block.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block — DECLARES_METHOD → visual_script_client.battle_hud_block.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block — DECLARES_METHOD → visual_script_client.battle_hud_block.Block._writeLog (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block — DECLARES_METHOD → visual_script_client.battle_hud_block.Block.blockId (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block — DECLARES_METHOD → visual_script_client.battle_hud_block.Block.captionText (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block — DECLARES_METHOD → visual_script_client.battle_hud_block.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block — DECLARES_METHOD → visual_script_client.battle_hud_block.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block — DECLARES_METHOD → visual_script_client.battle_hud_block.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block — DECLARES_METHOD → visual_script_client.battle_hud_block.Block.onStartScript (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block — DECLARES_METHOD → visual_script_client.battle_hud_block.Block.planName (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block — DECLARES_METHOD → visual_script_client.battle_hud_block.Block.validate (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block — DECLARES_METHOD → visual_script_client.battle_hud_block.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.exit (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.getCtx (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.start (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.stop (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_PROPERTY → visual_script_client.battle_hud_block.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_PROPERTY → visual_script_client.battle_hud_block.IBattleSessionProvider.battleCache (Runtime property descriptor)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_PROPERTY → visual_script_client.battle_hud_block.IBattleSessionProvider.dynamic (Runtime property descriptor)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_PROPERTY → visual_script_client.battle_hud_block.IBattleSessionProvider.invitations (Runtime property descriptor)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_PROPERTY → visual_script_client.battle_hud_block.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_PROPERTY → visual_script_client.battle_hud_block.IBattleSessionProvider.shared (Runtime property descriptor)
- visual_script_client.battle_hud_block.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.battle_hud_block.Meta — DECLARES_METHOD → visual_script_client.battle_hud_block.Meta.blockAspects (Runtime class dictionary)
- visual_script_client.battle_hud_block.Meta — DECLARES_METHOD → visual_script_client.battle_hud_block.Meta.blockCategory (Runtime class dictionary)
- visual_script_client.battle_hud_block.Meta — DECLARES_METHOD → visual_script_client.battle_hud_block.Meta.blockColor (Runtime class dictionary)
- visual_script_client.battle_hud_block.Meta — DECLARES_METHOD → visual_script_client.battle_hud_block.Meta.blockIcon (Runtime class dictionary)
- visual_script_client.battle_hud_block.Meta — DECLARES_METHOD → visual_script_client.battle_hud_block.Meta.blockModule (Runtime class dictionary)
- visual_script_client.battle_hud_block.Meta — DECLARES_METHOD → visual_script_client.battle_hud_block.Meta.blockName (Runtime class dictionary)
- visual_script_client.battle_hud_block.Meta — DECLARES_METHOD → visual_script_client.battle_hud_block.Meta.initParams (Runtime class dictionary)
- visual_script_client.battle_hud_block.Meta — DECLARES_METHOD → visual_script_client.battle_hud_block.Meta.mode (Runtime class dictionary)
- visual_script_client.battle_hud_block.Meta — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.battle_hud_block.OnShowMessage — DECLARES_METHOD → visual_script_client.battle_hud_block.OnShowMessage._OnShowMessage__onShowPlayerMessageByCode (Runtime class dictionary)
- visual_script_client.battle_hud_block.OnShowMessage — DECLARES_METHOD → visual_script_client.battle_hud_block.OnShowMessage._OnShowMessage__onShowPlayerMessageByKey (Runtime class dictionary)
- visual_script_client.battle_hud_block.OnShowMessage — DECLARES_METHOD → visual_script_client.battle_hud_block.OnShowMessage._OnShowMessage__onShowVehicleErrorByKey (Runtime class dictionary)
- visual_script_client.battle_hud_block.OnShowMessage — DECLARES_METHOD → visual_script_client.battle_hud_block.OnShowMessage._OnShowMessage__onShowVehicleMessageByCode (Runtime class dictionary)
- visual_script_client.battle_hud_block.OnShowMessage — DECLARES_METHOD → visual_script_client.battle_hud_block.OnShowMessage._OnShowMessage__onShowVehicleMessageByKey (Runtime class dictionary)
- visual_script_client.battle_hud_block.OnShowMessage — DECLARES_METHOD → visual_script_client.battle_hud_block.OnShowMessage.onFinishScript (Runtime class dictionary)
- visual_script_client.battle_hud_block.OnShowMessage — DECLARES_METHOD → visual_script_client.battle_hud_block.OnShowMessage.onStartScript (Runtime class dictionary)
- visual_script_client.battle_hud_block.OnShowMessage — DECLARES_METHOD → visual_script_client.battle_hud_block.OnShowMessage.validate (Runtime class dictionary)
- visual_script_client.battle_hud_block.OnShowMessage — DECLARES_PROPERTY → visual_script_client.battle_hud_block.OnShowMessage.active (Runtime property descriptor)
- visual_script_client.battle_hud_block.OnShowMessage — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.battle_hud_block.OnShowMessage — INHERITS → visual_script_client.battle_hud_block.BattleHUDEventMeta (Runtime class __bases__)
- visual_script_client.battle_hud_block.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.battle_hud_block.ShowVehicleErrorMessage — DECLARES_METHOD → visual_script_client.battle_hud_block.ShowVehicleErrorMessage._execute (Runtime class dictionary)
- visual_script_client.battle_hud_block.ShowVehicleErrorMessage — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.battle_hud_block.ShowVehicleErrorMessage — INHERITS → visual_script_client.battle_hud_block.BattleHUDEventMeta (Runtime class __bases__)
- visual_script_client.battle_hud_block — IMPORTS → BigWorld (Runtime module namespace reference)
- visual_script_client.battle_hud_block — IMPORTS → Math (Runtime module namespace reference)
- visual_script_client.battle_hud_block — IMPORTS → helpers (Runtime module namespace reference)
- visual_script_client.battle_hud_block — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:00Z | runtime_introspection | Read-only REPL inventory: 87 symbols and 90 relationships.
