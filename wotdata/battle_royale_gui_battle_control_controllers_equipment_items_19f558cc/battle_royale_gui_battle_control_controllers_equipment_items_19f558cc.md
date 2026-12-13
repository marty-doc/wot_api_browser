# battle_royale.gui.battle_control.controllers.equipment_items runtime API

- Module: battle_royale.gui.battle_control.controllers.equipment_items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:37Z
- Symbols: 228
- Resources: 0

## Runtime symbols

### battle_royale.gui.battle_control.controllers.equipment_items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "ANIMATION_TYPES", 
    "BattleRoyaleEquipments", 
    "BigWorld", 
    "CorrodingShotInfo", 
    "EQUIPMENT_STAGES", 
    "IBattleSessionProvider", 
    "InCooldownError", 
    "MapCaseMode", 
    "_ActivationError", 
    "_AdaptationHealthRestore", 
    "_AfterburningItem", 
    "_ArcadeBomber", 
    "_ArcadeBomberItem", 
    "_ArcadeMineFieldBattleRoyaleItem", 
    "_ArcadeMineFieldItem", 
    "_ArcadeSmoke", 
    "_ArcadeSmokeItem", 
    "_ArtilleryItem", 
    "_BRReplayBomber", 
    "_BRReplayCorrodingShot", 
    "_BRReplayMinefield", 
    "_BRReplaySmoke", 
    "_BRReplaySpawnBot", 
    "_BRReplayThunderStrike", 
    "_BomberStrikeSelector", 
    "_BotSpawner", 
    "_BuffItem", 
    "_CorrodingShot", 
    "_CorrodingShotIndicator", 
    "_EquipmentItem", 
    "_FireCircle", 
    "_GameplayConsumableItem", 
    "_RegenerationKitBattleRoyaleItem", 
    "_RepairBattleRoyaleCrewAndModules", 
    "_RepairCrewAndModules", 
    "_RepairPointItem", 
    "_ReplayAfterburningItem", 
    "_ReplayArtilleryItem", 
    "_ReplayBomberItem", 
    "_ReplayItem", 
    "_ReplayOrderItem", 
    "_ReplaySmokeItem", 
    "_ShotPassion", 
    "_ThunderStrike", 
    "_TriggerItem", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "importlib", 
    "namedtuple", 
    "registerBREquipmentsItems", 
    "registerEquipmentItem"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items.ANIMATION_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CENTER_COUNTER", 
    "DARK_COLOR_TRANSFORM", 
    "FILL_PARTIALLY", 
    "GREEN_GLOW_HIDE", 
    "GREEN_GLOW_SHOW", 
    "MOVE_GREEN_BAR_DOWN", 
    "MOVE_GREEN_BAR_UP", 
    "MOVE_ORANGE_BAR_DOWN", 
    "MOVE_ORANGE_BAR_UP", 
    "NONE", 
    "SHOW_COUNTER_GREEN", 
    "SHOW_COUNTER_ORANGE", 
    "TIMER_INVISIBLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items.BattleRoyaleEquipments

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AFTER_BURNING", 
    "ARCADE_SMOKE", 
    "BERSERKER", 
    "BOMBER", 
    "CLING_BRANDER", 
    "CORRODING_SHOT", 
    "FIRE_CIRCLE", 
    "HEAL_POINT", 
    "KAMIKAZE", 
    "LARGE_REPAIRKIT", 
    "MINE_FIELD", 
    "REGENERATION_KIT", 
    "REPAIR_POINT", 
    "SELF_BUFF", 
    "SHOT_PASSION", 
    "SMOKE", 
    "SMOKE_WITH_DAMAGE", 
    "THUNDER_STRIKE", 
    "TRAP_POINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CorrodingShotInfo(stage, endTime)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "endTime", 
    "stage"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo"
}

### battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CorrodingShotInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo"
}

### battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CorrodingShotInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo"
}

### battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo.endTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo"
}

### battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo.stage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo"
}

### battle_royale.gui.battle_control.controllers.equipment_items.EQUIPMENT_STAGES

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

### battle_royale.gui.battle_control.controllers.equipment_items.EQUIPMENT_STAGES.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.EQUIPMENT_STAGES"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider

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

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.equipment_items.InCooldownError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._ActivationError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ActivationError(key, ctx)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "key"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._ActivationError._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ActivationError"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ActivationError._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ActivationError object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ActivationError"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ActivationError._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ActivationError object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ActivationError"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ActivationError.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ActivationError"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ActivationError.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ActivationError"
}

