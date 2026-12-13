# visual_script_client.battle_hints_blocks runtime API

- Module: visual_script_client.battle_hints_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:00Z
- Symbols: 91
- Resources: 0

## Runtime symbols

### visual_script_client.battle_hints_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "ASPECT", 
    "BaseHintAction", 
    "BaseSelectHint", 
    "Block", 
    "CanShowHint", 
    "HideHint", 
    "HintActionParamsMixin", 
    "HintsMeta", 
    "IBattleSessionProvider", 
    "ReceiverMixin", 
    "RemoveHint", 
    "SLOT_TYPE", 
    "SelectHint", 
    "ShowHint", 
    "absolute_import", 
    "battleHintsModelsMgr", 
    "dependency", 
    "dependencyImporter", 
    "errorVScript", 
    "typing"
  ]
}

### visual_script_client.battle_hints_blocks.ASPECT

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

### visual_script_client.battle_hints_blocks.BaseHintAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_doAction", 
    "_execute", 
    "_getReceivers"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.battle_hints_common.HintsMeta"
  ]
}

### visual_script_client.battle_hints_blocks.BaseHintAction._doAction

- Kind: method
- Signature: (self, controller, hintId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.BaseHintAction"
}

### visual_script_client.battle_hints_blocks.BaseHintAction._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.BaseHintAction"
}

### visual_script_client.battle_hints_blocks.BaseHintAction._getReceivers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.BaseHintAction"
}

### visual_script_client.battle_hints_blocks.BaseSelectHint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getModelsManager", 
    "blockAspects", 
    "captionText", 
    "initParams", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.battle_hints_common.HintsMeta"
  ]
}

### visual_script_client.battle_hints_blocks.BaseSelectHint._getModelsManager

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.BaseSelectHint"
}

### visual_script_client.battle_hints_blocks.BaseSelectHint.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.BaseSelectHint"
}

### visual_script_client.battle_hints_blocks.BaseSelectHint.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.BaseSelectHint"
}

### visual_script_client.battle_hints_blocks.BaseSelectHint.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.BaseSelectHint"
}

### visual_script_client.battle_hints_blocks.BaseSelectHint.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.BaseSelectHint"
}

### visual_script_client.battle_hints_blocks.Block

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

### visual_script_client.battle_hints_blocks.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.Block"
}

### visual_script_client.battle_hints_blocks.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.Block"
}

### visual_script_client.battle_hints_blocks.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.Block"
}

### visual_script_client.battle_hints_blocks.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.Block"
}

### visual_script_client.battle_hints_blocks.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.Block"
}

### visual_script_client.battle_hints_blocks.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.Block"
}

### visual_script_client.battle_hints_blocks.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.Block"
}

### visual_script_client.battle_hints_blocks.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.Block"
}

### visual_script_client.battle_hints_blocks.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.Block"
}

### visual_script_client.battle_hints_blocks.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.Block"
}

### visual_script_client.battle_hints_blocks.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.Block"
}

### visual_script_client.battle_hints_blocks.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.Block"
}

### visual_script_client.battle_hints_blocks.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.Block"
}

### visual_script_client.battle_hints_blocks.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.Block"
}

### visual_script_client.battle_hints_blocks.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.Block"
}

### visual_script_client.battle_hints_blocks.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.Block"
}

### visual_script_client.battle_hints_blocks.CanShowHint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.battle_hints_common.HintsMeta"
  ]
}

### visual_script_client.battle_hints_blocks.CanShowHint._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.CanShowHint"
}

### visual_script_client.battle_hints_blocks.CanShowHint.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.CanShowHint"
}

### visual_script_client.battle_hints_blocks.HideHint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_doAction"
  ], 
  "bases": [
    "visual_script_client.battle_hints_blocks.ReceiverMixin", 
    "visual_script.battle_hints_common.BaseHintAction"
  ]
}

### visual_script_client.battle_hints_blocks.HideHint._doAction

- Kind: method
- Signature: (self, controller, hintId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.HideHint"
}

### visual_script_client.battle_hints_blocks.HintActionParamsMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "RESERVED", 
    "_getParams", 
    "_prepareParams", 
    "initParams"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.battle_hints_blocks.HintActionParamsMixin._getParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.HintActionParamsMixin"
}

### visual_script_client.battle_hints_blocks.HintActionParamsMixin._prepareParams

- Kind: method
- Signature: (self, paramsString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.HintActionParamsMixin"
}

