# frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller runtime API

- Module: frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:26Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "FLRespawnAmmunitionGroupsController", 
    "FRONTLINE_GROUPS", 
    "IBattleSessionProvider", 
    "RANDOM_GROUPS", 
    "RespawnAmmunitionGroupsController", 
    "absolute_import", 
    "dependency"
  ]
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.ARENA_GUI_TYPE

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

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.FLRespawnAmmunitionGroupsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_FLRespawnAmmunitionGroupsController__sessionProvider", 
    "_getGroups"
  ], 
  "bases": [
    "gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController"
  ]
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.FLRespawnAmmunitionGroupsController._getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.FLRespawnAmmunitionGroupsController"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider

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

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_RespawnAmmunitionGroupsController__sessionProvider", 
    "_createAmmunitionBlockController", 
    "_getGroups", 
    "_isPrebattleSwitchDisabled"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
  ]
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController._createAmmunitionBlockController

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController._getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController._isPrebattleSwitchDisabled

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.FLRespawnAmmunitionGroupsController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.FLRespawnAmmunitionGroupsController._getGroups (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.FLRespawnAmmunitionGroupsController — INHERITS → gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.exit (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.getCtx (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.start (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.stop (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.battleCache (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.dynamic (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.invitations (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.shared (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController._getGroups (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController._isPrebattleSwitchDisabled (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController — INHERITS → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:37Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 43 relationships.
