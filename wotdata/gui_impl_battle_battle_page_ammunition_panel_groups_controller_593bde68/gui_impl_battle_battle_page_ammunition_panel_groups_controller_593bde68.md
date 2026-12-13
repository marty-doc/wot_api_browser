# gui.impl.battle.battle_page.ammunition_panel.groups_controller runtime API

- Module: gui.impl.battle.battle_page.ammunition_panel.groups_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:47:31Z
- Symbols: 81
- Resources: 0

## Runtime symbols

### gui.impl.battle.battle_page.ammunition_panel.groups_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "AmmunitionGroupsController", 
    "AmmunitionPanelConstants", 
    "COMMAND_MAPPING", 
    "CommandMapping", 
    "IBattleSessionProvider", 
    "PrebattleAmmunitionBlocksController", 
    "PrebattleAmmunitionGroupsController", 
    "PrebattleAmmunitionItemsGroup", 
    "RANDOM_GROUPS", 
    "RespawnAmmunitionBlocksController", 
    "RespawnAmmunitionGroupsController", 
    "_GROUPS_COMMANDS", 
    "absolute_import", 
    "dependency", 
    "getHotKeyList"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_autoCreating", 
    "_controller", 
    "_createAmmunitionBlockController", 
    "_createViewModel", 
    "_getGroups", 
    "_isPrebattleSwitchDisabled", 
    "_isSwitchEnabled", 
    "_setupStates", 
    "_updateGroupModel", 
    "_vehicle", 
    "createGroupsModels", 
    "finalize", 
    "getCurrentSection", 
    "getGroupIdBySection", 
    "getSectionsByGroup", 
    "updateCurrentSection", 
    "updateGroupModel", 
    "updateGroupSectionModel", 
    "updateGroupsModels", 
    "updateVehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._createAmmunitionBlockController

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._createViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._isPrebattleSwitchDisabled

- Kind: method
- Signature: (self, groupSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._isSwitchEnabled

- Kind: method
- Signature: (self, groupSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._setupStates

- Kind: method
- Signature: (self, setupSelectorModel, groupSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._updateGroupModel

- Kind: method
- Signature: (self, viewModel, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.createGroupsModels

- Kind: method
- Signature: (self, groupsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.getCurrentSection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.getGroupIdBySection

- Kind: method
- Signature: (self, sectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.getSectionsByGroup

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.updateCurrentSection

- Kind: method
- Signature: (self, currentSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.updateGroupModel

- Kind: method
- Signature: (self, groupID, groupsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.updateGroupSectionModel

- Kind: method
- Signature: (self, sectionName, groupsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.updateGroupsModels

- Kind: method
- Signature: (self, groupsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionPanelConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "EQUIPMENT_AND_SHELLS", 
    "NO_GROUP", 
    "OPTIONAL_DEVICES_AND_BOOSTERS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionPanelConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionPanelConstants"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider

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

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_PrebattleAmmunitionBlocksController__currentShellIntCD", 
    "_PrebattleAmmunitionBlocksController__nextShellIntCD", 
    "_PrebattleAmmunitionBlocksController__settingsCore", 
    "_updateShells", 
    "onCurrentShellChanged", 
    "onNextShellChanged"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController._updateShells

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController.onCurrentShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController.onNextShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_createAmmunitionBlockController", 
    "_createViewModel", 
    "_getGroups", 
    "_isSwitchEnabled", 
    "_setupStates", 
    "onCurrentShellChanged", 
    "onNextShellChanged"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController._createAmmunitionBlockController

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController._createViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController._getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController._isSwitchEnabled

- Kind: method
- Signature: (self, groupSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController._setupStates

- Kind: method
- Signature: (self, setupSelectorModel, groupSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController.onCurrentShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController.onNextShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getSetupSelectorType", 
    "setupSelector"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.common.ammunition_items_group.AmmunitionItemsGroup"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup.getSetupSelectorType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup.setupSelector

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionBlocksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_updateConsumables", 
    "_updateShells"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionBlocksController._updateConsumables

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionBlocksController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionBlocksController._updateShells

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionBlocksController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController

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

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController._createAmmunitionBlockController

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController._getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController._isPrebattleSwitchDisabled

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.getHotKeyList

- Kind: function
- Signature: (command)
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

- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._createViewModel (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._getGroups (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._isPrebattleSwitchDisabled (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._isSwitchEnabled (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._setupStates (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._updateGroupModel (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.createGroupsModels (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.finalize (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.getCurrentSection (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.getGroupIdBySection (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.getSectionsByGroup (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.updateCurrentSection (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.updateGroupModel (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.updateGroupSectionModel (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.updateGroupsModels (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.updateVehicle (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionPanelConstants — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionPanelConstants._initialize (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionPanelConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.start (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController._updateShells (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController.onCurrentShellChanged (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController.onNextShellChanged (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController — INHERITS → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController._createViewModel (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController._getGroups (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController._isSwitchEnabled (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController._setupStates (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController.onCurrentShellChanged (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController.onNextShellChanged (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController — INHERITS → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup._initialize (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup.getSetupSelectorType (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup.setupSelector (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup — INHERITS → gui.impl.gen.view_models.views.lobby.tank_setup.common.ammunition_items_group.AmmunitionItemsGroup (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionBlocksController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionBlocksController._updateConsumables (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionBlocksController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionBlocksController._updateShells (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionBlocksController — INHERITS → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController._getGroups (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController._isPrebattleSwitchDisabled (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController — INHERITS → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller — IMPORTS → CommandMapping (Runtime module namespace reference)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:31Z | runtime_introspection | Read-only REPL inventory: 81 symbols and 81 relationships.
