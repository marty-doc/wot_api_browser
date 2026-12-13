# frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl runtime API

- Module: frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:35Z
- Symbols: 71
- Resources: 0

## Runtime symbols

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BigWorld", 
    "EpicEquipmentsController", 
    "EpicReplayEquipmentController", 
    "FLBattleReservesModifier", 
    "IBattleSessionProvider", 
    "MethodsRules", 
    "STAGES", 
    "absolute_import", 
    "dependency", 
    "equipment_ctrl", 
    "viewitems", 
    "viewvalues"
  ]
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "cancel", 
    "resetEquipment", 
    "sessionProvider", 
    "setEquipment", 
    "setServerPrevStage"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
  ]
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController.cancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController.resetEquipment

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController.setEquipment

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController.setServerPrevStage

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_EpicReplayEquipmentController__callbackID", 
    "_EpicReplayEquipmentController__callbackTimeID", 
    "_EpicReplayEquipmentController__percentGetters", 
    "_EpicReplayEquipmentController__percents", 
    "_EpicReplayEquipmentController__resetTimers", 
    "_EpicReplayEquipmentController__tick", 
    "_EpicReplayEquipmentController__tickInSeconds", 
    "_EpicReplayEquipmentController__timeGetters", 
    "_EpicReplayEquipmentController__timeLoop", 
    "_EpicReplayEquipmentController__timeLoopInSeconds", 
    "_EpicReplayEquipmentController__times", 
    "canActivate", 
    "changeSetting", 
    "changeSettingByTag", 
    "clear", 
    "createItem", 
    "getActivationCode", 
    "getEquipmentByKey", 
    "getEquipmentKey", 
    "resetEquipment", 
    "setEquipment"
  ], 
  "bases": [
    "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController"
  ]
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController._EpicReplayEquipmentController__resetTimers

- Kind: method
- Signature: (self, intCD, stage, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController._EpicReplayEquipmentController__tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController._EpicReplayEquipmentController__tickInSeconds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController._EpicReplayEquipmentController__timeLoop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController._EpicReplayEquipmentController__timeLoopInSeconds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.changeSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.changeSettingByTag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.createItem

- Kind: method
- Signature: (cls, descriptor, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.getActivationCode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.getEquipmentByKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.getEquipmentKey

- Kind: method
- Signature: (self, intCD, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.resetEquipment

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.setEquipment

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.FLBattleReservesModifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FAST", 
    "RANDOM", 
    "STANDARD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider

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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "clear", 
    "delay", 
    "delayable", 
    "isDelayerProcessed", 
    "isSkipable", 
    "processDelayer", 
    "skip", 
    "skipListenerNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.delay

- Kind: method
- Signature: (self, delayerName, notification, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.isDelayerProcessed

- Kind: method
- Signature: (self, delayerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.isSkipable

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.processDelayer

- Kind: method
- Signature: (self, delayerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.skip

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.skipListenerNotification

- Kind: method
- Signature: (self, wrapper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.STAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "COOLDOWN", 
    "DEPLOYING", 
    "EXHAUSTED", 
    "INTERRUPTED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "SHARED_COOLDOWN", 
    "STARTUP_COOLDOWN", 
    "UNAVAILABLE", 
    "WAIT_FOR_CHOICE", 
    "toString"
  ], 
  "bases": []
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.STAGES.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.STAGES"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController.cancel (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController.resetEquipment (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController.setEquipment (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController.setServerPrevStage (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController (Runtime class __bases__)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController._EpicReplayEquipmentController__resetTimers (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController._EpicReplayEquipmentController__tick (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController._EpicReplayEquipmentController__tickInSeconds (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController._EpicReplayEquipmentController__timeLoop (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController._EpicReplayEquipmentController__timeLoopInSeconds (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.canActivate (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.changeSetting (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.changeSettingByTag (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.clear (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.createItem (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.getActivationCode (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.getEquipmentByKey (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.getEquipmentKey (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.resetEquipment (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.setEquipment (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController — INHERITS → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController (Runtime class __bases__)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.FLBattleReservesModifier — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.clear (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.delay (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.isDelayerProcessed (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.isSkipable (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.processDelayer (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.skip (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.skipListenerNotification (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.STAGES — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.STAGES.toString (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl — IMPORTS → gui.battle_control.controllers.consumables.equipment_ctrl (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:35Z | runtime_introspection | Read-only REPL inventory: 71 symbols and 70 relationships.