### visual_script_client.battle_hints_blocks.HintActionParamsMixin.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.HintActionParamsMixin"
}

### visual_script_client.battle_hints_blocks.HintsMeta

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

### visual_script_client.battle_hints_blocks.HintsMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.HintsMeta"
}

### visual_script_client.battle_hints_blocks.HintsMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.HintsMeta"
}

### visual_script_client.battle_hints_blocks.HintsMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.HintsMeta"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider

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

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.ReceiverMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getReceivers", 
    "blockAspects"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.battle_hints_blocks.ReceiverMixin._getReceivers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.ReceiverMixin"
}

### visual_script_client.battle_hints_blocks.ReceiverMixin.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.ReceiverMixin"
}

### visual_script_client.battle_hints_blocks.RemoveHint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_doAction"
  ], 
  "bases": [
    "visual_script_client.battle_hints_blocks.ReceiverMixin", 
    "visual_script.battle_hints_common.BaseHintAction"
  ]
}

### visual_script_client.battle_hints_blocks.RemoveHint._doAction

- Kind: method
- Signature: (self, controller, hintId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.RemoveHint"
}

### visual_script_client.battle_hints_blocks.SLOT_TYPE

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

### visual_script_client.battle_hints_blocks.SelectHint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getModelsManager", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.battle_hints_common.BaseSelectHint"
  ]
}

### visual_script_client.battle_hints_blocks.SelectHint._getModelsManager

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.SelectHint"
}

### visual_script_client.battle_hints_blocks.SelectHint.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.SelectHint"
}

### visual_script_client.battle_hints_blocks.ShowHint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "RESERVED", 
    "_doAction"
  ], 
  "bases": [
    "visual_script_client.battle_hints_blocks.ReceiverMixin", 
    "visual_script.battle_hints_common.HintActionParamsMixin", 
    "visual_script.battle_hints_common.BaseHintAction"
  ]
}

### visual_script_client.battle_hints_blocks.ShowHint._doAction

- Kind: method
- Signature: (self, controller, hintId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.ShowHint"
}

### visual_script_client.battle_hints_blocks.dependencyImporter