### battle_royale.gui.battle_control.controllers.equipment_items._AdaptationHealthRestore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getEntitiesIterator", 
    "getTags", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._AdaptationHealthRestore.getEntitiesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AdaptationHealthRestore"
}

### battle_royale.gui.battle_control.controllers.equipment_items._AdaptationHealthRestore.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AdaptationHealthRestore"
}

### battle_royale.gui.battle_control.controllers.equipment_items._AdaptationHealthRestore.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AdaptationHealthRestore"
}

### battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_ACTIVATED_SOUND_ID", 
    "_ALMOST_CHARGED_SOUND_ID", 
    "_AfterburningItem__almostChargedSound", 
    "_AfterburningItem__almostChargedSoundCbId", 
    "_AfterburningItem__cleanAlmostReadySound", 
    "_AfterburningItem__cleanFullReadySound", 
    "_AfterburningItem__createAndPlaySound", 
    "_AfterburningItem__fullyChargedSoundCbId", 
    "_AfterburningItem__playSoundOnce", 
    "_AfterburningItem__playingSoundObj", 
    "_AfterburningItem__processReadyStateSounds", 
    "_AfterburningItem__totalConsumingTime", 
    "_AfterburningItem__totalCooldownTime", 
    "_AfterburningItem__totalDeployingTime", 
    "_AfterburningItem__totalRechargingTime", 
    "_EXAUSTED_SOUND_ID", 
    "_FULL_CHARGE_DELAY_SOUND_TIME", 
    "_STOPPED_BY_USER_SOUND_ID", 
    "_cleanReadyStageSounds", 
    "_playAlmostChargedSound", 
    "_playChargedSound", 
    "_prevTimeRemaining", 
    "_soundUpdate", 
    "becomeReady", 
    "canActivate", 
    "clear", 
    "getEntitiesIterator", 
    "getTags", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._AfterburningItem__cleanAlmostReadySound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._AfterburningItem__cleanFullReadySound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._AfterburningItem__createAndPlaySound

- Kind: method
- Signature: (self, sound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._AfterburningItem__playSoundOnce

- Kind: method
- Signature: (self, sound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._AfterburningItem__processReadyStateSounds

- Kind: method
- Signature: (self, timeRemaining)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._cleanReadyStageSounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._playAlmostChargedSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._playChargedSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._soundUpdate

- Kind: method
- Signature: (self, prevQuantity, quantity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem.becomeReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem.getEntitiesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ArcadeBomber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeBomberItem", 
    "battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._ArcadeBomberItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getErrorMsg", 
    "getAimingControlMode"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._BomberItem"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._ArcadeBomberItem._getErrorMsg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ArcadeBomberItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ArcadeBomberItem.getAimingControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ArcadeBomberItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ArcadeMineFieldBattleRoyaleItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getErrorMsg"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldItem", 
    "battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._ArcadeMineFieldBattleRoyaleItem._getErrorMsg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ArcadeMineFieldBattleRoyaleItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ArcadeMineFieldItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getAimingControlMode"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._ArcadeMineFieldItem.getAimingControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ArcadeMineFieldItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ArcadeSmoke

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeSmokeItem", 
    "battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._ArcadeSmokeItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getErrorMsg", 
    "getAimingControlMode"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._SmokeItem"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._ArcadeSmokeItem._getErrorMsg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ArcadeSmokeItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ArcadeSmokeItem.getAimingControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ArcadeSmokeItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ArtilleryItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getMarker", 
    "getMarkerColor"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._ArtilleryItem.getMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ArtilleryItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ArtilleryItem.getMarkerColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ArtilleryItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._BRReplayBomber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayBomberItem", 
    "battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._BRReplayCorrodingShot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BRReplayCorrodingShot__crosshairIndicator", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._BRReplayCorrodingShot.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._BRReplayCorrodingShot"
}

### battle_royale.gui.battle_control.controllers.equipment_items._BRReplayMinefield

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem", 
    "battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._BRReplaySmoke

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplaySmokeItem", 
    "battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._BRReplaySpawnBot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem", 
    "battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._BRReplayThunderStrike

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryItem", 
    "battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getStrikeSelector"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector.getStrikeSelector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector"
}

### battle_royale.gui.battle_control.controllers.equipment_items._BotSpawner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "MAX_SHIFT", 
    "MIN_SHIFT", 
    "_getErrorMsg", 
    "getAimingControlMode", 
    "getStrikeSelector"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem", 
    "battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._BotSpawner._getErrorMsg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._BotSpawner"
}