- Kind: function
- Signature: (*modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script_client.battle_hints_blocks.errorVScript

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

- visual_script_client.battle_hints_blocks.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.BaseHintAction — DECLARES_METHOD → visual_script_client.battle_hints_blocks.BaseHintAction._doAction (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.BaseHintAction — DECLARES_METHOD → visual_script_client.battle_hints_blocks.BaseHintAction._execute (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.BaseHintAction — DECLARES_METHOD → visual_script_client.battle_hints_blocks.BaseHintAction._getReceivers (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.BaseHintAction — INHERITS → visual_script.battle_hints_common.HintsMeta (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.BaseHintAction — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.BaseSelectHint — DECLARES_METHOD → visual_script_client.battle_hints_blocks.BaseSelectHint._getModelsManager (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.BaseSelectHint — DECLARES_METHOD → visual_script_client.battle_hints_blocks.BaseSelectHint.blockAspects (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.BaseSelectHint — DECLARES_METHOD → visual_script_client.battle_hints_blocks.BaseSelectHint.captionText (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.BaseSelectHint — DECLARES_METHOD → visual_script_client.battle_hints_blocks.BaseSelectHint.initParams (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.BaseSelectHint — DECLARES_METHOD → visual_script_client.battle_hints_blocks.BaseSelectHint.validate (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.BaseSelectHint — INHERITS → visual_script.battle_hints_common.HintsMeta (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.BaseSelectHint — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.Block — DECLARES_METHOD → visual_script_client.battle_hints_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block — DECLARES_METHOD → visual_script_client.battle_hints_blocks.Block._getSlots (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block — DECLARES_METHOD → visual_script_client.battle_hints_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block — DECLARES_METHOD → visual_script_client.battle_hints_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block — DECLARES_METHOD → visual_script_client.battle_hints_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block — DECLARES_METHOD → visual_script_client.battle_hints_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block — DECLARES_METHOD → visual_script_client.battle_hints_blocks.Block._writeLog (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block — DECLARES_METHOD → visual_script_client.battle_hints_blocks.Block.blockId (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block — DECLARES_METHOD → visual_script_client.battle_hints_blocks.Block.captionText (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block — DECLARES_METHOD → visual_script_client.battle_hints_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block — DECLARES_METHOD → visual_script_client.battle_hints_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block — DECLARES_METHOD → visual_script_client.battle_hints_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block — DECLARES_METHOD → visual_script_client.battle_hints_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block — DECLARES_METHOD → visual_script_client.battle_hints_blocks.Block.planName (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block — DECLARES_METHOD → visual_script_client.battle_hints_blocks.Block.validate (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block — DECLARES_METHOD → visual_script_client.battle_hints_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.CanShowHint — DECLARES_METHOD → visual_script_client.battle_hints_blocks.CanShowHint._execute (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.CanShowHint — DECLARES_METHOD → visual_script_client.battle_hints_blocks.CanShowHint.blockAspects (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.CanShowHint — INHERITS → visual_script.battle_hints_common.HintsMeta (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.CanShowHint — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.HideHint — DECLARES_METHOD → visual_script_client.battle_hints_blocks.HideHint._doAction (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.HideHint — INHERITS → visual_script.battle_hints_common.BaseHintAction (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.HideHint — INHERITS → visual_script_client.battle_hints_blocks.ReceiverMixin (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.HintActionParamsMixin — DECLARES_METHOD → visual_script_client.battle_hints_blocks.HintActionParamsMixin._getParams (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.HintActionParamsMixin — DECLARES_METHOD → visual_script_client.battle_hints_blocks.HintActionParamsMixin._prepareParams (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.HintActionParamsMixin — DECLARES_METHOD → visual_script_client.battle_hints_blocks.HintActionParamsMixin.initParams (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.HintActionParamsMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.HintsMeta — DECLARES_METHOD → visual_script_client.battle_hints_blocks.HintsMeta.blockCategory (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.HintsMeta — DECLARES_METHOD → visual_script_client.battle_hints_blocks.HintsMeta.blockColor (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.HintsMeta — DECLARES_METHOD → visual_script_client.battle_hints_blocks.HintsMeta.blockIcon (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.HintsMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.exit (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.getCtx (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.start (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.stop (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_PROPERTY → visual_script_client.battle_hints_blocks.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_PROPERTY → visual_script_client.battle_hints_blocks.IBattleSessionProvider.battleCache (Runtime property descriptor)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_PROPERTY → visual_script_client.battle_hints_blocks.IBattleSessionProvider.dynamic (Runtime property descriptor)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_PROPERTY → visual_script_client.battle_hints_blocks.IBattleSessionProvider.invitations (Runtime property descriptor)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_PROPERTY → visual_script_client.battle_hints_blocks.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_PROPERTY → visual_script_client.battle_hints_blocks.IBattleSessionProvider.shared (Runtime property descriptor)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.ReceiverMixin — DECLARES_METHOD → visual_script_client.battle_hints_blocks.ReceiverMixin._getReceivers (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.ReceiverMixin — DECLARES_METHOD → visual_script_client.battle_hints_blocks.ReceiverMixin.blockAspects (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.ReceiverMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.RemoveHint — DECLARES_METHOD → visual_script_client.battle_hints_blocks.RemoveHint._doAction (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.RemoveHint — INHERITS → visual_script.battle_hints_common.BaseHintAction (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.RemoveHint — INHERITS → visual_script_client.battle_hints_blocks.ReceiverMixin (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.SelectHint — DECLARES_METHOD → visual_script_client.battle_hints_blocks.SelectHint._getModelsManager (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.SelectHint — DECLARES_METHOD → visual_script_client.battle_hints_blocks.SelectHint.blockAspects (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.SelectHint — INHERITS → visual_script.battle_hints_common.BaseSelectHint (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.ShowHint — DECLARES_METHOD → visual_script_client.battle_hints_blocks.ShowHint._doAction (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.ShowHint — INHERITS → visual_script.battle_hints_common.BaseHintAction (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.ShowHint — INHERITS → visual_script.battle_hints_common.HintActionParamsMixin (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.ShowHint — INHERITS → visual_script_client.battle_hints_blocks.ReceiverMixin (Runtime class __bases__)
- visual_script_client.battle_hints_blocks — IMPORTS → helpers.dependency (Runtime module namespace reference)
- visual_script_client.battle_hints_blocks — IMPORTS → hints.battle.manager (Runtime module namespace reference)
- visual_script_client.battle_hints_blocks — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:00Z | runtime_introspection | Read-only REPL inventory: 91 symbols and 98 relationships.