### battle_royale.gui.battle_control.controllers.equipment_items._BotSpawner.getAimingControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._BotSpawner"
}

### battle_royale.gui.battle_control.controllers.equipment_items._BotSpawner.getStrikeSelector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._BotSpawner"
}

### battle_royale.gui.battle_control.controllers.equipment_items._BuffItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._BuffItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._BuffItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_CorrodingShot__crosshairIndicator", 
    "canActivate", 
    "canDeactivate", 
    "getEntitiesIterator", 
    "getTags", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot"
}

### battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot.canDeactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot"
}

### battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot.getEntitiesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot"
}

### battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot"
}

### battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot"
}

### battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShotIndicator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_CorrodingShotIndicator__EQUIPMENT_NAME", 
    "guiSessionProvider", 
    "updateIndicator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShotIndicator.updateIndicator

- Kind: method
- Signature: (cls, stage, timeRemaining)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShotIndicator"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 65, 
  "attribute_names": [
    "_animationType", 
    "_descriptor", 
    "_getMarkerConfig", 
    "_getMarkerConfigName", 
    "_getMarkerConfigTextColor", 
    "_index", 
    "_isLocked", 
    "_prevQuantity", 
    "_prevStage", 
    "_quantity", 
    "_serverPrevStage", 
    "_soundUpdate", 
    "_stage", 
    "_tags", 
    "_timeRemaining", 
    "_totalTime", 
    "activate", 
    "alreadyReady", 
    "becomeAvailable", 
    "becomeReady", 
    "canActivate", 
    "canDeactivate", 
    "clear", 
    "deactivate", 
    "getActivationCode", 
    "getAnimationType", 
    "getDescriptor", 
    "getEnemyMarker", 
    "getEnemyMarkerColor", 
    "getEntitiesIterator", 
    "getEquipmentID", 
    "getMarker", 
    "getMarkerColor", 
    "getPrevQuantity", 
    "getPrevStage", 
    "getQuantity", 
    "getStage", 
    "getTags", 
    "getTimeRemaining", 
    "getTotalTime", 
    "index", 
    "isAvailableToUse", 
    "isAvatar", 
    "isInCooldown", 
    "isInPreparing", 
    "isLocked", 
    "isQuantityUsed", 
    "isReady", 
    "isReusable", 
    "isValid", 
    "setIndex", 
    "setLocked", 
    "setQuantity", 
    "setServerPrevStage", 
    "showMarker", 
    "showMinimapMarker", 
    "update", 
    "updateMapCase", 
    "wasPreparationCanceled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem._getMarkerConfig

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem._getMarkerConfigName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem._getMarkerConfigTextColor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem._soundUpdate

- Kind: method
- Signature: (self, prevQuantity, quantity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.activate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.alreadyReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.becomeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.becomeReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.canDeactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getActivationCode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getAnimationType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getEnemyMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getEnemyMarkerColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getEntitiesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getEquipmentID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getMarkerColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getPrevQuantity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getPrevStage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getQuantity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getStage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getTimeRemaining

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getTotalTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isAvailableToUse

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isInCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isInPreparing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isQuantityUsed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isReusable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.setIndex

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.setLocked

- Kind: method
- Signature: (self, isLocked)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.setQuantity

- Kind: method
- Signature: (self, quantity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.setServerPrevStage

- Kind: method
- Signature: (self, prevStage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.showMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.showMinimapMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.updateMapCase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.wasPreparationCanceled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._FireCircle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getEntitiesIterator", 
    "getTags"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._FireCircle.getEntitiesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._FireCircle"
}

### battle_royale.gui.battle_control.controllers.equipment_items._FireCircle.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._FireCircle"
}

### battle_royale.gui.battle_control.controllers.equipment_items._GameplayConsumableItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getEntitiesIterator", 
    "getTags"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._GameplayConsumableItem.getEntitiesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._GameplayConsumableItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._GameplayConsumableItem.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._GameplayConsumableItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._RegenerationKitBattleRoyaleItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "canActivate", 
    "getActivationCode", 
    "getAnimationType"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._RegenerationKitBattleRoyaleItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._RegenerationKitBattleRoyaleItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._RegenerationKitBattleRoyaleItem.getActivationCode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._RegenerationKitBattleRoyaleItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._RegenerationKitBattleRoyaleItem.getAnimationType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._RegenerationKitBattleRoyaleItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._RepairBattleRoyaleCrewAndModules

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_RepairBattleRoyaleCrewAndModules__hasDebuffComponentsForStop", 
    "_canActivate"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._RepairBattleRoyaleCrewAndModules._RepairBattleRoyaleCrewAndModules__hasDebuffComponentsForStop

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._RepairBattleRoyaleCrewAndModules"
}

### battle_royale.gui.battle_control.controllers.equipment_items._RepairBattleRoyaleCrewAndModules._canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._RepairBattleRoyaleCrewAndModules"
}

### battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getEntitiesAreSafeKey", 
    "_getEntityUserString", 
    "canActivate", 
    "getEntitiesIterator"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules._getEntitiesAreSafeKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules"
}

### battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules._getEntityUserString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules"
}

### battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules"
}

### battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules.getEntitiesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules"
}

### battle_royale.gui.battle_control.controllers.equipment_items._RepairPointItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getEntitiesIterator", 
    "getTags"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._RepairPointItem.getEntitiesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._RepairPointItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._RepairPointItem.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._RepairPointItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_ACTIVATED_SOUND_ID", 
    "_ALMOST_CHARGED_SOUND_ID", 
    "_EXAUSTED_SOUND_ID", 
    "_FULL_CHARGE_DELAY_SOUND_TIME", 
    "_ReplayAfterburningItem__almostChargedSound", 
    "_ReplayAfterburningItem__almostChargedSoundCbId", 
    "_ReplayAfterburningItem__cleanAlmostReadySound", 
    "_ReplayAfterburningItem__cleanFullReadySound", 
    "_ReplayAfterburningItem__createAndPlaySound", 
    "_ReplayAfterburningItem__fullyChargedSoundCbId", 
    "_ReplayAfterburningItem__playSoundOnce", 
    "_ReplayAfterburningItem__playingSoundObj", 
    "_ReplayAfterburningItem__processReadyStateSounds", 
    "_ReplayAfterburningItem__totalConsumingTime", 
    "_ReplayAfterburningItem__totalCooldownTime", 
    "_ReplayAfterburningItem__totalDeployingTime", 
    "_ReplayAfterburningItem__totalRechargingTime", 
    "_STOPPED_BY_USER_SOUND_ID", 
    "_cleanReadyStageSounds", 
    "_playAlmostChargedSound", 
    "_playChargedSound", 
    "_prevTimeRemaining", 
    "_soundUpdate", 
    "becomeReady", 
    "canActivate", 
    "clear", 
    "getEntitiesIterator", 
    "getTags", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._ReplayAfterburningItem__cleanAlmostReadySound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._ReplayAfterburningItem__cleanFullReadySound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._ReplayAfterburningItem__createAndPlaySound

- Kind: method
- Signature: (self, sound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._ReplayAfterburningItem__playSoundOnce

- Kind: method
- Signature: (self, sound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._ReplayAfterburningItem__processReadyStateSounds

- Kind: method
- Signature: (self, timeRemaining)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._cleanReadyStageSounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._playAlmostChargedSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._playChargedSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._soundUpdate

- Kind: method
- Signature: (self, prevQuantity, quantity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem.becomeReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem.getEntitiesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayArtilleryItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getMarker", 
    "getMarkerColor"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayArtilleryItem.getMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayArtilleryItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayArtilleryItem.getMarkerColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayArtilleryItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayBomberItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getAimingControlMode", 
    "getMarker"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayBomberItem.getAimingControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayBomberItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayBomberItem.getMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayBomberItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ReplayItem__cooldownTime", 
    "canActivate", 
    "getCooldownPercents", 
    "getEntitiesIterator", 
    "getReplayTimeRemaining", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem.getCooldownPercents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem.getEntitiesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem.getReplayTimeRemaining

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ReplayOrderItem__sessionProvider", 
    "_needActivateMapCase", 
    "deactivate", 
    "getAimingControlMode", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem._needActivateMapCase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem.getAimingControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplaySmokeItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getMarker"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._ReplaySmokeItem.getMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplaySmokeItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ShotPassion

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getEntitiesIterator", 
    "getTags"
  ], 
  "bases": [
    "battle_royale.gui.battle_control.controllers.equipment_items._BuffItem"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._ShotPassion.getEntitiesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ShotPassion"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ShotPassion.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ShotPassion"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ThunderStrike

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "MAX_SHIFT", 
    "MIN_SHIFT", 
    "_getErrorMsg", 
    "getAimingControlMode", 
    "getStrikeSelector"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem", 
    "battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._ThunderStrike._getErrorMsg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ThunderStrike"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ThunderStrike.getAimingControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ThunderStrike"
}

### battle_royale.gui.battle_control.controllers.equipment_items._ThunderStrike.getStrikeSelector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ThunderStrike"
}

### battle_royale.gui.battle_control.controllers.equipment_items._TriggerItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getActivationCode"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
  ]
}

### battle_royale.gui.battle_control.controllers.equipment_items._TriggerItem.getActivationCode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._TriggerItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.battle_control.controllers.equipment_items.registerBREquipmentsItems

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.battle_control.controllers.equipment_items.registerEquipmentItem

- Kind: function
- Signature: (equipmentName, itemCls, replayItemCls)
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

- battle_royale.gui.battle_control.controllers.equipment_items.ANIMATION_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items.BattleRoyaleEquipments — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo._asdict (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo._make (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo._replace (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo.endTime (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo.stage (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items.EQUIPMENT_STAGES — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.exit (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.start (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.stop (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.invitations (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.shared (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items.InCooldownError — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ActivationError — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ActivationError._asdict (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ActivationError — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ActivationError._make (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ActivationError — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ActivationError._replace (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ActivationError — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.equipment_items._ActivationError.ctx (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items._ActivationError — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.equipment_items._ActivationError.key (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items._ActivationError — INHERITS → __builtin__.tuple (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._AdaptationHealthRestore — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._AdaptationHealthRestore.getEntitiesIterator (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AdaptationHealthRestore — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._AdaptationHealthRestore.getTags (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AdaptationHealthRestore — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._AdaptationHealthRestore.update (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AdaptationHealthRestore — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._AfterburningItem__cleanAlmostReadySound (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._AfterburningItem__cleanFullReadySound (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._AfterburningItem__createAndPlaySound (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._AfterburningItem__playSoundOnce (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._AfterburningItem__processReadyStateSounds (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._cleanReadyStageSounds (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._playAlmostChargedSound (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._playChargedSound (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._soundUpdate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem.canActivate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem.clear (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem.getEntitiesIterator (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem.getTags (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem.update (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem.becomeReady (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ArcadeBomberItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ArcadeBomberItem._getErrorMsg (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ArcadeBomberItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ArcadeBomberItem.getAimingControlMode (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ArcadeBomberItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._BomberItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ArcadeBomber — INHERITS → battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ArcadeBomber — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeBomberItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ArcadeMineFieldBattleRoyaleItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ArcadeMineFieldBattleRoyaleItem._getErrorMsg (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ArcadeMineFieldBattleRoyaleItem — INHERITS → battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ArcadeMineFieldBattleRoyaleItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ArcadeMineFieldItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ArcadeMineFieldItem.getAimingControlMode (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ArcadeMineFieldItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ArcadeSmokeItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ArcadeSmokeItem._getErrorMsg (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ArcadeSmokeItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ArcadeSmokeItem.getAimingControlMode (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ArcadeSmokeItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._SmokeItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ArcadeSmoke — INHERITS → battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ArcadeSmoke — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeSmokeItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ArtilleryItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ArtilleryItem.getMarker (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ArtilleryItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ArtilleryItem.getMarkerColor (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ArtilleryItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._BRReplayBomber — INHERITS → battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._BRReplayBomber — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayBomberItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._BRReplayCorrodingShot — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._BRReplayCorrodingShot.update (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._BRReplayCorrodingShot — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._BRReplayMinefield — INHERITS → battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._BRReplayMinefield — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._BRReplaySmoke — INHERITS → battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._BRReplaySmoke — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplaySmokeItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._BRReplaySpawnBot — INHERITS → battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._BRReplaySpawnBot — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._BRReplayThunderStrike — INHERITS → battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._BRReplayThunderStrike — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector.getStrikeSelector (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._BotSpawner — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._BotSpawner._getErrorMsg (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._BotSpawner — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._BotSpawner.getAimingControlMode (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._BotSpawner — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._BotSpawner.getStrikeSelector (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._BotSpawner — INHERITS → battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._BotSpawner — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._BuffItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._BuffItem.update (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._BuffItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShotIndicator — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShotIndicator.updateIndicator (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShotIndicator — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot.canActivate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot.canDeactivate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot.getEntitiesIterator (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot.getTags (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot.update (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem._getMarkerConfig (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem._getMarkerConfigName (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem._getMarkerConfigTextColor (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem._soundUpdate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.activate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.canActivate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.canDeactivate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.clear (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.deactivate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getActivationCode (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getAnimationType (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getDescriptor (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getEnemyMarker (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getEnemyMarkerColor (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getEntitiesIterator (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getEquipmentID (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getMarker (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getMarkerColor (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getPrevQuantity (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getPrevStage (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getQuantity (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getStage (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getTags (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getTimeRemaining (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getTotalTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isAvatar (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isInCooldown (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isInPreparing (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isLocked (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isQuantityUsed (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isValid (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.setIndex (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.setLocked (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.setQuantity (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.setServerPrevStage (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.showMarker (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.showMinimapMarker (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.update (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.updateMapCase (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.alreadyReady (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.becomeAvailable (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.becomeReady (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.index (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isAvailableToUse (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isReady (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isReusable (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.wasPreparationCanceled (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._FireCircle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._FireCircle.getEntitiesIterator (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._FireCircle — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._FireCircle.getTags (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._FireCircle — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._GameplayConsumableItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._GameplayConsumableItem.getEntitiesIterator (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._GameplayConsumableItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._GameplayConsumableItem.getTags (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._GameplayConsumableItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._RegenerationKitBattleRoyaleItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._RegenerationKitBattleRoyaleItem.canActivate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._RegenerationKitBattleRoyaleItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._RegenerationKitBattleRoyaleItem.getActivationCode (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._RegenerationKitBattleRoyaleItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._RegenerationKitBattleRoyaleItem.getAnimationType (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._RegenerationKitBattleRoyaleItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._RepairBattleRoyaleCrewAndModules — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._RepairBattleRoyaleCrewAndModules._RepairBattleRoyaleCrewAndModules__hasDebuffComponentsForStop (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._RepairBattleRoyaleCrewAndModules — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._RepairBattleRoyaleCrewAndModules._canActivate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._RepairBattleRoyaleCrewAndModules — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules._getEntitiesAreSafeKey (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules._getEntityUserString (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules.canActivate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules.getEntitiesIterator (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._RepairPointItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._RepairPointItem.getEntitiesIterator (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._RepairPointItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._RepairPointItem.getTags (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._RepairPointItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._ReplayAfterburningItem__cleanAlmostReadySound (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._ReplayAfterburningItem__cleanFullReadySound (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._ReplayAfterburningItem__createAndPlaySound (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._ReplayAfterburningItem__playSoundOnce (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._ReplayAfterburningItem__processReadyStateSounds (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._cleanReadyStageSounds (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._playAlmostChargedSound (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._playChargedSound (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._soundUpdate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem.canActivate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem.clear (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem.getEntitiesIterator (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem.getTags (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem.update (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem.becomeReady (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayArtilleryItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ReplayArtilleryItem.getMarker (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayArtilleryItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ReplayArtilleryItem.getMarkerColor (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayArtilleryItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayBomberItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ReplayBomberItem.getAimingControlMode (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayBomberItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ReplayBomberItem.getMarker (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayBomberItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem.canActivate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem.getCooldownPercents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem.getEntitiesIterator (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem.getReplayTimeRemaining (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem.update (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem._needActivateMapCase (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem.deactivate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem.getAimingControlMode (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem.update (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplaySmokeItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ReplaySmokeItem.getMarker (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplaySmokeItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ShotPassion — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ShotPassion.getEntitiesIterator (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ShotPassion — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ShotPassion.getTags (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ShotPassion — INHERITS → battle_royale.gui.battle_control.controllers.equipment_items._BuffItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ThunderStrike — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ThunderStrike._getErrorMsg (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ThunderStrike — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ThunderStrike.getAimingControlMode (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ThunderStrike — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._ThunderStrike.getStrikeSelector (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ThunderStrike — INHERITS → battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ThunderStrike — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._TriggerItem — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.equipment_items._TriggerItem.getActivationCode (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._TriggerItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items — IMPORTS → AvatarInputHandler.MapCaseMode (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.equipment_items — IMPORTS → BigWorld (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.equipment_items — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.equipment_items — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.equipment_items — IMPORTS → importlib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:51Z | runtime_introspection | Read-only REPL inventory: 228 symbols and 238 relationships.
